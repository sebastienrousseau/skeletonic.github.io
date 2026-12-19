---
title: "Comparatif de taille des bundles CSS | Skeletonic"
description: "Comparez les tailles minifiées, gzip et Brotli de frameworks CSS dans un comparatif daté, et refaites les mesures à partir des fichiers du CDN."
layout: page
permalink: https://skeletonic.com/fr/benchmarks/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "taille du framework CSS, benchmark Brotli, taille de Tailwind v4, taille de Pico CSS, taille de Bulma, taille de Bootstrap, taille de skeletonic stylus"
language: "fr"
schema_type: "TechArticle"
translation_key: "/benchmarks/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS open source qui démarre sous 1 ko gzippé, avec des mises en page adaptatives, une typographie fluide et des composants d'interface optionnels."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.16"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/premiers-pas/"
nav_2_label: "Composants"
nav_2_url: "/fr/composants/"
nav_3_label: "Exemples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "À propos"
foot_a_1_label: "À propos"
foot_a_1_url: "/fr/a-propos/"
foot_a_2_label: "Réalisé avec SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Mentions légales"
foot_b_1_label: "Accessibilité"
foot_b_1_url: "/fr/accessibilite/"
foot_b_2_label: "Conditions d'utilisation"
foot_b_2_url: "/fr/conditions/"
foot_b_3_label: "Politique de confidentialité"
foot_b_3_url: "/fr/confidentialite/"
foot_c_title: "Assistance"
foot_c_1_label: "Nous contacter"
foot_c_1_url: "/fr/contact/"
foot_d_title: "Suivez-nous"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Comparatif de taille des bundles CSS"
---

<style>
  .calc-row { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
  .calc-field { flex: 1; min-inline-size: 200px; }
  .calc-label { display: block; margin-block-end: .5rem; font-weight: 600; }
  .calc-input { inline-size: 100%; padding: .5rem; border: 1px solid var(--line-soft); border-radius: .375rem; background: var(--surface); color: var(--ink); }
</style>

La taille d'un bundle dépend de ce que vous chargez. Ce comparatif relève les tailles (minifiées, compressées au format gzip et Brotli) des bundles CDN sélectionnés au 30 avril 2026. Les commandes ci-dessous vous permettent de répéter ces mesures pour les versions que vous prévoyez de déployer. Pour connaître les tailles actuelles de Skeletonic Core et UI, consultez le [guide d'installation](/fr/premiers-pas/).

<hr class="hr-text" data-content="Calculateur">

## Mesurer Skeletonic Starter

[Téléchargez la feuille de style Starter exacte](/css/skeletonic-starter.min.css). Exécutez cette commande à partir du dossier dans lequel vous l'avez enregistrée. Elle compte le nombre d'octets après compression gzip au niveau 9 et omet le nom du fichier et l'horodatage de l'en-tête gzip.

```sh
gzip -n -9 -c skeletonic-starter.min.css | wc -c
```

Le résultat mesure la feuille de style Starter. Le tableau ci-dessous reprend les bundles de l'ancien comparatif, dans leurs versions d'origine.

## Calculateur de bande passante et d'économies en direct

Sélectionnez un framework concurrent et estimez les économies de bande passante que Skeletonic apporte à vos utilisateurs sur l'ensemble de votre site.

<div class="calc-card" id="frameworkCalc">
  <div class="calc-row">
    <div class="calc-field">
      <label for="calcFramework" class="calc-label">À comparer avec :</label>
      <select id="calcFramework" class="calc-input">
        <option value="bootstrap" selected>Bootstrap 5.3 (30,9 Ko gzip)</option>
        <option value="tailwind">Tailwind Play CDN (123,1 Ko gzip)</option>
        <option value="bulma">Bulma 1.0 (64,9 Ko gzip)</option>
        <option value="pico">Pico CSS 2.1 (11,6 Ko gzip)</option>
      </select>
    </div>
    <div class="calc-field">
      <label for="calcPages" class="calc-label">Nombre de pages vues par mois (en milliers) :</label>
      <input type="number" id="calcPages" value="50" min="1" max="100000" class="calc-input">
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedBytes">1,1 Go</div>
      <div class="calc-stat-lbl">Bande passante économisée chaque mois</div>
    </div>
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedPercent">75 % plus léger</div>
      <div class="calc-stat-lbl">Réduction de la charge utile</div>
    </div>
  </div>
</div>

<hr class="hr-text" data-content="Résultats">

## Tailles des bundles – nombre d'octets renvoyés par `wc -c`

| Framework | Version | Brut | gzip −9 | brotli -q 11 |
|---|---|---:|---:|---:|
| **Skeletonic** | 2.0.0 | **40 567** | **7 981** | **6 916** |
| Pico CSS | 2.1.1 | 83 319 | 11 651 | 10 098 |
| Bootstrap | 5.3.8 | 232 111 | 30 887 | 22 970 |
| Bulma | 1.0.4 | 677 931 | 64 854 | 36 338 |
| Beer CSS | 4.0.21 | 90 191 | 16 985 | 14 748 |
| Tailwind Play CDN (JS) | dernière | 407 279 | 123 126 | 104 668 |
| Open Props *(tokens uniquement)* | 1.7.23 | 29 566 | 7 682 | 6 250 |
| Shoelace `themes/light.css` *(tokens uniquement)* | 2.20.1 | 19 536 | 4 179 | 3 180 |

