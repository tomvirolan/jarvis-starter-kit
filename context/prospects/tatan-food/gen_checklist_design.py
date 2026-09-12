#!/usr/bin/env python3
"""Checklist PDF interactive, methode design (niveaux 1 et 6, adaptes) pour Tatan Food.

Reprend les briques visuelles du moteur de questionnaire
(context/templates/questionnaire/questionnaire_pdf.py) sans le modifier, pour produire
un document de suivi coche-toi-meme (usage interne, Tom) plutot qu'un questionnaire
a renvoyer par un client.

Contexte : la video source (Jack Roberts, "Insane Claude Design Skills You Need for
$10,000 Websites") propose 7 niveaux pour construire un site de zero (Relume, Higgsfield,
Claude Code, Vercel). Le site Tatan Food reste un site WordPress/WooCommerce : seuls les
niveaux 1 (site de reference) et 6 (sniping UI) s'appliquent, pour muscler la Phase 6
de roadmap-site.md ("Design et contenu"). Le reste ne s'applique pas, voir la section
"Hors perimetre" du document genere.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import _Builder, MARGIN_L, MARGIN_R, CB_SIZE, BOTTOM_LIMIT  # noqa: E402

TITLE = "TATAN FOOD"
SUBTITLE = "Checklist design, adaptee de la methode Jack Roberts (niveaux 1 et 6)"
INTRO = (
    "Le site Tatan Food reste un site WordPress/WooCommerce : la precommande, le "
    "configurateur, les creneaux et le paiement SumUp ne changent pas (roadmap-site.md, "
    "phases 1 a 5 et 7). Seule la Phase 6 (Design et contenu) emprunte deux niveaux de "
    "la methode Jack Roberts : le niveau 1 (site de reference / ADN visuel) et le "
    "niveau 6 (sniping UI). Coche chaque case au fur et a mesure."
)
FOOTER = "Tatan Food - Checklist design"

# Identite deja tranchee dans le brief : orange vif, rouge, noir, chrome.
PALETTE = {
    "accent": "#E8551A",
    "accent_light": "#FFB37A",
    "band": "#0B0B0B",
}

# (titre de niveau, note, [taches])
NIVEAUX = [
    ("Niveau 1 - Site de reference (ADN visuel)",
     "Objectif : confirmer et muscler la direction deja tranchee (orange vif, rouge, "
     "noir, chrome, street food frontal), pas en trouver une nouvelle.", [
        "Chercher 2 a 3 sites de street food ou de restauration qui donnent envie, "
        "pas forcement dans la cuisine antillaise",
        "Noter precisement ce qui cree cet effet : contraste des couleurs, grandes "
        "photos plein cadre, typographie, animations au scroll",
        "Ecarter tout site qui evoque un traiteur familial discret ou classique, ca "
        "trahit l'identite que Tatan Food veut donner",
        "Faire valider les 2 a 3 references choisies aupres du client avant d'aller "
        "plus loin",
    ]),
    ("Niveau 6 - Sniping UI (composants concrets)",
     "Objectif : trouver des idees de composants precis a proposer, pas du code a "
     "copier tel quel. Le theme reste WordPress, Astra ou GeneratePress.", [
        "Parcourir Savee (savee.com) pour des ambiances et mises en page de cartes "
        "produits, bandeaux promo, pages d'accueil food",
        "Parcourir 21st.dev pour des idees de composants interactifs (configurateur "
        "d'options, badge offre flash, compte a rebours avant fermeture des commandes "
        "du jeudi soir)",
        "Retenir 3 a 5 composants precis, avec une capture ou un lien pour chacun",
        "Ecrire le prompt Claude Design a partir de ces references et des reponses au "
        "questionnaire design du client (fichier prompt-claude-design.md)",
        "Generer la maquette et la faire valider par le client avant integration",
        "Integrer uniquement sur le theme leger existant, pas de reconstruction du site",
    ]),
]

HORS_PERIMETRE = (
    "Hors perimetre pour Tatan Food",
    "Ces niveaux de la video ne s'appliquent pas : le site reste un site "
    "WordPress/WooCommerce, pas une application construite de zero.",
    [
        "Niveau 2, Relume (sitemap/wireframe) : l'arborescence est deja fixee par le "
        "catalogue et le tunnel de commande",
        "Niveau 3, Higgsfield (generation d'images/videos) : les photos du client "
        "existent deja, a verifier de ses yeux (Phase 0 de la roadmap)",
        "Niveau 7, deploiement Vercel : reste sur hebergement mutualise francais "
        "(o2switch ou OVH), impose par WordPress",
    ],
)

CLOSING = ("RAPPEL", [
    "Ce document sert a Tom, pas au client.",
    "Une fois les niveaux 1 et 6 coches, reprendre directement la Phase 6 de",
    "roadmap-site.md (ecrire le prompt Claude Design, generer la maquette).",
])


def draw_checklist_section(b, y, title, note, tasks, num_start):
    if y - b.section_height(title, note) < BOTTOM_LIMIT:
        y = b.new_page()
    y = b.draw_section(y, title, note)
    num = num_start
    text_width = (MARGIN_R - MARGIN_L) - (CB_SIZE + 8)
    for task in tasks:
        lines = b.wrap(f"{num}. {task}", "Helvetica", 10, text_width)
        needed = len(lines) * 13 + 10
        if y - needed < BOTTOM_LIMIT:
            y = b.new_page()
        b.checkbox(MARGIN_L, y - 2, f"t{num}", task[:80])
        b._lines(MARGIN_L + CB_SIZE + 8, y, lines, "Helvetica", 10, 13, b.col["text"])
        y -= needed
        num += 1
    return y, num


def draw_notes_section(b, y, title, note, items):
    if y - b.section_height(title, note) < BOTTOM_LIMIT:
        y = b.new_page()
    y = b.draw_section(y, title, note)
    for item in items:
        lines = b.wrap(f"- {item}", "Helvetica", 9.5, MARGIN_R - MARGIN_L)
        needed = len(lines) * 12 + 6
        if y - needed < BOTTOM_LIMIT:
            y = b.new_page()
        b._lines(MARGIN_L, y, lines, "Helvetica", 9.5, 12, b.col["grey"])
        y -= needed
    return y


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "Tatan-Food-Checklist-Design.pdf"
    b = _Builder(out_path, TITLE, SUBTITLE, INTRO, FOOTER, PALETTE)
    y = b.draw_cover()

    num = 1
    for title, note, tasks in NIVEAUX:
        y, num = draw_checklist_section(b, y, title, note, tasks, num)
        y -= 8

    title, note, items = HORS_PERIMETRE
    y = draw_notes_section(b, y, title, note, items)

    b.draw_closing(y, CLOSING[0], CLOSING[1])
    b.draw_footer()
    b.c.save()
    print(f"OK -> {out_path} ({b.page_no} pages)")


if __name__ == "__main__":
    main()
