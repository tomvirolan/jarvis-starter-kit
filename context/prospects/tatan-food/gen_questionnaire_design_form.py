#!/usr/bin/env python3
"""Génère le PDF formulaire interactif du questionnaire DESIGN de Tatane Food.
Basé sur gen_questionnaire_form.py, avec en plus un type de question "abc"
(choix multiple A/B/C empilé verticalement, une seule case à cocher par choix).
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
MARGIN_L = 18 * 2.834645
MARGIN_R = PAGE_W - MARGIN_L
CB_SIZE = 12

TITLE = "Tatane Food - questionnaire design"
SUBTITLE = "Coche directement dans les cases, sur ton telephone ou ton ordi."
INTRO = (
    "Ce questionnaire sert a cadrer le style et l'ambiance du site, pas son "
    "fonctionnement. Tape dans les cases pour cocher, puis renvoie-moi le meme "
    "fichier rempli. Les deux dernieres questions n'ont pas de case, ecris juste "
    "la reponse dans le champ prevu."
)

SECTIONS = [
    ("1. Ce que tu as aime chez Burgouz, precisement", [
        ("L'ambiance chaleureuse et les couleurs chaudes (orange brule, mangue, vert) ?", "yn"),
        ("Le fait que tout soit sur une seule page qui raconte : l'accroche, le menu, la livraison, ou te trouver, les avis, plutot que plusieurs pages separees ?", "yn"),
        ("Le ton direct et familier dans les textes, pas formel ni corporate ?", "yn"),
    ]),
    ("2. Tes couleurs a toi vs celles de Burgouz", [
        ("On garde tes couleurs a toi (orange vif, rouge, noir), comme sur ton logo ?", "yn"),
        ("Ou tu es ouvert a des couleurs plus douces facon Burgouz, meme si ca s'eloigne un peu de ton logo actuel ?", "yn"),
    ]),
    ("3. Comment la page est construite", [
        ("Une grande photo ou video de toi ou de tes plats tout en haut de la page ?", "yn"),
        ("Une section avec des avis ou des messages de clients contents, mise en avant ?", "yn"),
        ("Tes zones de livraison affichees de facon visible sur la page ?", "yn"),
    ]),
]

ABC_QUESTION = (
    "L'ambiance generale du site, laquelle te correspond le mieux ?",
    [
        ("A", "Chaleureux et familial, comme Burgouz"),
        ("B", "Festif et energique, couleurs vives et gros contrastes"),
        ("C", "Sobre et epure, peu de couleurs, beaucoup de blanc"),
    ],
)

SECTION_5_TITLE = "5. Ce que tu ne veux surtout pas"
Q10 = ("Il y a des couleurs, un style ou un site que tu n'aimes pas du tout et qu'il faut eviter ?", "yn")

OPEN_QUESTIONS = [
    ("eviter", "Si tu as coche oui a la question precedente, dis-moi quoi eviter :"),
    ("site_aime", "Un site que tu trouves beau, meme hors restauration (n'importe lequel) :"),
]

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "questionnaire-design.pdf"

c = canvas.Canvas(OUT_PATH, pagesize=A4)
form = c.acroForm


def new_page_header():
    return PAGE_H - 26 * 2.834645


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
    for line in INTRO_LINES:
        text.textLine(line)
    c.drawText(text)
    y -= INTRO_LINES_HEIGHT
    return y - 8


def draw_checkbox_pair(y, qname):
    x_yes = MARGIN_R - 92
    x_no = MARGIN_R - 40
    form.checkbox(
        name=f"{qname}_oui", tooltip="Oui",
        x=x_yes, y=y - 2, size=CB_SIZE, buttonStyle="check",
        borderColor=DARK, fillColor=None, textColor=DARK, forceBorder=True,
    )
    c.setFont("Helvetica", 9)
    c.setFillColor(DARK)
    c.drawString(x_yes + CB_SIZE + 3, y, "Oui")

    form.checkbox(
        name=f"{qname}_non", tooltip="Non",
        x=x_no, y=y - 2, size=CB_SIZE, buttonStyle="check",
        borderColor=DARK, fillColor=None, textColor=DARK, forceBorder=True,
    )
    c.drawString(x_no + CB_SIZE + 3, y, "Non")


def draw_question_block(y, num, question, kind, qname, note=None):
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

    if note:
        c.setFont("Helvetica-Oblique", 7.5)
        c.setFillColor(GREY)
        c.drawString(MARGIN_L, y - block_h - 2, note)
        block_h += 12

    new_y = y - block_h - 6
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(MARGIN_L, new_y + 2, MARGIN_R, new_y + 2)
    return new_y - 6


def draw_abc_block(y, num, question, choices):
    q_max_width = MARGIN_R - MARGIN_L
    lines = wrap_text(f"{num}. {question}", "Helvetica", 10, q_max_width)
    c.setFont("Helvetica", 10)
    c.setFillColor(DARK)
    text = c.beginText(MARGIN_L, y)
    text.setLeading(13)
    for line in lines:
        text.textLine(line)
    c.drawText(text)
    y -= len(lines) * 13 + 6

    for letter, label in choices:
        form.checkbox(
            name=f"q{num}_{letter.lower()}", tooltip=label,
            x=MARGIN_L, y=y - 2, size=CB_SIZE, buttonStyle="check",
            borderColor=DARK, fillColor=None, textColor=DARK, forceBorder=True,
        )
        c.setFont("Helvetica-Bold", 9.5)
        c.setFillColor(DARK)
        c.drawString(MARGIN_L + CB_SIZE + 5, y, f"{letter}.")
        c.setFont("Helvetica", 9.5)
        c.drawString(MARGIN_L + CB_SIZE + 18, y, label)
        y -= 16

    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(MARGIN_L, y + 4, MARGIN_R, y + 4)
    return y - 6


def draw_section_title(y, title):
    c.setFont("Helvetica-Bold", 12.5)
    c.setFillColor(ORANGE)
    c.drawString(MARGIN_L, y, title)
    return y - 16


def draw_open_field(y, label, qname):
    q_max_width = MARGIN_R - MARGIN_L
    lines = wrap_text(label, "Helvetica-Bold", 10.5, q_max_width)
    c.setFont("Helvetica-Bold", 10.5)
    c.setFillColor(DARK)
    text = c.beginText(MARGIN_L, y)
    text.setLeading(13)
    for line in lines:
        text.textLine(line)
    c.drawText(text)
    y -= len(lines) * 13 + 4
    form.textfield(
        name=qname, tooltip=label,
        x=MARGIN_L, y=y - 26, width=MARGIN_R - MARGIN_L, height=34,
        borderStyle="underlined", borderColor=LINE, fillColor=None,
        textColor=DARK, fontSize=10, forceBorder=True,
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
        y = draw_question_block(y, num, question, kind, f"q{num}")
        num += 1
    y -= 6

# Section 4 : ambiance générale (A/B/C)
if y < BOTTOM_LIMIT + 80:
    c.showPage()
    y = new_page_header()
y = draw_section_title(y, "4. L'ambiance generale du site")
question_text, choices = ABC_QUESTION
y = draw_abc_block(y, num, question_text, choices)
num += 1
y -= 6

# Section 5 : ce qu'il faut éviter
if y < BOTTOM_LIMIT + 40:
    c.showPage()
    y = new_page_header()
y = draw_section_title(y, SECTION_5_TITLE)
q10_text, q10_kind = Q10
y = draw_question_block(y, num, q10_text, q10_kind, f"q{num}")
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
