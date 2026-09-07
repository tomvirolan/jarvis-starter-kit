#!/usr/bin/env python3
"""Transforme business-plan.md en PDF presentable.

Usage :
    python3 generer_bp.py [fichier.md]

Sans argument, prend business-plan.md dans le meme dossier et ecrit
Business-Plan.pdf a cote.

Le markdown accepte : titres # a ###, paragraphes, listes a puces et numerotees,
citations >, tableaux, gras **texte** et italique *texte*, separateurs ---.
"""

import re
import sys
from pathlib import Path

from fpdf import FPDF

DOSSIER = Path(__file__).resolve().parent

POLICES = {
    "": "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "B": "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "I": "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
    "BI": "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf",
}

NOIR = (26, 26, 26)
GRIS = (110, 110, 110)
GRIS_CLAIR = (218, 214, 208)
FOND_ENTETE = (242, 239, 235)
ACCENT = (122, 42, 58)  # bordeaux sourd, ton soie

MARGE = 20
LARGEUR_UTILE = 210 - 2 * MARGE


class BusinessPlan(FPDF):
    def __init__(self, titre, sous_titre):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.titre_doc = titre
        self.sous_titre_doc = sous_titre
        self.page_de_garde = True
        self.set_margins(MARGE, MARGE, MARGE)
        self.set_auto_page_break(True, margin=22)
        for style, chemin in POLICES.items():
            self.add_font("BP", style, chemin)

    def footer(self):
        decalage = 1 if self.page_de_garde else 0
        if self.page_de_garde and self.page_no() == 1:
            return
        self.set_y(-15)
        self.set_font("BP", "", 8)
        self.set_text_color(*GRIS)
        self.cell(0, 5, self.titre_doc, align="L")
        self.set_x(MARGE)
        self.cell(0, 5, str(self.page_no() - decalage), align="R")


# --------------------------------------------------------------------------
# Rendu du texte enrichi
# --------------------------------------------------------------------------


def morceaux(texte):
    """Decoupe un texte en fragments (contenu, style) selon **gras** et *italique*."""
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", texte):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            out.append((part[2:-2], "B"))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            out.append((part[1:-1], "I"))
        elif part.startswith("`") and part.endswith("`"):
            out.append((part[1:-1], "I"))
        else:
            out.append((part, ""))
    return out


def ecrire_riche(pdf, texte, taille, hauteur=5.4, couleur=NOIR, indent=0):
    """Ecrit un paragraphe en respectant le gras et l'italique, avec retour a la ligne."""
    pdf.set_text_color(*couleur)
    if indent:
        pdf.set_x(MARGE + indent)
    debut = pdf.get_x()
    largeur_max = 210 - MARGE - debut

    for contenu, style in morceaux(texte):
        pdf.set_font("BP", style, taille)
        # Un fragment qui commence par une espace la perdrait au decoupage en mots :
        # sans cela, "**gras** (suite)" se colle en "gras(suite)".
        if contenu[:1].isspace() and pdf.get_x() > debut:
            pdf.cell(pdf.get_string_width(" "), hauteur, " ")
        for mot in re.findall(r"\S+\s*", contenu):
            largeur = pdf.get_string_width(mot)
            if pdf.get_x() - MARGE + largeur > largeur_max + (debut - MARGE) and pdf.get_x() > debut:
                pdf.ln(hauteur)
                pdf.set_x(debut)
                mot = mot.lstrip()
                largeur = pdf.get_string_width(mot)
            pdf.cell(largeur, hauteur, mot)
    pdf.ln(hauteur)
    pdf.set_x(MARGE)


# --------------------------------------------------------------------------
# Tableaux
# --------------------------------------------------------------------------


def texte_nu(cellule):
    return re.sub(r"[*`]", "", cellule).strip()


