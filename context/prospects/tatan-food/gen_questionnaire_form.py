#!/usr/bin/env python3
"""Génère un PDF FORMULAIRE avec de vraies cases à cocher interactives (AcroForm).
Réutilisable pour d'autres clients : changer TITLE, INTRO, SECTIONS, OPEN_QUESTIONS.
Fonctionne dans Aperçu (Mac), Adobe Acrobat, et les visionneuses PDF d'iOS/Android
qui supportent les formulaires (la plupart des apps PDF récentes le font).
"""
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor

ORANGE = HexColor("#E6641E")
DARK = HexColor("#232323")
GREY = HexColor("#6E6E6E")
LINE = HexColor("#E1E1E1")

PAGE_W, PAGE_H = A4
MARGIN_L = 18 * 2.834645  # mm -> pt
MARGIN_R = PAGE_W - MARGIN_L
CB_SIZE = 12  # pt

TITLE = "Tatane Food - questionnaire rapide"
SUBTITLE = "Coche directement dans les cases ci-dessous, sur ton telephone ou ton ordi."
INTRO = (
    "Ouvre ce PDF, tape dans les cases pour les cocher, puis renvoie-moi le meme "
    "fichier rempli. Les deux dernieres questions n'ont pas de case, ecris juste "
    "la reponse dans le champ prevu."
)

SECTIONS = [
    ("1. Ta carte", [
        ("Ta carte a change depuis ton flyer de 2022 ?", "yn"),
        ("Les Tresse Royales, c'est toujours ton produit principal ?", "yn"),
        ("Ta carte change chaque semaine ? (si non, elle est fixe)", "yn"),
        ("Tu fais des formules ou des parts familiales ?", "yn"),
    ]),
    ("2. Comment on commande", [
        ("On choisit encore taille, puis viande, puis sauce, puis supplements, comme sur ton ancien flyer ?", "yn"),
        ("Les supplements sont payants en plus ?", "yn"),
    ]),
    ("3. La semaine", [
        ("Les commandes ouvrent en debut de semaine (lundi) ?", "yn"),
        ("Tu veux une date limite le jeudi soir ?", "yn"),
        ("Le client peut choisir un creneau horaire de livraison ?", "yn"),
    ]),
    ("4. La livraison", [
        ("La livraison est payante ?", "yn"),
        ("Il y a un montant minimum de commande ?", "yn"),
        ("Un client peut venir recuperer chez toi ?", "yn"),
        ("Tu livres toi-meme (pas un transporteur) ?", "yn"),
    ]),
    ("5. SumUp", [
        ("Ton compte SumUp est au nom de ton entreprise, pas ton nom perso ?", "yn"),
        ("Tu as un numero SIRET ?", "yn"),
        ("Les paiements en ligne sont deja actives sur SumUp, pas juste le terminal ?", "ynd"),
    ]),
    ("6. Tes photos", [
        ("Tu as au moins 5 ou 6 photos correctes de tes plats ?", "yn"),
        ("Elles sont prises par un photographe, pas juste au telephone ?", "yn"),
    ]),
    ("7. Le nom", [
        ('On ecrit "Tatane" avec un E partout sur le site, comme sur ton logo ?', "yn"),
        ("Tu veux la baseline de ton logo affichee sur le site, pas seulement dans le logo ?", "yn"),
    ]),
    ("8. Apres la mise en ligne", [
        ("Tu preferes modifier ta carte toi-meme sur le site ? (si non, c'est moi qui la mets a jour)", "yn"),
    ]),
]

OPEN_QUESTIONS = [
    ("communes", "Les communes ou tu livres :"),
    ("produits", "Tes produits actuels avec les prix :"),
]

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "questionnaire-formulaire.pdf"

c = canvas.Canvas(OUT_PATH, pagesize=A4)
form = c.acroForm

field_counter = 0


def new_page_header():
    y = PAGE_H - 26 * 2.834645
    return y


def draw_title(y):
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 19)
    c.drawString(MARGIN_L, y, TITLE)
    y -= 18
    c.setFillColor(ORANGE)
    c.setFont("Helvetica", 10.5)
    c.drawString(MARGIN_L, y, SUBTITLE)
    y -= 10
    c.setStrokeColor(ORANGE)
    c.setLineWidth(1.6)
    c.line(MARGIN_L, y, MARGIN_R, y)
    y -= 16
    c.setFillColor(DARK)
    c.setFont("Helvetica", 9)
    text = c.beginText(MARGIN_L, y)
    text.setLeading(12)
    for line in wrap_text(INTRO, "Helvetica", 9, MARGIN_R - MARGIN_L):
        text.textLine(line)
    c.drawText(text)
    y -= (INTRO_LINES_HEIGHT)
    return y - 8


