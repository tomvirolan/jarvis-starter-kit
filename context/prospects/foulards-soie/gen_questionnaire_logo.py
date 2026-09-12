#!/usr/bin/env python3
"""Questionnaire logo, foulards en soie a pointe d'or rose, PDF a cases cochables.

Point de depart : le signe astrologique du Lion, qu'elle veut faire redessiner
en logo. Aucune decision n'est encore prise (pas de nom de marque tranche, pas
d'appel de brief fait), donc ce questionnaire ne suppose rien et pose tout,
contrairement a celui de NPB qui evitait les questions deja repondues.

    python3 gen_questionnaire_logo.py Questionnaire-Logo.pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "templates" / "questionnaire"))
from questionnaire_pdf import generer  # noqa: E402

TITLE = "Don Angel"
SUBTITLE = "Questionnaire logo, à partir du signe du Lion"
INTRO = (
    "Le nom est acté, ce sera Don Angel. Tu m'as envoyé le signe astrologique "
    "du Lion comme base pour ton logo, je veux le redessiner pour toi mais "
    "j'ai besoin de savoir ce que tu gardes de ce symbole et ce que tu veux "
    "raconter avec. Le reste n'est pas encore tranché, donc je te pose tout. "
    "Ouvre le fichier, tape directement dans les cases pour les cocher, puis "
    "renvoie-moi le même fichier. Tout se remplit depuis ton téléphone. Coche "
    "au feeling, il n'y a pas de mauvaise réponse, et laisse vide ce qui ne te "
    "parle pas."
)

SECTIONS = [
    ("L'essentiel, à remplir en priorité",
     "Si tu ne remplis que cette page, je peux déjà avancer.", [
         ("Le Lion, c'est ton signe astrologique à toi ?", "yn", None),
         ("C'est toi seule qui valides le logo final ?", "yn", None),
         ("Tu as une date à tenir (fabricant, lancement, salon) ?", "ynd", None),
         ("Tu veux plusieurs pistes visuelles différentes, ou une seule piste travaillée à fond ?", "abc", [
             ("A", "Plusieurs pistes distinctes, je choisis"),
             ("B", "Une seule piste, mais aboutie"),
         ]),
     ]),

    ("1. Ce qu'on garde du symbole envoyé",
     "C'est la question la plus importante de tout le document. Le signe du "
     "Lion en astrologie est un trait qui s'enroule, une forme abstraite, pas "
     "un lion dessiné avec crinière et tête. Ta réponse ici change tout le "
     "reste du travail.", [
         ("Le symbole envoyé, tu le vois plutôt comment une fois redessiné ?", "abc", [
             ("A", "Le trait abstrait tel quel, juste redessiné plus fin et plus soigné"),
             ("B", "Un lion figuratif, une tête ou une silhouette, inspiré du zodiaque"),
             ("C", "Un mélange : le trait abstrait avec un détail figuratif discret"),
         ]),
         ("Tu tiens à garder exactement cette boucle, ce tracé précis ?", "yn", None),
         ("Ou c'est juste l'idée du Lion qui compte, le trait peut changer complètement ?", "yn", None),
         ("Tu veux qu'un amateur d'astrologie reconnaisse le signe du Lion au premier coup d'oeil ?", "yn", None),
         ("Ça ne te dérange pas que quelqu'un qui ne connaît pas l'astrologie n'y voie qu'une forme, sans faire le lien ?", "yn", None),
     ]),

    ("2. Ce que le Lion doit raconter de la marque", None, [
        ("Le sens que tu veux mettre en avant, c'est plutôt quoi ?", "abc", [
            ("A", "La force et le caractère, le sens classique du Lion"),
            ("B", "L'élégance et la royauté"),
            ("C", "Le soleil et la chaleur, l'élément associé au Lion"),
            ("D", "Un peu des trois, pas de hiérarchie"),
        ]),
        ("Le luxe discret que tu vises pour la marque doit se sentir dans le logo lui-même, pas seulement dans l'emballage ?", "yn", None),
        ("Tu veux ajouter d'autres symboles autour du Lion (étoiles, constellation, soleil) ?", "ynd", None),
        ("Ou le Lion doit rester seul, sans aucune autre référence à l'astrologie ?", "yn", None),
    ]),

    ("3. Où le logo va vivre",
     "C'est la question la plus utile de tout le document, comme pour n'importe "
     "quel logo. Coche tout ce que tu comptes faire, même plus tard.", [
         ("Gravé en tout petit sur la pointe en or rose du foulard elle-même ?", "yn", None),
         ("Imprimé ou tissé directement dans le motif du foulard ?", "ynd", None),
         ("Une étiquette cousue à l'intérieur, ou un tag en carton accroché au foulard ?", "yn", None),
         ("Sur la boîte ou la pochette dans laquelle le foulard est livré ?", "yn", None),
         ("Un site internet ?", "ynd", None),
         ("Photo de profil Instagram, en rond ?", "yn", None),
         ("Une carte de remerciement glissée dans le colis ?", "yn", None),
         ("Des stickers, un tampon encreur ?", "ynd", None),
     ]),

    ("4. La gravure sur la pointe en or rose",
     "Si tu coches oui à la gravure, cette section fixe ce qui est possible ou "
     "pas à cette taille, avant même de dessiner quoi que ce soit.", [
         ("Tu as déjà une idée de la taille de cette pointe, en centimètres ?", "ynd", None),
         ("Le fabricant ou l'atelier t'a déjà parlé d'une contrainte de gravure (profondeur, largeur minimum) ?", "ynd", None),
         ("À cette taille, tu acceptes que le logo gravé soit une version très simplifiée du logo complet ?", "yn", None),
         ("Tu préfères qu'on abandonne l'idée de graver le Lion sur la pointe, et qu'on la garde nue ?", "yn", None),
     ]),

    ("5. Les couleurs",
     "L'or rose est déjà la signature de la marque, choisi pour la pointe du "
     "foulard. La question est de savoir jusqu'où il va dans le logo.", [
         ("Tu veux retrouver cet or rose dans le logo lui-même ?", "yn", None),
         ("Une version toute noire du logo, pour l'imprimer sur fond clair ?", "yn", None),
         ("Une version toute blanche, pour un fond foncé ou une gravure ?", "yn", None),
         ("Tu veux rester sur une seule couleur à la fois, comme sur l'image envoyée, noir sur blanc ?", "yn", None),
         ("Ou tu es ouverte à un effet dégradé, métallisé, plus proche du bijou ?", "yn", None),
     ]),

    ("6. Le nom Don Angel et les lettres",
     "Le nom est fixé, reste à savoir comment le logo doit être construit "
     "pour l'accueillir.", [
         ("Don Angel doit apparaître écrit à côté du Lion dans le logo complet ?", "yn", None),
         ("Ou le Lion doit pouvoir exister seul, sans aucun texte, comme un sceau ?", "yn", None),
         ("Tu veux une version du logo utilisable seule, juste le Lion, même quand le nom est écrit ailleurs ?", "yn", None),
         ("Don Angel, tu le vois écrit comment ?", "abc", [
             ("A", "Don Angel, une majuscule à chaque mot"),
             ("B", "DON ANGEL, tout en majuscules"),
             ("C", "don angel, tout en minuscules"),
         ]),
         ("Une baseline ou une phrase doit accompagner le nom, un jour ?", "ynd", None),
     ]),

    ("7. Tes références et tes interdits",
     "Dis-moi ce que tu ne veux pas. C'est ce qui m'évite de te faire perdre "
     "une semaine sur une piste qui ne te plaira jamais.", [
         ("Tu veux qu'on évite que ça fasse horoscope de magazine, côté New Age un peu kitsch ?", "yn", None),
         ("Tu veux qu'on évite que ça ressemble à une mascotte, un logo de club ou d'école ?", "yn", None),
         ("Tu veux qu'on évite tout ce qui fait trop chargé, trop de détails ?", "yn", None),
         ("Il y a une marque ou un logo existant dont il faut absolument s'éloigner ?", "ynd", None),
         ("Quelqu'un de ton entourage t'a déjà dit ne pas aimer une version du symbole ?", "ynd", None),
     ]),

    ("8. Ce que je te livre à la fin", None, [
        ("Tu veux les fichiers pour pouvoir les donner toi-même à un fabricant ou un graveur ?", "yn", None),
        ("Tu veux les images déjà prêtes pour Instagram (profil, story, post) ?", "yn", None),
        ("Tu veux une fiche simple qui dit quelle version du logo utiliser, et où ?", "yn", None),
        ("Tu veux que je te présente les pistes en direct, plutôt que par message ?", "yn", None),
    ]),
]

OPEN_QUESTIONS = [
    ("lien_astro", "Pourquoi le Lion : raconte-moi (ton signe, une histoire, juste l'esthétique) :"),
    ("nom_sens", "Don Angel, ça veut dire quoi pour toi, d'où ça vient, qu'est-ce que ça raconte :"),
    ("insta", "Ton compte Instagram, si tu en as déjà un :"),
    ("aime", "Une marque ou un logo, mode ou bijou, dont tu aimes le style, et ce qui te plaît dedans :"),
    ("jamais", "Une chose que tu ne veux surtout pas voir dans ce logo :"),
    ("libre", "Tout ce que tu veux ajouter et que je n'ai pas demandé :"),
]

CLOSING = ("MERCI", [
    "Renvoie-moi simplement ce fichier une fois rempli.",
    "Si une question ne te parle pas, laisse-la vide, ce n'est pas grave.",
])

PALETTE = {
    "accent": "#B76E79",
    "accent_light": "#EBD3CE",
    "band": "#171014",
}

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "Questionnaire-Logo.pdf"

pages, cases, champs = generer(
    OUT_PATH,
    title=TITLE,
    subtitle=SUBTITLE,
    intro=INTRO,
    sections=SECTIONS,
    open_questions=OPEN_QUESTIONS,
    closing=CLOSING,
    footer="Don Angel - Questionnaire logo",
    palette=PALETTE,
)
print(f"OK -> {OUT_PATH} ({pages} pages, {cases} cases, {champs} champs a écrire)")
