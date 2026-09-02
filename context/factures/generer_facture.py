#!/usr/bin/env python3
"""Genere le PDF et l'image PNG d'une facture a partir d'un fichier JSON.

Usage :
    python3 generer_facture.py 2026-002.json

Le PDF et le PNG sont ecrits a cote du fichier JSON. Voir modele.json pour
la structure attendue, et emetteur.json pour les informations de Tom.
"""

import json
import subprocess
import sys
from pathlib import Path

from fpdf import FPDF

DOSSIER = Path(__file__).resolve().parent

# --------------------------------------------------------------------------
# Chargement des donnees
# --------------------------------------------------------------------------


def charger(chemin_json):
    """Lit le JSON de la facture et celui de l'emetteur."""
    facture = json.loads(Path(chemin_json).read_text(encoding="utf-8"))
    emetteur = json.loads((DOSSIER / "emetteur.json").read_text(encoding="utf-8"))
    # Les coordonnees bancaires ne sont pas versionnees : elles vivent dans
    # emetteur.local.json, ignore par git. On les surcharge si le fichier existe.
    local = DOSSIER / "emetteur.local.json"
    if local.exists():
        emetteur.update(json.loads(local.read_text(encoding="utf-8")))
    manquants = [c for c in ("numero", "emission", "client", "lignes") if c not in facture]
    if manquants:
        raise SystemExit(f"Champs absents du JSON : {', '.join(manquants)}")
    return emetteur, facture


# --------------------------------------------------------------------------
# Mise en page
# --------------------------------------------------------------------------

MARGE = 15
LARGEUR = 210 - 2 * MARGE
NOIR = (0, 0, 0)
GRIS = (85, 85, 85)
GRIS_CLAIR = (190, 190, 190)

# Colonnes du tableau : date, site, conteneur, prestation, qte, PU, total
COLS = [22, 20, 36, 38, 10, 22, 32]


def euro(montant):
    """Formate un montant a la francaise : 1 234,50 euros."""
    entier, decimales = f"{montant:,.2f}".split(".")
    return f"{entier.replace(',', chr(8239))},{decimales}\u00a0\u20ac"


POLICES = {
    "": "/System/Library/Fonts/Supplemental/Arial.ttf",
    "B": "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "I": "/System/Library/Fonts/Supplemental/Arial Italic.ttf",
}


class Facture(FPDF):
    def filet(self, epaisseur=0.4, couleur=GRIS_CLAIR, saut=3):
        self.set_draw_color(*couleur)
        self.set_line_width(epaisseur)
        y = self.get_y()
        self.line(MARGE, y, MARGE + LARGEUR, y)
        self.ln(saut)

    def titre_section(self, texte, largeur):
        self.set_font("Facture", "B", 7.5)
        self.set_text_color(70, 70, 70)
        self.cell(largeur, 4, texte.upper(), align="L")

    def paire(self, cle, valeur, largeur_cle=42):
        self.set_font("Facture", "", 9.5)
        self.set_text_color(70, 70, 70)
        self.cell(largeur_cle, 4.6, cle)
        self.set_font("Facture", "B", 9.5)
        self.set_text_color(*NOIR)
        self.cell(0, 4.6, valeur, new_x="LMARGIN", new_y="NEXT")


