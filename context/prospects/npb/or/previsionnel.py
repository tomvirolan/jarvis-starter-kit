#!/usr/bin/env python3
"""Calcule le previsionnel du business plan or NPB a partir de hypotheses.json.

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
CANAUX = ("affineur", "bijoutier", "particulier")


def eur(x):
    return f"{round(x):,}".replace(",", " ") + " EUR"


def eur2(x):
    return f"{x:,.2f}".replace(",", " ").replace(".", ",") + " EUR"


def pct(x):
    return f"{100 * x:.0f} %"


# --------------------------------------------------------------------------
# Le gramme, unite de base de tout le modele
# --------------------------------------------------------------------------


def valeur_theorique_g():
    """Valeur du gramme d'or 18 carats au cours du fin retenu."""
    return H["cours"]["or_fin_eur_g"] * H["cours"]["titre_18k"]


def prix_achat_g():
    """Ce que NPB paie au particulier, par gramme de 18 carats."""
    return valeur_theorique_g() * H["achat"]["pct_valeur_theorique_paye"]


def canaux():
    """Detaille la marge par gramme, canal de revente par canal de revente."""
    vt = valeur_theorique_g()
    achat = prix_achat_g()
    out = {}
    for nom in CANAUX:
        c = H["canaux_revente"][nom]
        revente = vt * c["pct_valeur_theorique_obtenu"]
        # Seul le circuit affineur subit la perte de fonte.
        perte = achat * H["perte_affinage_pct"] if nom == "affineur" else 0.0
        out[nom] = {
            "libelle": c["libelle"],
            "part": c["part"],
            "prix_revente_g": revente,
            "perte_affinage_g": perte,
            "marge_g": revente - achat - perte,
            "taux_marge": (revente - achat - perte) / revente,
            "delai_paiement_jours": c["delai_paiement_jours"],
        }
    return out


CANAUX_D = canaux()


def marge_moyenne_g():
    return sum(c["marge_g"] * c["part"] for c in CANAUX_D.values())


def prix_revente_moyen_g():
    return sum(c["prix_revente_g"] * c["part"] for c in CANAUX_D.values())


def delai_moyen_jours():
    """Duree moyenne pendant laquelle un gramme achete reste du cash immobilise."""
    return sum(c["delai_paiement_jours"] * c["part"] for c in CANAUX_D.values())


# --------------------------------------------------------------------------
# Ce qu'il faut sortir avant de commencer
# --------------------------------------------------------------------------


def besoin_lancement():
    frais = {k.replace("_", " "): v
             for k, v in H["investissement_initial"].items()
             if not k.startswith("_")}
    stock_g = H["fonds_de_roulement"]["grammes_en_stock_permanent"]
    bfr = stock_g * prix_achat_g()
    return {
        "frais_de_lancement": frais,
        "total_frais_de_lancement": sum(frais.values()),
        "grammes_en_stock_permanent": stock_g,
        "prix_achat_g": prix_achat_g(),
        "fonds_de_roulement": bfr,
        "total": sum(frais.values()) + bfr,
    }


# --------------------------------------------------------------------------
# Compte de resultat
# --------------------------------------------------------------------------


def charges_fixes(annee, grammes=None):
    """Les charges conditionnelles ne sont engagees que si le volume les justifie."""
    seuils = H.get("charges_conditionnelles", {})
    total = 0.0
    for k, v in H["charges_fixes_annuelles"][annee].items():
        if k.startswith("_"):
            continue
        seuil = seuils.get(k)
        if seuil is not None and grammes is not None and grammes < seuil:
            continue
        total += v
    return total