def dessiner_tableau(pdf, lignes):
    """Rend un tableau markdown. lignes[0] = entete, lignes[1] = alignements."""
    entete = [texte_nu(c) for c in lignes[0]]
    aligns = []
    for spec in lignes[1]:
        spec = spec.strip()
        aligns.append("R" if spec.endswith(":") and not spec.startswith(":") else "L")
    corps = lignes[2:]

    # Largeur de colonne proportionnelle au contenu le plus long, dans des bornes.
    poids = []
    for i in range(len(entete)):
        longueurs = [len(entete[i])] + [len(texte_nu(l[i])) for l in corps if i < len(l)]
        poids.append(max(6, min(max(longueurs), 46)))
    total = sum(poids)
    largeurs = [LARGEUR_UTILE * p / total for p in poids]

    def hauteur_ligne(cellules, taille, gras=False):
        """Nombre de lignes de texte necessaires pour la cellule la plus haute.

        On demande le decoupage reel a fpdf plutot que de l'estimer : une
        estimation trop juste faisait deborder la derniere ligne hors du cadre.
        Le style compte, le gras etant plus large que le romain.
        """
        n = 1
        for i, c in enumerate(cellules[:len(largeurs)]):
            style = "B" if (gras or "**" in c) else ""
            pdf.set_font("BP", style, taille)
            lignes = pdf.multi_cell(largeurs[i] - 3, h - 0.6, texte_nu(c),
                                    dry_run=True, output="LINES")
            n = max(n, len(lignes) or 1)
        return n

    taille = 8.5 if len(entete) > 4 else 9
    h = 5.0

    def rendre(cellules, gras, fond):
        n = hauteur_ligne(cellules, taille, gras)
        haut = h * n
        if pdf.get_y() + haut > 297 - 22:
            pdf.add_page()
        y0 = pdf.get_y()
        x = MARGE
        for i, largeur in enumerate(largeurs):
            cellule = cellules[i] if i < len(cellules) else ""
            if fond:
                pdf.set_fill_color(*FOND_ENTETE)
                pdf.rect(x, y0, largeur, haut, style="F")
            style = "B" if (gras or "**" in cellule) else ""
            pdf.set_font("BP", style, taille)
            pdf.set_text_color(*NOIR)
            pdf.set_xy(x + 1.5, y0 + 0.6)
            pdf.multi_cell(largeur - 3, h - 0.6, texte_nu(cellule),
                           align=aligns[i] if i < len(aligns) else "L")
            x += largeur
        pdf.set_draw_color(*GRIS_CLAIR)
        pdf.set_line_width(0.15)
        pdf.line(MARGE, y0 + haut, MARGE + LARGEUR_UTILE, y0 + haut)
        pdf.set_xy(MARGE, y0 + haut)

    pdf.ln(1.5)
    rendre(entete, True, True)
    for ligne in corps:
        rendre(ligne, False, False)
    pdf.ln(3)


def dessiner_cadre(pdf, contenu):
    """Rend un bloc encadre. Vide, il devient une zone de notes lignee."""
    utiles = [l for l in contenu if l.strip()]
    lignes_vides = max(4, len(contenu)) if not utiles else len(utiles)
    hauteur_ligne = 7.5 if not utiles else 5.0
    haut = lignes_vides * hauteur_ligne + 3

    if pdf.get_y() + haut > 297 - 22:
        pdf.add_page()

    pdf.ln(1)
    y0 = pdf.get_y()
    pdf.set_draw_color(*GRIS_CLAIR)
    pdf.set_line_width(0.2)
    pdf.rect(MARGE, y0, LARGEUR_UTILE, haut)

    if utiles:
        pdf.set_font("BP", "", 9)
        pdf.set_text_color(*NOIR)
        for n, l in enumerate(utiles):
            pdf.set_xy(MARGE + 2, y0 + 1.5 + n * hauteur_ligne)
            pdf.cell(LARGEUR_UTILE - 4, hauteur_ligne, l.strip())
    else:
        # Lignes de guidage pour ecrire a la main.
        pdf.set_draw_color(233, 230, 226)
        pdf.set_line_width(0.15)
        for n in range(1, lignes_vides):
            y = y0 + n * hauteur_ligne
            pdf.line(MARGE + 3, y, MARGE + LARGEUR_UTILE - 3, y)

    pdf.set_xy(MARGE, y0 + haut)
    pdf.ln(3)