Tous les nombres sont exprimés en octets. **Brotli** est le format utilisé par les CDN de production pour la diffusion via HTTPS en 2026 : c'est ce qui compte réellement pour les transferts en conditions réelles.

<hr class="hr-text" data-content="Ce qui a été mesuré">

## Qu'est-ce qui a été mesuré ?

| Clé | URL |
|---|---|
| Skeletonic | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css` |
| Pico CSS | `https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css` |
| Bootstrap | `https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css` |
| Bulma | `https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css` |
| Beer CSS | `https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css` |
| Tailwind Play CDN | `https://cdn.tailwindcss.com` |
| Open Props | `https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css` |
| Shoelace | `https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css` |

<hr class="hr-text" data-content="Réserves">

## Interpréter les chiffres en toute honnêteté

- **Open Props** et **Shoelace `themes/light.css`** sont des bibliothèques de tokens, et non des frameworks de composants. Elles vous fournissent des design tokens de type `--cl-*` ; vous devez toutefois continuer à écrire vous-même chaque composant. Les qualifier de « plus légères » est trompeur sans ce contexte : elles ne répondent pas au même besoin que Skeletonic, Bootstrap, Bulma ou Pico.

- **Tailwind Play CDN** (`cdn.tailwindcss.com`) est un shim JavaScript qui compile les classes utilitaires lors de l'exécution. Les 407 Ko bruts / 123 Ko gzip / 105 Ko brotli correspondent au bundle **JS**, et non au CSS. Une version de production de Tailwind v4 est allégée et pèse généralement bien moins de 10 Ko gzip – mais uniquement si vous avez ajouté le pipeline de compilation Oxide que Skeletonic a été conçu pour éviter. **Si vous souhaitez un CSS sans JavaScript et sans chaîne d’outils, le CDN Tailwind Play est la seule option Tailwind disponible, et il représente la charge utile la plus importante de ce tableau, d’un ordre de grandeur supérieur aux autres.**

- Les chiffres **relatifs à Bootstrap** indiqués ci-dessus concernent uniquement le CSS. La version complète de `bootstrap.bundle.min.js` (Popper + Bootstrap JS, nécessaire pour les fenêtres modales, les menus déroulants et les infobulles) ajoute **environ 81 Ko gzip** de plus. Skeletonic ne livre **aucun** JS.

- Par défaut, **Bulma** intègre tout. Une version modulaire de Bulma est bien plus légère, mais vous oblige à utiliser un pipeline Sass.

- **Pico CSS** est le concurrent le plus proche, dans la même catégorie de poids, qui ne nécessite aucune étape de compilation. Pico est *sans classes* : uniquement du HTML sémantique, pas de système de grille, pas de classes utilitaires, des possibilités de personnalisation limitées. Skeletonic est basé sur les classes ; il présente un compromis ergonomique différent, mais un poids similaire.

- **Skeletonic 2.0.0** intègre la refactorisation RTL de la v2.0.0 (95 déclarations de propriétés logiques, 19 remplacements `[dir="rtl"]`). Le bundle pré-RTL pesait environ 7,5 Ko en gzip – c'est le chiffre historique que vous pourrez retrouver dans d'anciennes documentations.

<hr class="hr-text" data-content="Reproduire">

## Reproduisez en 30 secondes

```bash
mkdir -p /tmp/skel-bench && cd /tmp/skel-bench

curl -sL "https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css" -o skeletonic.css
curl -sL "https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css"                                   -o bootstrap.css
curl -sL "https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css"                                                  -o bulma.css
curl -sL "https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"                                           -o pico.css
curl -sL "https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css"                                       -o open-props.css
curl -sL "https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css"                                       -o beer.css
curl -sL "https://cdn.tailwindcss.com"                                                                              -o tailwind.css
curl -sL "https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css"                      -o shoelace.css

printf '%-14s %10s %10s %10s\n' FILE RAW GZIP BROTLI
for f in *.css; do
  printf '%-14s %10d %10d %10d\n' "$f" \
    "$(wc -c < "$f")" \
    "$(gzip -9c "$f" | wc -c)" \
    "$(brotli -q 11 -c "$f" | wc -c)"
done
```

Si `brotli` n'est pas installé sur votre système, veuillez l'installer : `brew install brotli` sous macOS, `apt-get install brotli` sous Debian/Ubuntu. Les chiffres figurant dans le tableau ci-dessus correspondent exactement aux résultats renvoyés par ces commandes.

[En savoir plus sur le positionnement en 2026 →](/fr/a-propos/) · [Comment installer Skeletonic →](/fr/premiers-pas/)
