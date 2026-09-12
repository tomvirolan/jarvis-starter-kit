#!/usr/bin/env python3
"""Questionnaire logo NPB, PDF à cases cochables.

Règle appliquée : aucune question déjà répondue lors des deux appels
(marque de vêtements, tout brodé, références Lacoste / Ralph Lauren, drip coupé,
sceau retenu, palette noir / écru / cuivre, couronne) n'est reposée ici.

    python3 gen_questionnaire_logo.py NPB-Questionnaire-Logo.pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import generer  # noqa: E402

TITLE = "NPB"
SUBTITLE = "Questionnaire logo, avant la version finale"
INTRO = (
    "On a déjà tranché ensemble le principal : le sceau, le noir et l'écru, la "
    "couronne cuivre, le baseline Née Pour Briller. Je ne te repose aucune de ces "
    "questions. Ce document sert à régler tout ce qui reste ouvert, et surtout à "
    "savoir où ce logo va vivre pour de vrai. Ouvre le fichier, tape directement "
    "dans les cases pour les cocher, puis renvoie-moi le même fichier. Tout se "
    "remplit depuis ton téléphone. Coche au feeling, il n'y a pas de mauvaise réponse."
)

SECTIONS = [
    ("L'essentiel, à remplir en priorité",
     "Si tu ne remplis que cette page, je peux déjà avancer. Ces six réponses "
     "changent le dessin lui-même.", [
         ("Tu as déjà des vêtements produits, en stock, avec l'ancien logo dessus ?", "yn", None),
         ("Si oui, tu comptes les vendre quand même après le changement de logo ?", "ynd", None),
         ("Tu as déjà un brodeur ou un atelier choisi ?", "ynd", None),
         ("Tu as une date à tenir (lancement, collection, événement) ?", "ynd", None),
         ("C'est toi seul qui valides le logo final ?", "yn", None),
         ("Le nom NPB est déjà déposé à l'INPI ?", "ynd", None),
     ]),

    ("1. Où le logo va vivre sur le vêtement",
     "C'est la question la plus utile de tout le document. Un logo se dessine pour "
     "un emplacement, pas dans le vide. Coche tout ce que tu comptes faire, même plus tard.", [
         ("Petite broderie sur la poitrine, à gauche ?", "yn", None),
         ("Grande broderie dans le dos ?", "yn", None),
         ("Broderie sur la manche ou l'épaule ?", "yn", None),
         ("Broderie dans la nuque, sous le col ?", "yn", None),
         ("Broderie en bas du vêtement, ou en bas de jambe ?", "yn", None),
         ("Étiquette tissée cousue à l'intérieur du col ?", "yn", None),
         ("Étiquette en carton accrochée au vêtement en boutique ?", "yn", None),
         ("Broderie sur casquette ou bonnet ?", "yn", None),
         ("Le logo doit-il aussi pouvoir être imprimé un jour, pas seulement brodé ?", "ynd", None),
     ]),

    ("2. Les vêtements de la première série",
     "Coche ce que tu sors en premier. Ça me dit sur quelles matières tester la broderie.", [
         ("T-shirt ?", "yn", None),
         ("Sweat à capuche ?", "yn", None),
         ("Sweat col rond ?", "yn", None),
         ("Polo ?", "yn", None),
         ("Jogging ou bas de survêtement ?", "yn", None),
         ("Casquette ?", "yn", None),
         ("Un article en cuir ou en simili (sacoche, pochette) ?", "yn", None),
         ("Tu fais aussi des pièces pour homme, ou c'est femme uniquement ?", "abc", [
             ("A", "Femme uniquement"),
             ("B", "Femme surtout, quelques pièces mixtes"),
             ("C", "Vraiment mixte, homme et femme à parts égales"),
         ]),
     ]),

    ("3. Les couleurs de vêtement sur lesquelles je dois tester", None, [
        ("Blanc ?", "yn", None),
        ("Noir ?", "yn", None),
        ("Bleu marine ?", "yn", None),
        ("Beige, écru ou sable ?", "yn", None),
        ("Gris chiné ?", "yn", None),
        ("Une couleur vive (rose, rouge, vert) ?", "yn", None),
    ]),

    ("4. La broderie en pratique",
     "Chaque couleur de fil en plus est un changement d'aiguille chez le brodeur, "
     "donc un coût. Ces réponses fixent la limite du dessin.", [
         ("Ton brodeur t'a donné un prix par couleur de fil ?", "ynd", None),
         ("Tu es d'accord pour rester à deux couleurs de fil maximum ?", "yn", None),
         ("On peut monter à trois couleurs si le rendu le justifie ?", "ynd", None),
         ("Le brodeur t'a demandé un format de fichier précis (DST, PES, EMB) ?", "ynd", None),
         ("Tu veux exactement le même logo sur tous les vêtements ?", "yn", None),
         ("Tu as déjà fait broder un essai avec l'ancien logo ?", "yn", None),
         ("Si oui, le résultat t'a déçu ?", "ynd", None),
     ]),

    ("5. Le petit logo de poitrine",
     "C'est le crocodile de Lacoste : la forme que les gens reconnaîtront de loin. "
     "Chaque Non ici m'aide autant qu'un Oui.", [
         ("Tu acceptes que le petit logo poitrine soit une forme seule, sans les lettres NPB ?", "yn", None),
         ("Ça te va que quelqu'un qui ne connaît pas la marque ne lise pas NPB sur ce petit logo ?", "yn", None),
         ("Le petit logo de poitrine, tu le vois plutôt comment ?", "abc", [
             ("A", "La couronne seule, sans aucune lettre"),
             ("B", "Le sceau entier, juste réduit"),
             ("C", "Les lettres NPB seules, sans le disque"),
             ("D", "Une seule lettre, un N ou un B seul"),
         ]),
         ("Tu veux qu'il se remarque de loin, quitte à être plus gros que la normale ?", "yn", None),
         ("Ou au contraire très discret, comme sur une chemise habillée ?", "yn", None),
     ]),

    ("6. Les lettres et le baseline", None, [
        ("Sur la planche des quatre typographies, laquelle te parle le plus ?", "abc", [
            ("A", "Bodoni, les lettres fines et élégantes"),
            ("B", "Cinzel, les lettres gravées, esprit monument"),
            ("C", "Anton, les lettres épaisses et serrées, esprit street"),
            ("D", "Alfa Slab, les lettres à pieds carrés, esprit collège américain"),
            ("E", "Aucune des quatre, il faut chercher ailleurs"),
        ]),
        ("Tu veux qu'on lise NPB, ou Née Pour Briller en entier, sur les grands supports ?", "abc", [
            ("A", "NPB, et le nom complet en petit dessous"),
            ("B", "Née Pour Briller en entier, en gros"),
            ("C", "Les deux existent, selon le support"),
        ]),
        ("Le baseline Née Pour Briller doit apparaître partout où la place le permet ?", "yn", None),
        ("Tu voudrais une version anglaise du baseline, style Born To Shine ?", "ynd", None),
        ("Tu veux le mot Guadeloupe ou 971 quelque part dans le logo ?", "ynd", None),
        ("Tu veux une année de fondation dans le logo (par exemple EST. 2026) ?", "ynd", None),
    ]),

    ("7. Les versions de couleur dont tu auras besoin", None, [
        ("Une version toute blanche, pour broder sur du vêtement noir ?", "yn", None),
        ("Une version toute noire, sans aucune couleur ?", "yn", None),
        ("Une version dorée, en plus du cuivre, pour des pièces spéciales ?", "ynd", None),
        ("Une version argentée ?", "ynd", None),
        ("Tu veux pouvoir changer la couleur du fil selon la collection ?", "ynd", None),
    ]),

    ("8. Ta cliente et le ton de la marque",
     "Je ne dessine pas pareil pour une fille de 18 ans et pour une femme de 35 ans.", [
         ("Ta cliente a plutôt entre 16 et 25 ans ?", "ynd", None),
         ("Plutôt entre 25 et 40 ans ?", "ynd", None),
         ("Elle achète surtout via Instagram ?", "yn", None),
         ("Tu vends aussi en physique (marché, pop-up, boutique) ?", "ynd", None),
         ("La marque doit être plutôt sobre et chic que voyante ?", "yn", None),
         ("Tu veux que ça sente le luxe, le haut de gamme ?", "yn", None),
         ("Tu veux que ça sente la fierté antillaise, l'ancrage local ?", "ynd", None),
         ("Tu assumes que ce soit une marque qui parle d'abord aux femmes ?", "yn", None),
     ]),

    ("9. Le logo ailleurs que sur le vêtement", None, [
        ("Photo de profil Instagram, en rond ?", "yn", None),
        ("Un site internet ?", "ynd", None),
        ("Les sacs ou le carton d'envoi des commandes ?", "yn", None),
        ("Une carte glissée dans le colis, avec un mot de remerciement ?", "yn", None),
        ("Des stickers ?", "yn", None),
        ("Un tampon encreur ?", "ynd", None),
        ("Une enseigne de boutique, un jour ?", "ynd", None),
        ("Un flocage sur un véhicule ?", "ynd", None),
    ]),

    ("10. Les interdits",
     "Dis-moi ce que tu ne veux pas. C'est ce qui m'évite de te faire perdre une semaine.", [
         ("Tu tiens à garder quelque chose de l'ancien logo ?", "yn", None),
         ("Tu tiens à la fleur de lys ?", "yn", None),
         ("Tu veux qu'on évite tout ce qui fait bijouterie (diamant, brillant) ?", "yn", None),
         ("Tu veux qu'on évite tout ce qui fait tatouage ou gothique ?", "yn", None),
         ("Tu veux qu'on évite les papillons, les fleurs, les coeurs ?", "yn", None),
         ("Il y a une marque locale dont tu ne veux surtout pas te rapprocher ?", "ynd", None),
         ("Quelqu'un de ton entourage t'a dit ne pas aimer le logo actuel ?", "ynd", None),
     ]),

    ("11. Ce que je te livre à la fin", None, [
        ("Tu veux les fichiers pour pouvoir les donner toi-même à n'importe quel brodeur ?", "yn", None),
        ("Tu veux une fiche simple qui dit quel logo utiliser à quelle taille ?", "yn", None),
        ("Tu veux les images déjà prêtes pour Instagram (profil, story, post) ?", "yn", None),
        ("Tu veux des photos de simulation, le logo posé sur un vrai vêtement ?", "yn", None),
        ("Tu veux que je te présente les pistes en direct, plutôt que par message ?", "yn", None),
    ]),
]

OPEN_QUESTIONS = [
    ("societe", "Le nom exact de la société ou de la marque, tel qu'il doit apparaître :"),
    ("insta", "Ton compte Instagram exact, et ceux où tu vends :"),
    ("brodeur", "Le brodeur ou l'atelier, si tu en as déjà un (nom, ville, pays) :"),
    ("aime", "Une marque de vêtement dont tu aimes le logo, et ce qui te plaît dedans :"),
    ("jamais", "Une chose que tu ne veux surtout pas voir dans ton logo :"),
    ("date", "La date que tu dois tenir, s'il y en a une :"),
    ("libre", "Tout ce que tu veux ajouter et que je n'ai pas demandé :"),
]

CLOSING = ("MERCI", [
    "Renvoie-moi simplement ce fichier une fois rempli.",
    "Si une question ne te parle pas, laisse-la vide, ce n'est pas grave.",
])

PALETTE = {
    "accent": "#BE8266",
    "accent_light": "#E3BCA8",
    "band": "#0E0E0F",
}

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "NPB-Questionnaire-Logo.pdf"

pages, cases, champs = generer(
    OUT_PATH,
    title=TITLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    sections=SECTIONS,
    open_questions=OPEN_QUESTIONS,
    closing=CLOSING,
    footer="NPB - Questionnaire logo",
    palette=PALETTE,
)
print(f"OK -> {OUT_PATH} ({pages} pages, {cases} cases, {champs} champs a ecrire)")
