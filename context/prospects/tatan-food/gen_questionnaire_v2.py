#!/usr/bin/env python3
"""Questionnaire Tatane Food, round 2 : cases a cocher cliquables (AcroForm).

Reprend le moteur partage (context/templates/questionnaire/questionnaire_pdf.py).
Contrairement a gen_questionnaire_pdf.py (ancienne version fpdf, cases juste
dessinees, pas cliquables) et a gen_questionnaire_form.py (version reportlab
autonome, avant la creation du moteur partage), ce fichier :

  1. Ne repose AUCUNE question deja repondue le 07/09 (cf. roadmap-site.md,
     "Ce que le questionnaire a tranche", questions 1, 3 a 17).
  2. Repose la question 2 (Tresse Royales) sous une forme qui empeche la
     reponse "oui e non" recue la premiere fois.
  3. Ajoute les questions 18 a 21, jamais posees.
  4. Ajoute les points bloquants de la Phase 0 de la roadmap qui n'avaient
     jamais ete formules comme des questions ecrites : statut juridique,
     montant de la livraison, adresse de retrait, budget, acces API SumUp.

Lancer : python3 gen_questionnaire_v2.py Tatane-Food-Questionnaire-Complement.pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import generer  # noqa: E402

TITLE = "TATANE FOOD"
SUBTITLE = "Questionnaire complement, pour boucler le dossier"
INTRO = (
    "Merci pour tes reponses du 07/09, elles m'ont bien avance. Ici, seulement ce "
    "qui manque encore : quelques cases a cocher, et en bas quelques lignes a "
    "m'ecrire. Tape directement dans les cases pour les cocher, puis renvoie-moi "
    "le meme fichier. Tout se remplit depuis ton telephone."
)

PALETTE = {
    "accent": "#E6641E",
    "accent_light": "#F5AD7A",
    "band": "#1A1A1A",
}

SECTIONS = [
    ("1. Les Tresse Royales",
     "La derniere fois la reponse etait \"oui e non\", je n'ai pas pu m'en servir. "
     "Une seule case cette fois.", [
        ("Les Tresse Royales, c'est...", "abc", [
            ("A", "Ton produit phare, a mettre en avant en premier sur le site"),
            ("B", "Un plat parmi d'autres, a egalite avec le reste de la carte"),
            ("C", "Plus vraiment d'actualite, ne pas le mettre en avant"),
        ]),
    ]),
    ("2. Tes photos", None, [
        ("Tes photos de plats sont prises par un photographe, pas juste au telephone ?", "yn", None),
    ]),
    ("3. Le nom de la marque", None, [
        ("On ecrit \"Tatane\" avec un E partout sur le site, comme sur ton logo ?", "yn", None),
    ]),
    ("4. Ta phrase", None, [
        ("Tu veux \"L'orgasme culinaire assure\" affiche sur le site, pas seulement dans le logo ?", "yn", None),
    ]),
    ("5. Apres la mise en ligne", None, [
        ("Tu preferes modifier ta carte toi-meme sur le site ?", "yn", None),
    ]),
    ("6. Ton statut d'entreprise",
     "Le point le plus urgent du dossier : sans reponse ici, le site ne peut pas "
     "etre mis en ligne, meme fini.", [
        ("Tu peux continuer a encaisser normalement avec ton entreprise actuelle en ce moment meme ?", "ynd", None),
    ]),
    ("7. SumUp, un dernier point technique",
     "A vérifier ensemble si besoin, ce n'est pas grave si tu ne sais pas.", [
        ("Dans les reglages de ton compte SumUp, tu vois une rubrique \"API\" ou \"developpeur\" ?", "ynd", None),
    ]),
]

OPEN_QUESTIONS = [
    ("statut_dates", "PRIORITAIRE : la date ou la periode ou tu fermes puis rouvres ton entreprise :"),
    ("carte_prix", "PRIORITAIRE : ta carte actuelle avec les prix (ou renvoie une photo a cote) :"),
    ("communes", "PRIORITAIRE : les communes ou tu livres :"),
    ("tarif_livraison", "PRIORITAIRE : le montant de tes frais de livraison :"),
    ("adresse_retrait", "L'adresse et les horaires ou on peut venir recuperer chez toi :"),
    ("budget", "Le budget que tu as en tete pour ce projet, meme une fourchette large :"),
]

CLOSING = ("MERCI", [
    "Des que j'ai ces reponses, je peux debloquer les phases qui attendent.",
    "Renvoie-moi simplement ce fichier une fois rempli.",
])

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "Tatane-Food-Questionnaire-Complement.pdf"

pages, cases, champs = generer(
    OUT_PATH,
    title=TITLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    sections=SECTIONS,
    open_questions=OPEN_QUESTIONS,
    closing=CLOSING,
    footer="Tatane Food - Questionnaire complement",
    palette=PALETTE,
)
print(f"OK -> {OUT_PATH} ({pages} pages, {cases} cases, {champs} champs a ecrire)")
