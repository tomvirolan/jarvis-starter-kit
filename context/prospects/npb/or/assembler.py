#!/usr/bin/env python3
"""Injecte les tableaux calcules dans le business plan, puis produit le PDF.

Le business plan rédige le texte et pose des marqueurs :

    {{TABLEAU: Le gramme d'or 18 carats}}

Le marqueur est remplacé par la section de meme titre de previsionnel-tableaux.md.
Aucun chiffre n'est donc recopie a la main : previsionnel.py reste la seule source.

Usage :
    python3 previsionnel.py && python3 assembler.py
"""

import re
import sys
from pathlib import Path

import generer_bp

DOSSIER = Path(__file__).resolve().parent
SOURCE = DOSSIER / "business-plan.md"
TABLEAUX = DOSSIER / "previsionnel-tableaux.md"
ASSEMBLE = DOSSIER / "business-plan-assemble.md"


def sections_calculees():
    """Decoupe previsionnel-tableaux.md en sections, indexees par titre de niveau 2."""
    texte = TABLEAUX.read_text(encoding="utf-8")
    out = {}
    titre, corps = None, []
    for ligne in texte.split("\n"):
        if ligne.startswith("## "):
            if titre:
                out[titre] = "\n".join(corps).strip()
            titre, corps = ligne[3:].strip(), []
        elif titre:
            corps.append(ligne)
    if titre:
        out[titre] = "\n".join(corps).strip()
    return out


def assembler():
    calcule = sections_calculees()
    manquants = []

    def remplacer(m):
        nom = m.group(1).strip()
        if nom not in calcule:
            manquants.append(nom)
            return f"[TABLEAU INTROUVABLE : {nom}]"
        return calcule[nom]

    texte = re.sub(r"\{\{TABLEAU:\s*([^}]+)\}\}", remplacer,
                   SOURCE.read_text(encoding="utf-8"))
    if manquants:
        sys.exit("Marqueurs sans section correspondante : " + ", ".join(manquants)
                 + "\nSections disponibles : " + ", ".join(calcule))
    ASSEMBLE.write_text(texte, encoding="utf-8")
    return texte


def main():
    assembler()
    sortie = DOSSIER / (sys.argv[1] if len(sys.argv) > 1 else "Business-Plan.pdf")
    generer_bp.construire(ASSEMBLE, sortie, avec_garde=True)
    print(f"Ecrit : {sortie}")


if __name__ == "__main__":
    main()
