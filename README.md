# BG Bâtiment — site web

Site vitrine **bilingue français / turc** de **BG Bâtiment** — électricité, plomberie,
chauffage, ventilation et climatisation en **Île-de-France**.

Le site part d'un template Webflow (« Electrical ») recréé en local, entièrement rebrandé
et personnalisé pour BG Bâtiment.

## Lancer le site en local

```bash
python3 _build/server.py     # puis ouvrir http://127.0.0.1:8787
```

Les chemins sont relatifs : le site fonctionne aussi en `file://` ou via n'importe quel
serveur statique. Liens internes en `…/index.html`.

## Fonctionnalités

- **Bilingue FR / TR** : sélecteur de langue dans l'en-tête (choix mémorisé, sur toutes les pages).
- **Section « Why us »** (grille bento) sur l'accueil.
- **Animations** : apparition des cartes, effets de survol (CSS, sans dépendance).
- **Responsive** : mises en page mobile / tablette / bureau.
- Menu et pied de page nettoyés (uniquement les pages réelles).

## Structure

```
site/                 ← le site (30 pages)
  index.html          ← accueil
  about · services · project · contact · blog · team · service/* · project/* …
  css/electrical.webflow.css   ← styles du template (localisés)
  css/custom.css               ← styles BG Bâtiment (marque, section Why us, anim, toggle)
  js/custom.js                 ← bilingue FR/TR + compteur animé
  assets/                      ← images, SVG, polices, logo, favicon
_build/               ← outils de fabrication (téléchargement, réécriture, rebrand, serveur)
```

## À finaliser

- **Email** : `contact@bg-batiment.fr` est un placeholder — à confirmer.
- **Chiffres** : « 10+ », « 24/7 », « 2 482 chantiers » sont des placeholders.
- **Équipe / avis** : noms d'exemple — à remplacer par les vrais.
- **JS Webflow** (menu déroulant mobile, slider) chargé depuis le CDN Webflow → nécessite
  internet ; le reste (mise en page, images, polices, bilingue, animations) est local.
- **Pages internes** entièrement traduites : Accueil, À propos, Services, Projets, Contact.
  Les pages de détail (service/\*, project/\*, blog, team) restent à traduire.
- Les photos de la section « Why us » proviennent d'un template tiers (Ampora) — vérifier
  la licence avant mise en production ou les remplacer par vos visuels.
