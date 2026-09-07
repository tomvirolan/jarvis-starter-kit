# Questionnaire client, PDF à cases cochables

Squelette réutilisable pour faire répondre un prospect par écrit, sur WhatsApp,
sans qu'il ait rien à installer. Les cases sont de vraies cases de formulaire :
il tape dessus du doigt, puis il renvoie le même fichier.

## S'en servir, en 3 étapes

```bash
cp context/templates/questionnaire/exemple-nouveau-client.py \
   context/prospects/<client>/gen_questionnaire.py
# éditer TITLE, INTRO, SECTIONS, OPEN_QUESTIONS, CLOSING
cd context/prospects/<client> && python3 gen_questionnaire.py Client-Questionnaire.pdf
```

Prérequis une seule fois : `pip3 install --user reportlab`

## Les trois types de question

| Écrire | Donne |
|---|---|
| `("La question ?", "yn", None)` | Oui / Non |
| `("La question ?", "ynd", None)` | Oui / Non + "Je ne sais pas" |
| `("La question ?", "abc", [("A", "..."), ("B", "...")])` | choix empilés |

`OPEN_QUESTIONS` ajoute des champs où le client écrit librement. En garder peu :
c'est ce qui fait abandonner.

## Les règles qui font que ça marche

- **Ne jamais reposer une question déjà répondue** dans un appel ou un vocal.
  Ça montre qu'on n'a pas écouté, et c'est ce qui tue le taux de réponse.
- **Mettre les vrais bloquants en première section**, avec une phrase du genre
  « si tu ne remplis que cette page, je peux déjà avancer ». Beaucoup de clients
  s'arrêtent là, et c'est très bien.
- **Zéro jargon.** Pas de WordPress, pas d'hébergement, pas de CMS. On dit
  « le site », « le paiement », « ton adresse internet ».
- **Poser les décisions de design en validation, pas en affirmation.** Un « non »
  du client sur une piste vaut autant qu'un oui.
- **Envoi :** en pièce jointe WhatsApp directement. WhatsApp lit les PDF
  nativement. Pas d'hébergeur externe : les services anonymes gratuits ne sont
  plus fiables et ajoutent un point de rupture pour rien.
- Accents autorisés. Pas de tirets cadratins ni de guillemets typographiques.

## Fichiers

| Fichier | Rôle |
|---|---|
| `questionnaire_pdf.py` | Le moteur. Ne pas le modifier pour un client |
| `exemple-nouveau-client.py` | Le squelette à copier |

Cas réel complet : `context/prospects/luxor/gen_questionnaire_site_form.py`
(48 questions, 4 pages).
