#!/usr/bin/env python3
"""Moteur de questionnaire PDF interactif, réutilisable pour n'importe quel prospect.

Produit un PDF avec de VRAIES cases à cocher cliquables (AcroForm), remplissables
au doigt sur un téléphone, sans rien installer. Le client renvoie le même fichier.

Ce fichier ne contient aucune donnée client et n'a pas à être modifié.
Pour un nouveau prospect : copier `exemple-nouveau-client.py`, changer le contenu,
lancer le script. Voir README.md.

Types de question :
  ("La question ?", "yn",  None)              -> Oui / Non à droite
  ("La question ?", "ynd", None)              -> Oui / Non + "Je ne sais pas"
  ("La question ?", "abc", [("A", "..."), ])  -> choix empilés, une case chacun

Dépendance : pip3 install --user reportlab
Les accents passent (encodage WinAnsi). Éviter les tirets cadratins et les
guillemets typographiques.
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor

PAGE_W, PAGE_H = A4
MM = 2.834645
MARGIN_L = 18 * MM
MARGIN_R = PAGE_W - MARGIN_L
CB_SIZE = 12
BOTTOM_LIMIT = 22 * MM

# Palette par défaut, neutre. Chaque client peut passer la sienne.
PALETTE = {
    "accent": "#B8912F",        # titres de section, filets
    "accent_light": "#E8C97A",  # texte sur les bandeaux sombres
    "band": "#0B0B0B",          # bandeau de titre et de clôture
    "text": "#141414",
    "grey": "#6E6E6E",
    "line": "#DDDDDD",
    "white": "#FFFFFF",
}


class _Builder:
    def __init__(self, out_path, title, subtitle, intro, footer, palette):
        p = dict(PALETTE)
        p.update(palette or {})
        self.col = {k: HexColor(v) for k, v in p.items()}
        self.c = canvas.Canvas(out_path, pagesize=A4)
        self.c.setTitle(title if not subtitle else f"{title} - {subtitle}")
        self.form = self.c.acroForm
        self.title = title
        self.subtitle = subtitle
        self.intro = intro
        self.footer = footer or title
        self.page_no = 1

    # --- mesure et texte -------------------------------------------------

    def wrap(self, txt, font, size, max_width):
        words, lines, cur = txt.split(), [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if self.c.stringWidth(trial, font, size) <= max_width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def _lines(self, x, y, lines, font, size, leading, color):
        self.c.setFont(font, size)
        self.c.setFillColor(color)
        t = self.c.beginText(x, y)
        t.setLeading(leading)
        for line in lines:
            t.textLine(line)
        self.c.drawText(t)

    # --- structure de page -----------------------------------------------

    def draw_footer(self):
        self.c.setFont("Helvetica", 7.5)
        self.c.setFillColor(self.col["grey"])
        self.c.drawString(MARGIN_L, 12 * MM, self.footer)
        self.c.drawRightString(MARGIN_R, 12 * MM, str(self.page_no))

    def new_page(self):
        self.draw_footer()
        self.c.showPage()
        self.page_no += 1
        return PAGE_H - 22 * MM

    def draw_cover(self):
        band_h = 42 * MM
        self.c.setFillColor(self.col["band"])
        self.c.rect(0, PAGE_H - band_h, PAGE_W, band_h, stroke=0, fill=1)

        y = PAGE_H - 18 * MM
        self.c.setFillColor(self.col["accent_light"])
        self.c.setFont("Times-Bold", 26)
        self.c.drawString(MARGIN_L, y, self.title)
        y -= 16
        if self.subtitle:
            self.c.setFillColor(self.col["white"])
            self.c.setFont("Helvetica", 10)
            self.c.drawString(MARGIN_L, y, self.subtitle)
            y -= 12
        self.c.setStrokeColor(self.col["accent"])
        self.c.setLineWidth(1.4)
        self.c.line(MARGIN_L, y, MARGIN_L + 60, y)

        y = PAGE_H - band_h - 14
        lines = self.wrap(self.intro, "Helvetica", 9, MARGIN_R - MARGIN_L)
        self._lines(MARGIN_L, y, lines, "Helvetica", 9, 12, self.col["text"])
        return y - len(lines) * 12 - 6

    def section_height(self, title, note):
        h = 19 + 14
        if note:
            h += len(self.wrap(note, "Helvetica-Oblique", 8.5, MARGIN_R - MARGIN_L)) * 11 + 8
        return h

    def draw_section(self, y, title, note):
        self.c.setFont("Helvetica-Bold", 13)
        self.c.setFillColor(self.col["accent"])
        self.c.drawString(MARGIN_L, y, title.upper())
        y -= 5
        self.c.setStrokeColor(self.col["accent"])
        self.c.setLineWidth(1)
        self.c.line(MARGIN_L, y, MARGIN_R, y)
        y -= 14
        if note:
            self.c.setFont("Helvetica-Oblique", 8.5)
            self.c.setFillColor(self.col["grey"])
            for line in self.wrap(note, "Helvetica-Oblique", 8.5, MARGIN_R - MARGIN_L):
                self.c.drawString(MARGIN_L, y, line)
                y -= 11
            y -= 8
        return y

    # --- champs ------------------------------------------------------------

    def checkbox(self, x, y, name, tooltip):
        self.form.checkbox(
            name=name, tooltip=tooltip,
            x=x, y=y, size=CB_SIZE, buttonStyle="check",
            borderColor=self.col["text"], fillColor=None,
            textColor=self.col["text"], forceBorder=True,
        )

    def yes_no(self, y, qname):
        x_yes, x_no = MARGIN_R - 92, MARGIN_R - 40
        for x, val, label in ((x_yes, "oui", "Oui"), (x_no, "non", "Non")):
            self.checkbox(x, y - 2, f"{qname}_{val}", label)
            self.c.setFont("Helvetica", 9)
            self.c.setFillColor(self.col["text"])
            self.c.drawString(x + CB_SIZE + 3, y, label)

    def question_height(self, question, kind, choices, num):
        if kind == "abc":
            lines = self.wrap(f"{num}. {question}", "Helvetica", 10, MARGIN_R - MARGIN_L)
            return len(lines) * 13 + 6 + len(choices) * 16 + 10
        lines = self.wrap(f"{num}. {question}", "Helvetica", 10, (MARGIN_R - 100) - MARGIN_L)
        return len(lines) * 13 + 12 + (16 if kind == "ynd" else 0)

    def draw_question(self, y, num, question, kind, choices, qname):
        if kind == "abc":
            lines = self.wrap(f"{num}. {question}", "Helvetica", 10, MARGIN_R - MARGIN_L)
            self._lines(MARGIN_L, y, lines, "Helvetica", 10, 13, self.col["text"])
            y -= len(lines) * 13 + 6
            for letter, label in choices:
                self.checkbox(MARGIN_L, y - 2, f"{qname}_{letter.lower()}", label)
                self.c.setFont("Helvetica-Bold", 9.5)
                self.c.setFillColor(self.col["text"])
                self.c.drawString(MARGIN_L + CB_SIZE + 5, y, f"{letter}.")
                self.c.setFont("Helvetica", 9.5)
                self.c.drawString(MARGIN_L + CB_SIZE + 18, y, label)
                y -= 16
            self.c.setStrokeColor(self.col["line"])
            self.c.setLineWidth(0.5)
            self.c.line(MARGIN_L, y + 4, MARGIN_R, y + 4)
            return y - 6

        lines = self.wrap(f"{num}. {question}", "Helvetica", 10, (MARGIN_R - 100) - MARGIN_L)
        self._lines(MARGIN_L, y, lines, "Helvetica", 10, 13, self.col["text"])
        block_h = len(lines) * 13
        self.yes_no(y - (block_h / 2) + 3, qname)

        if kind == "ynd":
            cb_y = y - block_h - 4
            self.checkbox(MARGIN_L, cb_y - 2, f"{qname}_nsp", "Je ne sais pas")
            self.c.setFont("Helvetica-Oblique", 9)
            self.c.setFillColor(self.col["grey"])
            self.c.drawString(MARGIN_L + CB_SIZE + 5, cb_y, "Je ne sais pas")
            block_h += 16

        new_y = y - block_h - 6
        self.c.setStrokeColor(self.col["line"])
        self.c.setLineWidth(0.5)
        self.c.line(MARGIN_L, new_y + 2, MARGIN_R, new_y + 2)
        return new_y - 6

    def draw_open_field(self, y, label, qname):
        lines = self.wrap(label, "Helvetica-Bold", 10, MARGIN_R - MARGIN_L)
        self._lines(MARGIN_L, y, lines, "Helvetica-Bold", 10, 13, self.col["text"])
        y -= len(lines) * 13 + 4
        self.form.textfield(
            name=qname, tooltip=label,
            x=MARGIN_L, y=y - 30, width=MARGIN_R - MARGIN_L, height=38,
            borderStyle="underlined", borderColor=self.col["line"], fillColor=None,
            textColor=self.col["text"], fontSize=10, forceBorder=True,
        )
        return y - 42

    def draw_closing(self, y, heading, lines):
        band_h = 30 * MM
        band_bottom = 18 * MM
        if y - 14 < band_bottom + band_h:
            y = self.new_page()
        self.c.setFillColor(self.col["band"])
        self.c.rect(0, band_bottom, PAGE_W, band_h, stroke=0, fill=1)
        ty = band_bottom + band_h - 22
        self.c.setFillColor(self.col["accent_light"])
        self.c.setFont("Times-Bold", 15)
        self.c.drawString(MARGIN_L, ty, heading)
        ty -= 16
        self.c.setFillColor(self.col["white"])
        self.c.setFont("Helvetica", 9)
        for line in lines:
            self.c.drawString(MARGIN_L, ty, line)
            ty -= 12


def generer(out_path, *, title, intro, sections, subtitle="", open_questions=(),
            open_title="Ce que tu peux m'écrire ici",
            open_note="Pas de case ici, écris directement dans les champs.",
            closing=None, footer=None, palette=None, start_num=1):
    """Génère le PDF et retourne (nb_pages, nb_cases, nb_champs_texte).

    sections        : [(titre, note|None, [(question, kind, choices|None), ...]), ...]
    open_questions  : [(nom_technique, libellé), ...]
    closing         : (titre, [ligne, ...]) ou None
    palette         : surcharge partielle de PALETTE
    """
    b = _Builder(out_path, title, subtitle, intro, footer, palette)
    y = b.draw_cover()

    num = start_num
    n_cb = 0
    for sec_title, note, questions in sections:
        needed = b.section_height(sec_title, note) + b.question_height(*questions[0], num)
        if y - needed < BOTTOM_LIMIT:
            y = b.new_page()
        y = b.draw_section(y, sec_title, note)
        for question, kind, choices in questions:
            if y - b.question_height(question, kind, choices, num) < BOTTOM_LIMIT:
                y = b.new_page()
            y = b.draw_question(y, num, question, kind, choices, f"q{num}")
            n_cb += len(choices) if kind == "abc" else (3 if kind == "ynd" else 2)
            num += 1
        y -= 8

    if open_questions:
        if y - 90 < BOTTOM_LIMIT:
            y = b.new_page()
        y = b.draw_section(y, open_title, open_note)
        for qname, label in open_questions:
            if y - 60 < BOTTOM_LIMIT:
                y = b.new_page()
            y = b.draw_open_field(y, label, qname)
            y -= 6

    if closing:
        b.draw_closing(y, closing[0], closing[1])

    b.draw_footer()
    b.c.save()
    return b.page_no, n_cb, len(open_questions)
