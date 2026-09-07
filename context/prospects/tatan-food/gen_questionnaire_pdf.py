#!/usr/bin/env python3
"""Génère un PDF de questionnaire oui/non à partir d'une structure de données.
Réutilisable pour d'autres clients (Luxor, etc.) : changer TITLE, INTRO et SECTIONS.
"""
import sys
from fpdf import FPDF

ORANGE = (230, 100, 30)
DARK = (35, 35, 35)
GREY = (110, 110, 110)
LINE = (225, 225, 225)

TITLE = "Tatane Food - questionnaire rapide"
SUBTITLE = "Réponds en cochant les cases, ou en m'envoyant les numéros avec oui / non."

INTRO = (
    "Coche ce qui te correspond directement sur ton téléphone (avec un stylet, "
    "ou en annotant la photo), ou renvoie-moi juste la liste des numéros avec "
    "\"oui\" ou \"non\". Les deux dernières questions ne sont pas des cases, "
    "juste écris la réponse en dessous."
)

SECTIONS = [
    ("1. Ta carte", [
        ("Ta carte a changé depuis ton flyer de 2022 ?", "yn"),
        ("Les Tresse Royales, c'est toujours ton produit principal ?", "yn"),
        ("Ta carte change chaque semaine ? (si non, elle est fixe)", "yn"),
        ("Tu fais des formules ou des parts familiales ?", "yn"),
    ]),
    ("2. Comment on commande", [
        ("On choisit encore taille, puis viande, puis sauce, puis suppléments,\ncomme sur ton ancien flyer ?", "yn"),
        ("Les suppléments sont payants en plus ?", "yn"),
    ]),
    ("3. La semaine", [
        ("Les commandes ouvrent en début de semaine (lundi) ?", "yn"),
        ("Tu veux une date limite le jeudi soir ?", "yn"),
        ("Le client peut choisir un créneau horaire de livraison ?", "yn"),
    ]),
    ("4. La livraison", [
        ("La livraison est payante ?", "yn"),
        ("Il y a un montant minimum de commande ?", "yn"),
        ("Un client peut venir récupérer chez toi ?", "yn"),
        ("Tu livres toi-même (pas un transporteur) ?", "yn"),
    ]),
    ("5. SumUp", [
        ("Ton compte SumUp est au nom de ton entreprise, pas ton nom perso ?", "yn"),
        ("Tu as un numéro SIRET ?", "yn"),
        ("Les paiements en ligne sont déjà activés sur SumUp,\npas juste le terminal ?", "ynd"),
    ]),
    ("6. Tes photos", [
        ("Tu as au moins 5 ou 6 photos correctes de tes plats ?", "yn"),
        ("Elles sont prises par un photographe, pas juste au téléphone ?", "yn"),
    ]),
    ("7. Le nom", [
        ("On écrit \"Tatane\" avec un E partout sur le site, comme sur ton logo ?", "yn"),
        ("Tu veux \"L'orgasme culinaire assuré\" affiché sur le site,\npas seulement dans le logo ?", "yn"),
    ]),
    ("8. Après la mise en ligne", [
        ("Tu préfères modifier ta carte toi-même sur le site ?\n(si non, c'est moi qui la mets à jour pour toi)", "yn"),
    ]),
]

OPEN_QUESTIONS = [
    "Les communes où tu livres :",
    "Tes produits actuels avec les prix :",
]

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "questionnaire.pdf"


class QPDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8, f"Page {self.page_no()}", align="C")


pdf = QPDF(format="A4", unit="mm")
pdf.set_auto_page_break(auto=True, margin=18)
pdf.set_margins(18, 16, 18)
pdf.add_page()

# Titre
pdf.set_font("Helvetica", "B", 19)
pdf.set_text_color(*DARK)
pdf.cell(0, 10, TITLE, ln=1)

pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(*ORANGE)
pdf.cell(0, 7, SUBTITLE, ln=1)
pdf.ln(2)

# Ligne orange
pdf.set_draw_color(*ORANGE)
pdf.set_line_width(0.8)
pdf.line(18, pdf.get_y(), 192, pdf.get_y())
pdf.ln(5)

# Intro
pdf.set_font("Helvetica", "", 10)
pdf.set_text_color(*DARK)
pdf.multi_cell(0, 5.5, INTRO)
pdf.ln(4)

num = 1
checkbox_size = 4.2

def draw_checkbox(x, y, label):
    pdf.set_draw_color(*DARK)
    pdf.set_line_width(0.3)
    pdf.rect(x, y, checkbox_size, checkbox_size)
    pdf.set_xy(x + checkbox_size + 1.5, y - 0.8)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(20, checkbox_size + 1.5, label)

for section_title, questions in SECTIONS:
    # Vérifier l'espace restant, sinon nouvelle page pour éviter de couper une section
    if pdf.get_y() > 250:
        pdf.add_page()

    pdf.set_font("Helvetica", "B", 12.5)
    pdf.set_text_color(*ORANGE)
    pdf.cell(0, 8, section_title, ln=1)
    pdf.set_text_color(*DARK)

    for question, kind in questions:
        n_lines = question.count("\n") + 1
        pdf.set_font("Helvetica", "", 10.5)
        start_y = pdf.get_y()
        pdf.set_x(18)
        pdf.multi_cell(140, 5.3, f"{num}. {question}")
        end_y = pdf.get_y()
        block_h = end_y - start_y

        cb_y = start_y + max(0, (block_h - checkbox_size) / 2)
        if kind == "yn":
            draw_checkbox(163, cb_y, "Oui")
            draw_checkbox(178, cb_y, "Non")
        elif kind == "ynd":
            cb_y2 = end_y  # sur une ligne dédiée en dessous si besoin
            draw_checkbox(163, cb_y, "Oui")
            draw_checkbox(178, cb_y, "Non")
            pdf.set_xy(18, end_y)
            pdf.set_font("Helvetica", "I", 8.5)
            pdf.set_text_color(*GREY)
            pdf.cell(0, 4.5, "   (ou : je ne sais pas)", ln=1)
            pdf.set_text_color(*DARK)
            end_y = pdf.get_y()

        pdf.set_y(max(end_y, cb_y + checkbox_size) + 2.2)
        pdf.set_draw_color(*LINE)
        pdf.set_line_width(0.15)
        pdf.line(18, pdf.get_y() - 1, 192, pdf.get_y() - 1)
        pdf.ln(1.5)
        num += 1

    pdf.ln(2)

# Questions ouvertes
if pdf.get_y() > 235:
    pdf.add_page()

pdf.set_font("Helvetica", "B", 12.5)
pdf.set_text_color(*ORANGE)
pdf.cell(0, 8, "Les deux trucs à m'écrire", ln=1)
pdf.set_text_color(*GREY)
pdf.set_font("Helvetica", "I", 9.5)
pdf.cell(0, 5.5, "(pas de case ici, juste la réponse en dessous ou en vocal)", ln=1)
pdf.ln(2)

for q in OPEN_QUESTIONS:
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 6, q, ln=1)
    pdf.set_draw_color(*LINE)
    pdf.set_line_width(0.25)
    y = pdf.get_y() + 2
    pdf.line(18, y, 192, y)
    pdf.ln(9)

pdf.output(OUT_PATH)
print(f"OK -> {OUT_PATH}")