def construire(EMETTEUR, FACTURE, sortie_pdf):
    pdf = Facture(orientation="P", unit="mm", format="A4")
    pdf.set_margins(MARGE, MARGE, MARGE)
    pdf.set_auto_page_break(False)
    pdf.set_title(f"Facture {FACTURE['numero']} - {EMETTEUR['nom']}")
    pdf.set_author(EMETTEUR["nom"])
    for style, chemin in POLICES.items():
        pdf.add_font("Facture", style, chemin)
    pdf.add_page()

    # --- En-tete ---------------------------------------------------------
    haut = pdf.get_y()
    pdf.set_font("Facture", "B", 15)
    pdf.set_text_color(*NOIR)
    pdf.cell(0, 7, EMETTEUR["nom"], new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Facture", "", 9.5)
    entete = list(EMETTEUR.get("lignes", []))
    if EMETTEUR.get("siret"):
        entete.append(f"SIRET : {EMETTEUR['siret']}")
    for ligne in entete:
        pdf.cell(0, 4.4, ligne, new_x="LMARGIN", new_y="NEXT")
    bas_gauche = pdf.get_y()

    pdf.set_xy(MARGE, haut)
    pdf.set_font("Facture", "", 20)
    pdf.set_text_color(*NOIR)
    pdf.cell(LARGEUR, 9, "F A C T U R E", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_font("Facture", "B", 11.5)
    pdf.cell(LARGEUR, 6, f"N\u00b0 {FACTURE['numero']}", align="R", new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(max(bas_gauche, pdf.get_y()) + 3)
    pdf.filet(0.7, NOIR, 7)

    # --- Details et destinataire ----------------------------------------
    y_blocs = pdf.get_y()
    col_g = 88
    col_d_x = MARGE + 100

    pdf.titre_section("Détails", col_g)
    pdf.ln(4)
    pdf.set_x(MARGE)
    pdf.set_draw_color(*GRIS_CLAIR)
    pdf.set_line_width(0.2)
    pdf.line(MARGE, pdf.get_y(), MARGE + col_g, pdf.get_y())
    pdf.ln(2)
    pdf.paire("Date d'émission", FACTURE["emission"])
    for cle, libelle in (("periode", "Période de prestation"),
                         ("nature", "Nature"),
                         ("echeance", "Échéance de paiement")):
        if FACTURE.get(cle):
            pdf.paire(libelle, FACTURE[cle])
    bas_gauche = pdf.get_y()

    pdf.set_xy(col_d_x, y_blocs)
    pdf.titre_section("Facturé à", 70)
    pdf.ln(4)
    pdf.set_x(col_d_x)
    pdf.line(col_d_x, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
    pdf.ln(2)
    y_client = pdf.get_y()
    pdf.set_x(col_d_x + 4)
    pdf.set_font("Facture", "B", 11.5)
    pdf.set_text_color(*NOIR)
    pdf.cell(0, 5.4, FACTURE["client"][0], new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Facture", "", 9.5)
    for ligne in FACTURE["client"][1:]:
        pdf.set_x(col_d_x + 4)
        pdf.cell(0, 4.6, ligne, new_x="LMARGIN", new_y="NEXT")

    # Barre verticale a gauche du bloc client
    pdf.set_draw_color(*NOIR)
    pdf.set_line_width(0.7)
    pdf.line(col_d_x, y_client, col_d_x, pdf.get_y())

    pdf.set_y(max(bas_gauche, pdf.get_y()) + 9)

    # --- Tableau des prestations ----------------------------------------
    pdf.set_draw_color(*NOIR)
    pdf.set_line_width(0.4)
    pdf.line(MARGE, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
    pdf.ln(1.6)

    pdf.set_font("Facture", "B", 7.5)
    pdf.set_text_color(*NOIR)
    entetes = [("DATE", "L"), ("SITE", "L"), ("CONTENEUR", "L"), ("PRESTATION", "L"),
               ("QTÉ", "R"), ("P.U. HT", "R"), ("TOTAL HT", "R")]
    for (titre, align), largeur in zip(entetes, COLS):
        pdf.cell(largeur, 5, titre, align=align)
    pdf.ln(6)
    pdf.line(MARGE, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
    pdf.ln(2.5)

    total = 0.0
    for date, site, conteneur, prestation, qte, pu in FACTURE["lignes"]:
        montant = qte * pu
        total += montant
        pdf.set_font("Facture", "", 9.5)
        pdf.set_text_color(*NOIR)
        pdf.cell(COLS[0], 5, date)
        pdf.cell(COLS[1], 5, site)
        pdf.set_font("Facture", "B", 9.5)
        pdf.cell(COLS[2], 5, conteneur)
        pdf.set_font("Facture", "", 9.5)
        pdf.cell(COLS[3], 5, prestation)
        pdf.cell(COLS[4], 5, str(qte), align="R")
        pdf.cell(COLS[5], 5, euro(pu), align="R")
        pdf.cell(COLS[6], 5, euro(montant), align="R")
        pdf.ln(7)
        pdf.set_draw_color(220, 220, 220)
        pdf.set_line_width(0.2)
        pdf.line(MARGE, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
        pdf.ln(3)

    # --- Totaux ----------------------------------------------------------
    pdf.ln(3)
    largeur_bloc = 88
    x_bloc = MARGE + LARGEUR - largeur_bloc
    lib, val = 50, largeur_bloc - 50

    pdf.set_x(x_bloc)
    pdf.set_font("Facture", "", 10)
    pdf.set_text_color(*NOIR)
    pdf.cell(lib, 5.5, "Total HT")
    pdf.cell(val, 5.5, euro(total), align="R")
    pdf.ln(5.5)

    pdf.set_x(x_bloc)
    pdf.cell(lib, 5.5, "TVA")
    pdf.cell(val, 5.5, "Non applicable", align="R")
    pdf.ln(7)

    pdf.set_draw_color(*NOIR)
    pdf.set_line_width(0.4)
    pdf.line(x_bloc, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
    pdf.ln(2.2)
    pdf.set_x(x_bloc)
    pdf.set_font("Facture", "B", 12)
    pdf.cell(lib, 7, "Net à payer")
    pdf.cell(val, 7, euro(total), align="R")
    pdf.ln(7.5)
    pdf.line(x_bloc, pdf.get_y(), MARGE + LARGEUR, pdf.get_y())
    pdf.ln(3.5)

    pdf.set_font("Facture", "I", 8.5)
    pdf.set_text_color(*GRIS)
    pdf.cell(LARGEUR, 4,
             "TVA non applicable, article 293 B du Code général des impôts.",
             align="R", new_x="LMARGIN", new_y="NEXT")

    # --- Pied de page ----------------------------------------------------
    pdf.set_y(-58)
    pdf.filet(0.2, GRIS_CLAIR, 4)

    y_pied = pdf.get_y()
    pdf.titre_section("Règlement", 90)
    pdf.ln(4.5)
    pdf.set_font("Facture", "", 8.5)
    pdf.set_text_color(*GRIS)
    if EMETTEUR.get("iban"):
        reglement = ["Par virement bancaire",
                     f"Titulaire : {EMETTEUR['nom'].title()}",
                     f"IBAN : {EMETTEUR['iban']}",
                     f"BIC : {EMETTEUR['bic']}"]
    else:
        reglement = ["Coordonnees bancaires a renseigner",
                     "dans emetteur.local.json"]
    for ligne in reglement:
        pdf.cell(0, 4.2, ligne, new_x="LMARGIN", new_y="NEXT")
    bas_gauche = pdf.get_y()

    pdf.set_xy(col_d_x, y_pied)
    pdf.titre_section("Conditions", 80)
    pdf.ln(4.5)
    pdf.set_font("Facture", "", 8.5)
    pdf.set_text_color(*GRIS)
    for ligne in ["Paiement à réception de facture.",
                  "Aucun escompte accordé pour paiement anticipé."]:
        pdf.set_x(col_d_x)
        pdf.cell(0, 4.2, ligne, new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(max(bas_gauche, pdf.get_y()) + 4)
    pdf.set_font("Facture", "", 7)
    pdf.set_text_color(120, 120, 120)
    pdf.set_x(MARGE)
    pdf.multi_cell(
        LARGEUR, 3.2,
        "En cas de retard de paiement, application de p\u00e9nalit\u00e9s de retard au taux d'int\u00e9r\u00eat "
        "l\u00e9gal en vigueur major\u00e9, ainsi qu'une indemnit\u00e9 forfaitaire pour frais de recouvrement "
        "de 40\u00a0\u20ac (articles L.441-10 et D.441-5 du Code de commerce).",
        align="L")

    pdf.output(str(sortie_pdf))
    return total


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage : python3 generer_facture.py <fichier.json>")

    chemin = Path(sys.argv[1])
    if not chemin.is_absolute():
        chemin = DOSSIER / chemin
    emetteur, facture = charger(chemin)

    nom = f"Facture-{facture['numero']}-Tom-Virolan"
    pdf = chemin.parent / f"{nom}.pdf"
    png = chemin.parent / f"{nom}.png"

    total = construire(emetteur, facture, pdf)
    print(f"PDF  : {pdf.name}   ({euro(total)})")

    # Image PNG pour un envoi direct sur WhatsApp
    conversion = subprocess.run(
        ["sips", "-s", "format", "png", "-Z", "1600", str(pdf), "--out", str(png)],
        capture_output=True)
    print(f"PNG  : {png.name}" if conversion.returncode == 0
          else "PNG  : conversion impossible (le PDF reste valide)")


if __name__ == "__main__":
    main()