def annee_resultat(scenario, annee):
    grammes = H["scenarios_volumes"][scenario][annee]

    achats = grammes * prix_achat_g()
    ventes = grammes * prix_revente_moyen_g()
    perte = grammes * CANAUX_D["affineur"]["part"] * CANAUX_D["affineur"]["perte_affinage_g"]
    marge = ventes - achats - perte

    # Taxe de 6,5 % prelevee par le racheteur sur les transactions au-dela du seuil.
    # Elle est reversee, donc neutre en resultat, mais elle transite par NPB.
    t = H["taxe"]
    taxe_collectee = achats * t["part_transactions_au_dela_du_seuil"] * t["taux_au_dela"]

    comm = H["budget_communication_annuel"][annee]
    fixes = charges_fixes(annee, grammes)
    resultat = marge - comm - fixes

    nb_transactions = grammes / H["achat"]["grammes_par_transaction"]

    return {
        "grammes_rachetes": grammes,
        "transactions": nb_transactions,
        "achats": achats,
        "ventes": ventes,
        "perte_affinage": perte,
        "marge_brute": marge,
        "taux_marge_sur_ventes": marge / ventes if ventes else 0.0,
        "taxe_collectee_reversee": taxe_collectee,
        "communication": comm,
        "charges_fixes": fixes,
        "resultat": resultat,
    }


def seuil_rentabilite(annee):
    """Grammes a racheter dans l'annee pour couvrir les charges."""
    m = marge_moyenne_g()
    # Le seuil se calcule sans les charges conditionnelles, qui ne sont
    # engagees qu'au-dela d'un volume : les inclure creerait un cercle.
    fixes = charges_fixes(annee, grammes=0)
    comm = H["budget_communication_annuel"][annee]
    total = fixes + comm
    return {
        "marge_par_gramme": m,
        "charges_a_couvrir": total,
        "grammes": total / m if m > 0 else None,
        "grammes_par_mois": (total / m) / 12 if m > 0 else None,
        "transactions_par_mois": ((total / m) / 12) / H["achat"]["grammes_par_transaction"]
        if m > 0 else None,
    }


def sensibilite_cours():
    """Effet d'une variation du cours sur le stock permanent detenu.

    Le stock est achete a un cours donne et revendu plus tard : une baisse
    du cours entre les deux est une perte seche sur le stock immobilise.
    """
    stock_g = H["fonds_de_roulement"]["grammes_en_stock_permanent"]
    valeur = stock_g * prix_achat_g()
    out = {}
    for variation in (-0.30, -0.20, -0.10, 0.10, 0.20):
        out[f"{variation:+.0%}"] = {
            "valeur_du_stock": valeur * (1 + variation),
            "effet": valeur * variation,
        }
    return {"valeur_stock_au_cours_actuel": valeur, "variations": out}


def construire():
    return {
        "_source": "Calcule par previsionnel.py a partir de hypotheses.json. Ne pas editer a la main.",
        "gramme": {
            "valeur_theorique_18k": valeur_theorique_g(),
            "prix_achat_particulier": prix_achat_g(),
            "prix_revente_moyen": prix_revente_moyen_g(),
            "marge_moyenne": marge_moyenne_g(),
            "delai_moyen_encaissement_jours": delai_moyen_jours(),
        },
        "canaux": CANAUX_D,
        "lancement": besoin_lancement(),
        "seuils": {a: seuil_rentabilite(a) for a in ANNEES},
        "sensibilite_cours": sensibilite_cours(),
        "scenarios": {s: {a: annee_resultat(s, a) for a in ANNEES} for s in SCENARIOS},
    }


# --------------------------------------------------------------------------
# Sortie markdown
# --------------------------------------------------------------------------


