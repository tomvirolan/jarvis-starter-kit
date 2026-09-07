#!/usr/bin/env python3
"""SQUELETTE à copier pour un nouveau prospect.

1. Copier ce fichier dans context/prospects/<nom-du-client>/
2. Remplacer TITLE, SUBTITLE, INTRO, SECTIONS, OPEN_QUESTIONS, CLOSING
3. python3 gen_questionnaire.py Nom-Du-Client-Questionnaire.pdf

Rien d'autre à toucher : la mise en page vient du moteur partagé.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import generer  # noqa: E402

TITLE = "NOM DU CLIENT"
SUBTITLE = "Questionnaire pour ton nouveau site"
INTRO = (
    "Ouvre ce document, tape directement dans les cases pour les cocher, puis "
    "renvoie-moi le même fichier. Tout se remplit depuis ton téléphone. Les "
    "questions ouvertes sont à la fin, dans des champs où tu peux écrire."
)

# (titre de section, note en italique ou None, [questions])
#   ("La question ?", "yn",  None)                     -> Oui / Non
#   ("La question ?", "ynd", None)                     -> Oui / Non / Je ne sais pas
#   ("La question ?", "abc", [("A", "..."), ("B", "")]) -> choix empilés
SECTIONS = [
    ("L'essentiel, à remplir en priorité",
     "Si tu n'as le temps que pour une seule page, remplis celle-ci.", [
         ("Tu peux m'envoyer ton logo en bonne qualité ?", "yn", None),
         ("Tu as un numéro SIRET et une adresse à afficher ?", "ynd", None),
         ("Tu as des photos correctes de ce que tu vends ?", "yn", None),
     ]),
    ("1. Ton activité", None, [
        ("Tes prix sont affichés sur le site ?", "yn", None),
        ("Sur le site, on montre quoi ?", "abc", [
            ("A", "Tout ton catalogue"),
            ("B", "Une sélection"),
            ("C", "Uniquement ce qui se vend le plus"),
        ]),
    ]),
    ("2. Le style du site",
     "Voilà ce que je te propose. Chaque Non m'aide autant qu'un Oui.", [
         ("Des couleurs sombres, sobres, peu d'éléments à l'écran ?", "yn", None),
         ("On garde exactement les couleurs de ton logo ?", "yn", None),
     ]),
    ("3. Une fois le site en ligne", None, [
        ("Tu veux pouvoir modifier tes prix toi-même ?", "yn", None),
        ("Tu veux un bouton qui ouvre directement WhatsApp ?", "yn", None),
    ]),
]

# Pour tout ce qui ne peut pas se fermer en Oui / Non. En garder peu.
OPEN_QUESTIONS = [
    ("contact", "Le numéro de téléphone et le mail à afficher sur le site :"),
    ("reseaux", "Les liens exacts de tes réseaux :"),
    ("jamais", "Une chose que tu ne veux surtout pas voir sur le site :"),
]

CLOSING = ("MERCI", [
    "Renvoie-moi simplement ce fichier une fois rempli.",
])

# Facultatif : les couleurs du client. Sans ça, la palette par défaut s'applique.
PALETTE = {
    "accent": "#B8912F",        # titres de section et filets
    "accent_light": "#E8C97A",  # texte sur les bandeaux sombres
    "band": "#0B0B0B",          # bandeau de titre et de fin
}

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "Questionnaire.pdf"

pages, cases, champs = generer(
    OUT_PATH,
    title=TITLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    sections=SECTIONS,
    open_questions=OPEN_QUESTIONS,
    closing=CLOSING,
    footer=TITLE,
    palette=PALETTE,
)
print(f"OK -> {OUT_PATH} ({pages} pages, {cases} cases, {champs} champs a ecrire)")