# --------------------------------------------------------------------------
# Parcours du markdown
# --------------------------------------------------------------------------


def couper_tableau(ligne):
    return [c for c in ligne.strip().strip("|").split("|")]


def construire(chemin_md, chemin_pdf, avec_garde=True):
    lignes_md = Path(chemin_md).read_text(encoding="utf-8").split("\n")

    # Le titre du document vient des deux premiers titres du markdown.
    titre = sous_titre = ""
    for l in lignes_md[:8]:
        if l.startswith("# ") and not titre:
            titre = l[2:].strip()
        elif l.startswith("## ") and not sous_titre:
            sous_titre = l[3:].strip()

    pdf = BusinessPlan(titre or "Business plan", sous_titre)
    pdf.set_title(titre or "Business plan")

    # --- Page de garde ---------------------------------------------------
    pdf.page_de_garde = avec_garde
    if not avec_garde:
        pdf.add_page()
        return finir(pdf, lignes_md, titre, sous_titre, chemin_pdf)
    pdf.add_page()
    pdf.set_y(95)
    pdf.set_font("BP", "", 10)
    pdf.set_text_color(*ACCENT)
    pdf.cell(0, 6, titre.upper() if titre else "BUSINESS PLAN",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_draw_color(*ACCENT)
    pdf.set_line_width(0.4)
    pdf.line(MARGE, pdf.get_y(), MARGE + 28, pdf.get_y())
    pdf.ln(8)
    pdf.set_font("BP", "B", 26)
    pdf.set_text_color(*NOIR)
    pdf.multi_cell(LARGEUR_UTILE, 11, sous_titre or "", align="L")
    pdf.ln(6)
    pdf.set_font("BP", "", 10.5)
    pdf.set_text_color(*GRIS)
    for l in lignes_md[:12]:
        if l.startswith("**Version"):
            pdf.cell(0, 6, texte_nu(l), new_x="LMARGIN", new_y="NEXT")
            break

    # --- Corps -----------------------------------------------------------
    pdf.add_page()
    return finir(pdf, lignes_md, titre, sous_titre, chemin_pdf)


def finir(pdf, lignes_md, titre, sous_titre, chemin_pdf):
    """Parcourt le markdown et ecrit le corps du document."""
    i = 0
    premiers_titres_sautes = 0
    while i < len(lignes_md):
        ligne = lignes_md[i].rstrip()

        if not ligne.strip():
            i += 1
            continue

        # Tableau
        if ligne.lstrip().startswith("|"):
            bloc = []
            while i < len(lignes_md) and lignes_md[i].lstrip().startswith("|"):
                bloc.append(couper_tableau(lignes_md[i]))
                i += 1
            if len(bloc) >= 2:
                dessiner_tableau(pdf, bloc)
            continue

        # Bloc encadre : sert de zone de prise de notes quand il est vide
        if ligne.lstrip().startswith("```"):
            i += 1
            contenu = []
            while i < len(lignes_md) and not lignes_md[i].lstrip().startswith("```"):
                contenu.append(lignes_md[i].rstrip())
                i += 1
            i += 1  # la fermeture
            dessiner_cadre(pdf, contenu)
            continue

        # Separateur
        if re.fullmatch(r"-{3,}", ligne.strip()):
            pdf.ln(2)
            pdf.set_draw_color(*GRIS_CLAIR)
            pdf.set_line_width(0.2)
            pdf.line(MARGE, pdf.get_y(), MARGE + LARGEUR_UTILE, pdf.get_y())
            pdf.ln(4)
            i += 1
            continue

        # Titres
        if ligne.startswith("### "):
            if pdf.get_y() > 240:
                pdf.add_page()
            pdf.ln(3)
            pdf.set_font("BP", "B", 11)
            pdf.set_text_color(*NOIR)
            pdf.multi_cell(LARGEUR_UTILE, 6, texte_nu(ligne[4:]), align="L")
            pdf.ln(1)
            i += 1
            continue

        if ligne.startswith("## "):
            premiers_titres_sautes += 1
            if premiers_titres_sautes == 1 and sous_titre and texte_nu(ligne[3:]) == sous_titre:
                i += 1
                continue
            if pdf.get_y() > 215:
                pdf.add_page()
            pdf.ln(5)
            pdf.set_font("BP", "B", 15)
            pdf.set_text_color(*ACCENT)
            pdf.multi_cell(LARGEUR_UTILE, 8, texte_nu(ligne[3:]), align="L")
            pdf.set_draw_color(*ACCENT)
            pdf.set_line_width(0.3)
            pdf.line(MARGE, pdf.get_y() + 1, MARGE + 22, pdf.get_y() + 1)
            pdf.ln(4)
            i += 1
            continue

        if ligne.startswith("# "):
            i += 1  # deja sur la page de garde
            continue

        # Citation
        if ligne.startswith(">"):
            bloc = []
            while i < len(lignes_md) and lignes_md[i].startswith(">"):
                bloc.append(lignes_md[i].lstrip("> ").rstrip())
                i += 1
            texte = " ".join(x for x in bloc if x)
            y0 = pdf.get_y()
            pdf.ln(1)
            ecrire_riche(pdf, texte, 9, hauteur=5.0, couleur=GRIS, indent=5)
            pdf.set_draw_color(*ACCENT)
            pdf.set_line_width(0.6)
            pdf.line(MARGE + 1, y0 + 1, MARGE + 1, pdf.get_y() - 1)
            pdf.ln(3)
            continue

        # Listes
        puce = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", ligne)
        if puce:
            marqueur = "•" if puce.group(2) in "-*" else puce.group(2)
            # Un element de liste peut courir sur plusieurs lignes du markdown.
            # Sans cette agregation, un **gras** ouvert sur une ligne et ferme sur
            # la suivante s'afficherait tel quel, etoiles comprises.
            contenu = [puce.group(3)]
            i += 1
            while (i < len(lignes_md) and lignes_md[i].strip()
                   and not re.match(r"^\s*([-*]|\d+\.)\s", lignes_md[i])
                   and not lignes_md[i].lstrip().startswith(("|", ">", "#", "```"))
                   and not re.fullmatch(r"-{3,}", lignes_md[i].strip())
                   and lignes_md[i].startswith((" ", "\t"))):
                contenu.append(lignes_md[i].strip())
                i += 1
            pdf.set_font("BP", "", 10)
            pdf.set_text_color(*NOIR)
            pdf.set_x(MARGE + 2)
            pdf.cell(5, 5.4, marqueur)
            ecrire_riche(pdf, " ".join(contenu), 10, hauteur=5.4, indent=7)
            # Air apres le dernier element d'une liste, pas entre les puces.
            suivante = lignes_md[i].lstrip() if i < len(lignes_md) else ""
            if not re.match(r"^([-*]|\d+\.)\s", suivante):
                pdf.ln(2)
            continue

        # Paragraphe : on agrege les lignes consecutives
        bloc = []
        while (i < len(lignes_md) and lignes_md[i].strip()
               and not lignes_md[i].lstrip().startswith(("|", ">", "#", "- ", "* "))
               and not re.fullmatch(r"-{3,}", lignes_md[i].strip())
               and not re.match(r"^\s*\d+\.\s", lignes_md[i])):
            bloc.append(lignes_md[i].strip())
            i += 1
        ecrire_riche(pdf, " ".join(bloc), 10)
        pdf.ln(2.2)

    pdf.output(str(chemin_pdf))
    return chemin_pdf


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    avec_garde = "--sans-garde" not in sys.argv
    md = Path(args[0]) if args else DOSSIER / "business-plan.md"
    if not md.exists():
        sys.exit(f"Introuvable : {md}")
    # business-plan.md -> Business-Plan.pdf, trame-appel.md -> Trame-Appel.pdf
    nom = "-".join(mot.capitalize() for mot in md.stem.split("-"))
    sortie = md.with_name(nom + ".pdf")
    construire(md, sortie, avec_garde)
    print(f"Ecrit : {sortie}")


if __name__ == "__main__":
    main()