def tableaux(res):
    g = res["gramme"]
    out = ["# Prévisionnel NPB or, tableaux calculés", "",
           "> Généré par `previsionnel.py`. Ne pas modifier à la main.", "",
           "## Le gramme d'or 18 carats", "",
           "| | Valeur |", "|---|---:|",
           f"| Valeur théorique du gramme 18 carats | {eur2(g['valeur_theorique_18k'])} |",
           f"| Prix payé au particulier ({pct(H['achat']['pct_valeur_theorique_paye'])} de la valeur) | {eur2(g['prix_achat_particulier'])} |",
           f"| Prix de revente moyen, tous canaux | {eur2(g['prix_revente_moyen'])} |",
           f"| **Marge moyenne par gramme** | **{eur2(g['marge_moyenne'])}** |",
           f"| Délai moyen d'encaissement | {g['delai_moyen_encaissement_jours']:.0f} jours |",
           "",
           "## Marge selon le canal de revente", "",
           "| Canal | Part | Prix de revente / g | Marge / g | Taux | Délai |",
           "|---|---:|---:|---:|---:|---:|"]
    for nom in CANAUX:
        c = res["canaux"][nom]
        out.append(f"| {c['libelle']} | {pct(c['part'])} | {eur2(c['prix_revente_g'])} | "
                   f"{eur2(c['marge_g'])} | {pct(c['taux_marge'])} | "
                   f"{c['delai_paiement_jours']} j |")
    out.append("")

    lc = res["lancement"]
    out += ["## Ce que coûte le démarrage", "", "| Poste | Montant |", "|---|---:|"]
    lib = H.get("libelles_postes", {})
    for k, v in lc["frais_de_lancement"].items():
        out.append(f"| {lib.get(k, k.capitalize())} | {eur(v)} |")
    out.append(f"| **Sous-total équipement et conformité** | **{eur(lc['total_frais_de_lancement'])}** |")
    out.append(f"| Stock permanent, {lc['grammes_en_stock_permanent']} g à "
               f"{eur2(lc['prix_achat_g'])} | {eur(lc['fonds_de_roulement'])} |")
    out.append(f"| **TOTAL À IMMOBILISER** | **{eur(lc['total'])}** |")
    out.append("")

    out += ["## Seuil de rentabilité", "",
            "| Année | Charges à couvrir | Grammes / an | Grammes / mois | Transactions / mois |",
            "|---|---:|---:|---:|---:|"]
    for a in ANNEES:
        s = res["seuils"][a]
        out.append(f"| {a.upper()} | {eur(s['charges_a_couvrir'])} | {s['grammes']:.0f} | "
                   f"{s['grammes_par_mois']:.0f} | {s['transactions_par_mois']:.1f} |")
    out += ["",
            "> Le seuil est calculé hors charges conditionnelles (local, salaire), qui ne "
            "sont engagées qu'au-delà d'un volume donné.", ""]

    sc = res["sensibilite_cours"]
    out += ["## Si le cours de l'or bouge", "",
            f"Stock permanent valorisé {eur(sc['valeur_stock_au_cours_actuel'])} au cours du jour.", "",
            "| Variation du cours | Valeur du stock | Effet |", "|---|---:|---:|"]
    for v, d in sc["variations"].items():
        out.append(f"| {v} | {eur(d['valeur_du_stock'])} | {eur(d['effet'])} |")
    out.append("")

    for s in SCENARIOS:
        out += [f"## Scénario {s}", "",
                "| | An 1 | An 2 | An 3 |", "|---|---:|---:|---:|"]
        r = res["scenarios"][s]
        lignes = [("Grammes rachetés", lambda x: f"{x['grammes_rachetes']:,}".replace(",", " ") + " g"),
                  ("Transactions dans l'année", lambda x: f"{x['transactions']:.0f}"),
                  ("Achats aux particuliers", lambda x: eur(x["achats"])),
                  ("Ventes", lambda x: eur(x["ventes"])),
                  ("moins perte d'affinage", lambda x: eur(x["perte_affinage"])),
                  ("**Marge brute**", lambda x: "**" + eur(x["marge_brute"]) + "**"),
                  ("Taux de marge sur ventes", lambda x: pct(x["taux_marge_sur_ventes"])),
                  ("moins communication", lambda x: eur(x["communication"])),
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
    g = res["gramme"]
    print(f"  achat {g['prix_achat_particulier']:.2f} EUR/g, "
          f"revente moyenne {g['prix_revente_moyen']:.2f}, "
          f"marge {g['marge_moyenne']:.2f} EUR/g")
    print(f"  a immobiliser au demarrage : {eur(res['lancement']['total'])}")
    for s in SCENARIOS:
        r = res["scenarios"][s]
        print(f"  {s:10s} resultat an1 {eur(r['an1']['resultat']):>12s}"
              f"  an3 {eur(r['an3']['resultat']):>12s}")


if __name__ == "__main__":
    main()
