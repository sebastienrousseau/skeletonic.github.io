---
title: "Sécurité et chaîne d'approvisionnement de Skeletonic CSS"
description: "Comment le projet Skeletonic protège sa compilation et ses publications, publie l'inventaire de ses composants et traite les signalements de sécurité."
layout: page
permalink: https://skeletonic.com/fr/securite/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "sécurité CSS, SBOM, CycloneDX, provenance npm, OpenSSF Scorecard, chaîne d'approvisionnement"
language: fr
schema_type: "TechArticle"
translation_key: "/security/"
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
headline: "Pratiques de sécurité et de publication de Skeletonic"
---

Chaque version de Skeletonic inclut des liens vers les sources, les sommes de contrôle des fichiers et la provenance du paquet, pour que vous puissiez relier le CSS installé à une compilation précise.

## Vérifier une version

[L'archive des versions GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/releases) répertorie les sommes de contrôle SHA-256 des paquets mis en ligne. L'archive tar npm contient aussi une nomenclature logicielle (SBOM) CycloneDX dans `sbom.json`.

Pour connaître la version du paquet indiquée dans sa SBOM, installez le paquet et exécutez cette commande depuis votre projet :

```sh
jq -r '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/sbom.json
```

## Vérifier la provenance npm

Le paquet npm est lié à sa source et à sa compilation via la [provenance npm](https://docs.npmjs.com/generating-provenance-statements).

## Signaler une vulnérabilité

[Signalez une vulnérabilité en toute confidentialité sur GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new). Indiquez la version du paquet concerné ainsi que les informations permettant au responsable de la maintenance de reproduire et d'évaluer le problème. La [politique de sécurité de la bibliothèque](https://github.com/sebastienrousseau/skeletonic-stylus/security/policy) définit les modalités de signalement, les versions prises en charge et les délais de réponse.