def wrap_text(txt, font, size, max_width):
    words = txt.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if c.stringWidth(trial, font, size) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


INTRO_LINES = wrap_text(INTRO, "Helvetica", 9, MARGIN_R - MARGIN_L)
INTRO_LINES_HEIGHT = len(INTRO_LINES) * 12


def draw_checkbox_pair(y, qname):
    global field_counter
    x_yes = MARGIN_R - 92
    x_no = MARGIN_R - 40
    field_counter += 1
    form.checkbox(
        name=f"{qname}_oui",
        tooltip="Oui",
        x=x_yes, y=y - 2,
        size=CB_SIZE,
        buttonStyle="check",
        borderColor=DARK, fillColor=None,
        textColor=DARK, forceBorder=True,
    )
    c.setFont("Helvetica", 9)
    c.setFillColor(DARK)
    c.drawString(x_yes + CB_SIZE + 3, y, "Oui")

    field_counter += 1
    form.checkbox(
        name=f"{qname}_non",
        tooltip="Non",
        x=x_no, y=y - 2,
        size=CB_SIZE,
        buttonStyle="check",
        borderColor=DARK, fillColor=None,
        textColor=DARK, forceBorder=True,
    )
    c.drawString(x_no + CB_SIZE + 3, y, "Non")


def draw_question_block(y, num, question, kind, qname):
    q_max_width = (MARGIN_R - 100) - MARGIN_L
    lines = wrap_text(f"{num}. {question}", "Helvetica", 10, q_max_width)
    c.setFont("Helvetica", 10)
    c.setFillColor(DARK)
    text = c.beginText(MARGIN_L, y)
    text.setLeading(13)
    for line in lines:
        text.textLine(line)
    c.drawText(text)

    block_h = len(lines) * 13
    cb_y = y - (block_h / 2) + 3
    draw_checkbox_pair(cb_y, qname)

    if kind == "ynd":
        c.setFont("Helvetica-Oblique", 7.5)
        c.setFillColor(GREY)
        c.drawString(MARGIN_L, y - block_h - 2, "(si tu ne sais pas, laisse les deux cases vides)")
        block_h += 12

    new_y = y - block_h - 6
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(MARGIN_L, new_y + 2, MARGIN_R, new_y + 2)
    return new_y - 6


def draw_section_title(y, title):
    c.setFont("Helvetica-Bold", 12.5)
    c.setFillColor(ORANGE)
    c.drawString(MARGIN_L, y, title)
    return y - 16


def draw_open_field(y, label, qname):
    c.setFont("Helvetica-Bold", 10.5)
    c.setFillColor(DARK)
    c.drawString(MARGIN_L, y, label)
    y -= 14
    form.textfield(
        name=qname,
        tooltip=label,
        x=MARGIN_L, y=y - 26,
        width=MARGIN_R - MARGIN_L, height=34,
        borderStyle="underlined",
        borderColor=LINE, fillColor=None,
        textColor=DARK, fontSize=10,
        forceBorder=True,
    )
    return y - 38


BOTTOM_LIMIT = 40 * 2.834645

y = new_page_header()
y = draw_title(y)

num = 1
for section_title, questions in SECTIONS:
    if y < BOTTOM_LIMIT + 60:
        c.showPage()
        y = new_page_header()
    y = draw_section_title(y, section_title)
    for question, kind in questions:
        if y < BOTTOM_LIMIT:
            c.showPage()
            y = new_page_header()
        qname = f"q{num}"
        y = draw_question_block(y, num, question, kind, qname)
        num += 1
    y -= 6

if y < BOTTOM_LIMIT + 80:
    c.showPage()
    y = new_page_header()

c.setFont("Helvetica-Bold", 12.5)
c.setFillColor(ORANGE)
c.drawString(MARGIN_L, y, "Les deux trucs a m'ecrire")
y -= 14
c.setFont("Helvetica-Oblique", 9)
c.setFillColor(GREY)
c.drawString(MARGIN_L, y, "(pas de case ici, ecris directement dans le champ)")
y -= 18

for qname, label in OPEN_QUESTIONS:
    if y < BOTTOM_LIMIT + 50:
        c.showPage()
        y = new_page_header()
    y = draw_open_field(y, label, qname)
    y -= 8

c.save()
print(f"OK -> {OUT_PATH}")
