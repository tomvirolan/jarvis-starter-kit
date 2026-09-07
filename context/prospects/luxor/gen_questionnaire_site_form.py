#!/usr/bin/env python3
"""Questionnaire site de Luxor Superworld, PDF a cases cochables.

Contenu uniquement : toute la mise en page vit dans le moteur partage
context/templates/questionnaire/questionnaire_pdf.py.

Usage : python3 gen_questionnaire_site_form.py [sortie.pdf]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import generer  # noqa: E402

TITLE = "LUXOR SUPERWORLD"
SUBTITLE = "Un Monde En Or - questionnaire pour ton nouveau site"
INTRO = (
    "Ouvre ce document, tape directement dans les cases pour les cocher, puis "
    "renvoie-moi le même fichier. Tout se remplit depuis ton téléphone. Les "
    "questions ouvertes sont à la fin, dans des champs où tu peux écrire."
)
LEAD_NOTE = (
    "Si tu n'as le temps que pour une seule page, remplis celle-ci : avec ces "
    "six réponses je peux déjà avancer."
)

SECTIONS = [
    ("L'essentiel, à remplir en priorité", LEAD_NOTE, [
        ("Tu as renouvelé ton adresse internet chez OVH ? Elle expire le 28 septembre.", "ynd", None),
        ("Tu as retrouvé tes identifiants OVH ?", "ynd", None),
        ("Tu peux m'envoyer le fichier de ton logo en bonne qualité ?", "yn", None),
        ("Tu peux me donner la liste de tes bijoux avec les prix ? C'est ce qui bloque tout le reste.", "yn", None),
        ("Ton photographe peut me redonner les photos sans le filigrane et sans la date incrustée ?", "ynd", None),
        ("On met le rachat d'or sur le site ?", "yn", None),
    ]),
    ("1. Tes bijoux", None, [
        ("Toutes tes pièces sont en or 18 carats ?", "yn", None),
        ("Tu vends aussi de l'argent ou d'autres métaux ?", "yn", None),
        ("Tes prix bougent quand le cours de l'or bouge ?", "yn", None),
        ("Tu as des pièces uniques, qui ne se refont pas ?", "yn", None),
        ("Les prix restent affichés sur le site, sur chaque bijou ?", "yn", None),
        ("Sur le site, on montre quoi ?", "abc", [
            ("A", "Tout ton catalogue"),
            ("B", "Une sélection de tes plus belles pièces"),
            ("C", "Uniquement ce qui se vend le plus"),
        ]),
        ("Le rayon textile, on l'annonce dès la mise en ligne ?", "yn", None),
    ]),
    ("2. La confection sur mesure", None, [
        ("Le client arrive en général avec une idée ou un dessin ?", "yn", None),
        ("Tu fais toujours un devis avant de commencer ?", "yn", None),
        ("Tu demandes un acompte ?", "yn", None),
        ("Il y a un délai habituel, à peu près le même à chaque fois ?", "yn", None),
        ("Tu veux un formulaire sur le site pour recevoir les demandes sur mesure ?", "yn", None),
        ("Tu veux montrer des photos de pièces que tu as déjà réalisées ?", "yn", None),
    ]),
    ("3. La réparation", None, [
        ("Tu répares aussi les bijoux qui ne viennent pas de chez toi ?", "yn", None),
        ("Tu répares autre chose que l'or, argent ou montres ?", "yn", None),
        ("Tu veux afficher des tarifs de réparation ? Si non, ce sera \"sur devis\".", "yn", None),
        ("Les réparations se font sur place, dans ta boutique ?", "yn", None),
    ]),
    ("4. Le rachat d'or", "À remplir seulement si tu as coché Oui à la question 6.", [
        ("Tu rachètes de l'or aujourd'hui, en boutique ?", "yn", None),
        ("Tu veux un outil où le client entre le poids et les carats, et voit tout de suite une estimation ?", "yn", None),
        ("Mes prix au gramme sont-ils bons : 9 carats 30 euros, 14 carats 46 euros, 18 carats 59 euros, 24 carats 79 euros ?", "ynd", None),
        ("L'estimation doit s'afficher comme une fourchette, pas comme un prix ferme ?", "yn", None),
    ]),
    ("5. Comment on te contacte", None, [
        ("Le numéro affiché sur le site, c'est celui de la boutique ?", "yn", None),
        ("Tu veux un bouton qui ouvre directement WhatsApp ?", "yn", None),
        ("Tu as une adresse mail professionnelle à afficher ?", "yn", None),
        ("Tu veux aussi un formulaire de contact, en plus des boutons ?", "yn", None),
        ("On affiche la carte avec l'itinéraire jusqu'à la boutique ?", "yn", None),
        ("Ta fiche Google, celle qui s'affiche quand on cherche Luxor, existe et c'est toi qui la gères ?", "ynd", None),
    ]),
    ("6. Le style du site", "Voilà ce que je te propose. Chaque Non m'aide autant qu'un Oui.", [
        ("Un site très sombre, presque noir, comme l'intérieur d'un écrin ?", "yn", None),
        ("L'or seulement par petites touches, les lettres et les traits fins, jamais en grande surface ?", "yn", None),
        ("Un seul bijou par écran, en très grand, plutôt que plein de petites vignettes ?", "yn", None),
        ("Des titres en grandes lettres espacées, classiques, plutôt que modernes et arrondies ?", "yn", None),
        ("Le cerf de ton logo reste tel quel partout, on n'y touche pas ?", "yn", None),
        ("\"Un Monde En Or\" affiché en grand sur la page d'accueil ?", "yn", None),
        ("Les photos, on montre quoi ?", "abc", [
            ("A", "Les bijoux seuls, sur fond noir"),
            ("B", "Les bijoux portés, sur des personnes"),
            ("C", "Les deux, mélangés"),
        ]),
        ("Si tu devais choisir une seule ambiance ?", "abc", [
            ("A", "Sobre et cher, peu d'éléments, beaucoup de noir"),
            ("B", "Chaleureux et lumineux, plus accessible"),
            ("C", "Moderne et graphique, contrastes forts"),
        ]),
    ]),
    ("7. L'effet à l'ouverture", None, [
        ("Ton logo qui apparaît puis se brise en paillettes d'or, c'est bien ça que tu veux ?", "yn", None),
        ("Il ne se joue qu'une seule fois, à la première visite, et jamais ensuite ?", "yn", None),
        ("On peut le passer en touchant l'écran, pour ceux qui sont pressés ?", "yn", None),
    ]),
    ("8. Une fois le site en ligne", None, [
        ("Tu veux pouvoir changer les prix toi-même ?", "yn", None),
        ("Tu veux pouvoir ajouter ou retirer des bijoux toi-même ?", "yn", None),
        ("Tu as un numéro SIRET et une adresse à afficher ? C'est obligatoire sur un site professionnel.", "ynd", None),
        ("On garde la même adresse internet, luxor-superworld.fr ?", "yn", None),
    ]),
]

OPEN_QUESTIONS = [
    ("contact", "Le numéro de téléphone et le mail à afficher sur le site :"),
    ("reseaux", "Les liens exacts de ton Instagram et de ton Facebook :"),
    ("catalogue", "Tes bijoux avec les prix (ou écris simplement : je t'envoie la liste à part) :"),
    ("surmesure", "Comment se passe une commande sur mesure, du début à la fin, en quelques mots :"),
    ("jamais", "Une chose que tu ne veux surtout pas voir sur le site :"),
    ("date", "Une date à laquelle tu voudrais que le site soit en ligne :"),
]

CLOSING = ("MERCI", [
    "Renvoie-moi simplement ce fichier une fois rempli.",
    "Le plus urgent reste ton adresse internet chez OVH : elle expire le 28 septembre,",
    "et si personne ne la renouvelle, n'importe qui peut la reprendre.",
])

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "Luxor-Questionnaire-Site.pdf"

pages, cases, champs = generer(
    OUT_PATH,
    title=TITLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    sections=SECTIONS,
    open_questions=OPEN_QUESTIONS,
    open_title="9. Ce que tu peux m'écrire ici",
    closing=CLOSING,
    footer="LUXOR SUPERWORLD - Un Monde En Or",
)
print(f"OK -> {OUT_PATH} ({pages} pages, {cases} cases, {champs} champs a ecrire)")
