---
title: "Skeletonic CSS | Framework CSS léger et adaptatif"
description: "Créez des sites adaptatifs avec Skeletonic Starter, sous 1 ko gzippé : typographie fluide et mises en page flexibles, formulaires et composants en option."
layout: index
permalink: https://skeletonic.com/fr/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "#315777"
# The manifest uses these keys for the short name and toolbar colour.
short_name: "Skeletonic"
theme-color: "#315777"
keywords: "CSS, stylus, framework CSS, oklch, grille CSS, requêtes de conteneur, transitions d'affichage, couches de cascade CSS, CSS accessible, WCAG 2.2, RTL, sans JavaScript, HTMX"
language: fr
translation_key: "/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
banner: "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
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
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
headline: "CSS adaptatif. Conçu pour rester léger."
lead: "Construisez avec du HTML brut et une seule feuille de style. Obtenez une grille adaptative et une typographie fluide, puis ajoutez des composants lorsque votre projet l'exige."
nav_1_label: "Documentation"
nav_1_url: "/fr/premiers-pas/"
nav_4_label: "Modèles"
nav_4_url: "/templates/"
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
---

<div class="roots-guide">
  <img class="roots-logo" src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Skeletonic" width="642" height="565" fetchpriority="high">
  <div class="roots-start">
    <a class="roots-button" href="#start">Ajouter Skeletonic</a>
    <a class="roots-secondary" href="/fr/composants/">Découvrez les composants</a>
  </div>
  <section class="roots-benefits" aria-label="Ce que vous obtenez">
    <div>
      <h2>Moins de 1 ko gzippé</h2>
      <p>Skeletonic Starter vous offre une typographie fluide, des mises en page adaptatives et des contrôles de base à partir d'une seule feuille de style.</p>
    </div>
    <div>
      <h2>Composants UI optionnels</h2>
      <p>Ajoutez des boutons, des formulaires et des boîtes de dialogue avec la feuille de style UI. La bibliothèque repose sur CSS.</p>
    </div>
    <div>
      <h2>Un thème en CSS</h2>
      <p>Modifiez les couleurs et l'espacement à l'aide des <a href="/fr/tokens/">propriétés personnalisées CSS</a>. Utilisez la source Stylus si vous souhaitez davantage de contrôle.</p>
    </div>
  </section>
  <nav class="roots-nav" aria-label="Sur cette page">
    <a href="#start">Installer</a>
    <a href="#grid">Grille</a>
    <a href="#type">Typographie</a>
    <a href="#forms">Formulaires</a>
    <a href="/examples/">Exemples</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Installer Skeletonic CSS</h2>
    <p><a href="/css/skeletonic-starter.min.css" download>Téléchargez Skeletonic Starter</a> et enregistrez-le à côté de votre fichier HTML. Ajoutez ce lien à l'intérieur de la balise <code>&lt;head&gt;</code>de votre page.</p>
    <pre tabindex="0" role="region" aria-label="Lien vers la feuille de style"><code>&lt;link rel="stylesheet"
  href="skeletonic-starter.min.css"&gt;</code></pre>
    <p>Pour obtenir le Core complet, le bundle UI optionnel ou la source Stylus, consultez le <a href="/fr/premiers-pas/">guide d'installation</a>.</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">Grille adaptative</h2>
    <p>Ajoutez <code>.auto-grid</code> à un conteneur. Ses colonnes se partagent l'espace disponible et s'empilent sur les écrans plus petits.</p>
    <div class="auto-grid roots-grid">
      <div>Première colonne</div>
      <div>Deuxième colonne</div>
    </div>
    <p><a href="/examples/#responsive-grid">Découvrez l'exemple de grille adaptative</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">Typographie fluide</h2>
    <h3 class="roots-type">De la place pour lire sur tous les écrans.</h3>
    <p>Le texte, l'espacement et les éléments de contrôle s'adaptent ensemble à mesure que la fenêtre d'affichage change. Les images s'adaptent à leurs conteneurs tout en conservant leurs proportions. Le corps du texte utilise la police système de votre appareil.</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">Formulaires</h2>
    <p>Découvrez comment Skeletonic met en forme <a href="/fr/composants/#form-fields">les contrôles de formulaire et les états de validation</a>.</p>
    <div id="project-demo" hidden>
      <p>Donnez un nom à votre projet et choisissez le nombre de colonnes à afficher.</p>
      <div class="roots-fields">
        <div>
          <label for="project">Nom du projet</label>
          <input id="project" type="text" maxlength="60" placeholder="Projet du week-end">
        </div>
        <div>
          <label for="layout">Mise en page</label>
          <select id="layout">
            <option value="1">Une seule colonne</option>
            <option value="2">Deux colonnes</option>
            <option value="3">Trois colonnes</option>
          </select>
        </div>
      </div>
      <div class="project-preview" role="group" aria-label="Aperçu de la mise en page">
        <p id="project-preview-name">Projet du week-end</p>
        <div id="project-preview-grid" class="project-preview-grid" data-columns="1" aria-hidden="true">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
    <script src="/js/project-demo.js" defer></script>
  </section>
</div>
