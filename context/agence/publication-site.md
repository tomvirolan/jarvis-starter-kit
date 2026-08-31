# Mettre le site Zilia en ligne (zilia.fr) — checklist

> Objectif : publier le site vitrine sur `zilia.fr` avec un email pro `contact@zilia.fr`.
> Registrar choisi : **OVHcloud** (vend les `.fr` nativement, prix stable ~8-9€/an).
> Hébergement : **Netlify** (gratuit) pour le fichier HTML.
> Statut du domaine au 2026-07-10 : `zilia.fr` **disponible** (confirmé auprès de l'AFNIC).
>
> ⚠️ **Hostinger écarté :** il affichait « zilia.fr n'est plus disponible » (faux, vérifié
> AFNIC) et poussait `zilia.online` à 0,99€ la 1re année **puis 33,99€/an au renouvellement**.
> Piège classique. Prendre le `.fr` chez un vrai registrar français.

---

## Étape 1 — Acheter le domaine chez OVHcloud
- [ ] Aller sur ovhcloud.com, chercher `zilia.fr`, le prendre pour 1 an (~8-9€).
- [ ] **Vérifier le prix de renouvellement** (2e année), pas seulement la promo de la 1re.
- [ ] Ne pas se laisser vendre un gros hébergement : l'hébergement du site sera gratuit (étape 4).

## Étape 2 — Email pro contact@zilia.fr
- [ ] Option gratuite (recommandée pour commencer) : chez OVH, créer une **redirection**
      `contact@zilia.fr` → boîte Gmail perso, puis activer « Envoyer en tant que » dans Gmail.
- [ ] Option email complet plus tard : boîte email OVH (~1€/mois) ou Zoho Mail (gratuit, domaine perso).

## Étape 3 — Récupérer le fichier du site
- [ ] Dans Claude Design : exporter / copier le **code HTML** du site (fichier unique autonome).
- [ ] Le ranger dans le projet : `context/agence/site/index.html` (à versionner dans git).

## Étape 4 — Héberger le site (Netlify, gratuit)
- [ ] Aller sur app.netlify.com/drop, glisser le fichier `index.html` → site en ligne en 30s.
- [ ] Dans Netlify → Domain settings → ajouter `zilia.fr` : Netlify donne les DNS à coller chez OVH.
- [ ] Coller ces DNS dans la zone DNS OVH, attendre la propagation (jusqu'à quelques heures).
- [ ] Vérifier que le site s'affiche sur `zilia.fr`.

## Étape 5 — Finitions
- [ ] Remplacer le lien Facebook `#` du site par la **vraie URL** de la page Facebook Zilia.
- [ ] Ajouter les 3 captures de démos (`captures-site/`) dans la section Réalisations.
- [ ] Tester le site **sur mobile** (majorité des visiteurs).
- [ ] Vérifier que `contact@zilia.fr` reçoit bien un mail de test.

---

## Points de vigilance
- Ne pas payer un gros hébergement : le site est un simple fichier HTML, un plan de base suffit.
- Le domaine est le seul vrai frais indispensable ; tout le reste peut rester léger.
- Une fois en ligne : mettre à jour `context/agence/reseaux-sociaux.md` et le prompt avec l'URL réelle.
