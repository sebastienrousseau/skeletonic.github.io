---
title: "Composants CSS avec des exemples HTML en direct | Skeletonic"
description: "Boutons, formulaires, cartes, alertes, dialogues et grilles de Skeletonic CSS : testez les aperçus en direct et copiez le HTML du bundle UI optionnel."
layout: page
permalink: https://skeletonic.com/fr/composants/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "composants skeletonic, boutons, cartes, formulaires, alertes, badges, en-tête, barre de navigation, menu « hamburger » en CSS uniquement"
language: fr
translation_key: "/components/"
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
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
nav_4_label: "Modèles"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "À propos"
foot_a_1_label: "À propos"
foot_a_1_url: "/fr/a-propos/"
foot_a_2_label: "Réalisé avec SSG"
foot_a_2_url: "/made-with-ssg/index.html"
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
headline: "Composants CSS"
lead: "Essayez chaque composant, puis copiez son code HTML."
---

<div class="component-guide">

<div class="component-rail"><nav aria-label="Exemples de composants">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Boutons et badges</a>
<ul>
<li><a href="#buttons">Boutons</a></li>
<li><a href="#button-shapes">Formes des boutons</a></li>
<li><a href="#button-groups">Groupes de boutons</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formulaires</a>
<ul>
<li><a href="#form-fields">Champs de formulaire</a></li>
<li><a href="#status-inputs">États de validation</a></li>
<li><a href="#fieldsets">Ensembles de champs</a></li>
<li><a href="#toggles">Interrupteurs</a></li>
<li><a href="#checkboxes">Cases à cocher</a></li>
<li><a href="#radios">Boutons radio</a></li>
<li><a href="#range">Curseur de plage</a></li>
<li><a href="#file-upload">Sélection de fichier</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Retours</a>
<ul>
<li><a href="#alerts">Alertes</a></li>
<li><a href="#loaders">Indicateurs de chargement</a></li>
<li><a href="#progress">Progression</a></li>
<li><a href="#meter">Jauge</a></li>
<li><a href="#skeleton">Squelettes de chargement</a></li>
<li><a href="#empty">États vides</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Cartes et tableaux</a>
<ul>
<li><a href="#cards">Cartes</a></li>
<li><a href="#tables">Tableaux</a></li>
<li><a href="#summary-list">Listes récapitulatives</a></li>
<li><a href="#avatar">Avatars</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Contenu</a>
<ul>
<li><a href="#code-blocks">Code et raccourcis clavier</a></li>
<li><a href="#lists">Listes</a></li>
<li><a href="#dividers">Séparateurs</a></li>
<li><a href="#link-effects">Effets de lien</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Mise en page et médias</a>
<ul>
<li><a href="#grid">Grille</a></li>
<li><a href="#header">En-tête adaptatif</a></li>
<li><a href="#avatars">Cadres multimédias</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navigation</a>
<ul>
<li><a href="#breadcrumb">Fil d'Ariane</a></li>
<li><a href="#steps">Étapes</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Superpositions et contenus repliables</a>
<ul>
<li><a href="#accordions">Accordéons</a></li>
<li><a href="#dropdowns">Menus déroulants</a></li>
<li><a href="#modals">Boîtes de dialogue</a></li>
<li><a href="#tooltips">Infobulles</a></li>
</ul>
</div>
</nav></div>

<div class="component-toolbar">
<details class="component-index">
<summary>Parcourir les composants</summary>
<nav aria-label="Exemples de composants">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Boutons et badges</a>
<ul>
<li><a href="#buttons">Boutons</a></li>
<li><a href="#button-shapes">Formes des boutons</a></li>
<li><a href="#button-groups">Groupes de boutons</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formulaires</a>
<ul>
<li><a href="#form-fields">Champs de formulaire</a></li>
<li><a href="#status-inputs">États de validation</a></li>
<li><a href="#fieldsets">Ensembles de champs</a></li>
<li><a href="#toggles">Interrupteurs</a></li>
<li><a href="#checkboxes">Cases à cocher</a></li>
<li><a href="#radios">Boutons radio</a></li>
<li><a href="#range">Curseur de plage</a></li>
<li><a href="#file-upload">Sélection de fichier</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Retours</a>
<ul>
<li><a href="#alerts">Alertes</a></li>
<li><a href="#loaders">Indicateurs de chargement</a></li>
<li><a href="#progress">Progression</a></li>
<li><a href="#meter">Jauge</a></li>
<li><a href="#skeleton">Squelettes de chargement</a></li>
<li><a href="#empty">États vides</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Cartes et tableaux</a>
<ul>
<li><a href="#cards">Cartes</a></li>
<li><a href="#tables">Tableaux</a></li>
<li><a href="#summary-list">Listes récapitulatives</a></li>
<li><a href="#avatar">Avatars</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Contenu</a>
<ul>
<li><a href="#code-blocks">Code et raccourcis clavier</a></li>
<li><a href="#lists">Listes</a></li>
<li><a href="#dividers">Séparateurs</a></li>
<li><a href="#link-effects">Effets de lien</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Mise en page et médias</a>
<ul>
<li><a href="#grid">Grille</a></li>
<li><a href="#header">En-tête adaptatif</a></li>
<li><a href="#avatars">Cadres multimédias</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navigation</a>
<ul>
<li><a href="#breadcrumb">Fil d'Ariane</a></li>
<li><a href="#steps">Étapes</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Superpositions et contenus repliables</a>
<ul>
<li><a href="#accordions">Accordéons</a></li>
<li><a href="#dropdowns">Menus déroulants</a></li>
<li><a href="#modals">Boîtes de dialogue</a></li>
<li><a href="#tooltips">Infobulles</a></li>
</ul>
</div>
</nav>
</details>
<a href="https://docs.skeletonic.com/components/">Référence complète</a>
</div>

<div class="component-content">

<section class="component-category" aria-labelledby="inputs">

<header class="component-category-header">
<h2 id="inputs">Boutons et badges</h2>
<p>Actions et libellés d'état.</p>
</header>

<article class="component-entry" aria-labelledby="buttons">

<h3 id="buttons">Boutons</h3>
<p class="component-description">Donnez un bouton plein à l'action principale. Utilisez un contour pour une action plus discrète.</p>

<div class="component-preview">
<section aria-labelledby="buttons">
<p>
  <button type="button" class="button primary">Primaire</button>
  <button type="button" class="button secondary">Secondaire</button>
  <button type="button" class="button tertiary">Tertiaire</button>
</p>
</section>
<p class="button-variants">
  <button type="button" class="button primary-outline">Contour primaire</button>
  <button type="button" class="button secondary-outline">Contour secondaire</button>
</p>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;button type="button" class="button primary"&gt;Primary&lt;/button&gt;&#10;&lt;button type="button" class="button secondary"&gt;Secondary&lt;/button&gt;&#10;&lt;button type="button" class="button tertiary"&gt;Tertiary&lt;/button&gt;&#10;&#10;&lt;button type="button" class="button primary-outline"&gt;Primary outline&lt;/button&gt;&#10;&lt;button type="button" class="button secondary-outline"&gt;Secondary outline&lt;/button&gt;</code></pre>
</details>

<p class="component-note">Utilisez <code>&lt;button&gt;</code> pour les actions et <code>&lt;a href&gt;</code> pour les destinations.</p>

</article>

<article class="component-entry" aria-labelledby="button-shapes">

<h3 id="button-shapes">Formes des boutons</h3>
<p class="component-description">Choisissez une forme adaptée au libellé ou à l'icône. Attribuez un nom accessible aux boutons comportant uniquement une icône.</p>

<div class="component-preview">
<section aria-labelledby="button-shapes">
<p>
  <button type="button" class="btn">Carré</button>
  <button type="button" class="btn btn-round" aria-label="Bouton rond">●</button>
  <button type="button" class="btn btn-oval">Ovale</button>
  <button type="button" class="btn btn-outline">Contour</button>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;button type="button" class="btn"&gt;Square&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-round" aria-label="Round button"&gt;●&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-oval"&gt;Oval&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-outline"&gt;Outline&lt;/button&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="button-groups">

<h3 id="button-groups">Groupes de boutons</h3>
<p class="component-description">Regroupez les actions associées. Ajoutez la classe « block » lorsqu'une action doit occuper toute sa ligne.</p>

<div class="component-preview">
<section aria-labelledby="button-groups">
<div class="button-group">
  <a href="#button-groups" class="button primary">Enregistrer</a>
  <a href="#button-groups" class="button secondary">Enregistrer comme brouillon</a>
  <a href="#button-groups" class="button warning">Ignorer</a>
</div>
<p class="demo-spaced">
  <a href="#button-groups" class="button primary block">Appel à l'action en pleine largeur</a>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="button-group"&gt;&#10;  &lt;a href="#button-groups" class="button primary"&gt;Save&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button secondary"&gt;Save as draft&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button warning"&gt;Discard&lt;/a&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;a href="#button-groups" class="button primary block"&gt;Full-width call to action&lt;/a&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="badges">

<h3 id="badges">Badges</h3>
<p class="component-description">Nommez un état ou une catégorie avec un libellé court.</p>

<div class="component-preview">
<section aria-labelledby="badges">
<p>
  <span class="badge">Par défaut</span>
  <span class="badge primary">Primaire</span>
  <span class="badge success">Succès</span>
  <span class="badge warning">Avertissement</span>
  <span class="badge danger">Danger</span>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;span class="badge"&gt;Default&lt;/span&gt;&#10;&lt;span class="badge primary"&gt;Primary&lt;/span&gt;&#10;&lt;span class="badge success"&gt;Success&lt;/span&gt;&#10;&lt;span class="badge warning"&gt;Warning&lt;/span&gt;&#10;&lt;span class="badge danger"&gt;Danger&lt;/span&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="forms">

<header class="component-category-header">
<h2 id="forms">Formulaires</h2>
<p>Champs, libellés et états de saisie.</p>
</header>

<article class="component-entry" aria-labelledby="form-fields">

<h3 id="form-fields">Champs de formulaire</h3>
<p class="component-description">Placez un libellé visible au-dessus de chaque champ. Alignez les contrôles sur le même bord.</p>

<div class="component-preview">
<div class="form-preview">
  <div class="form-preview-fields">
    <div>
      <label for="demo-name">Nom</label>
      <input id="demo-name" type="text" placeholder="Alex Morgan" autocomplete="name">
    </div>
    <div>
      <label for="demo-email">E-mail</label>
      <input id="demo-email" type="email" placeholder="alex@example.com" autocomplete="email">
    </div>
    <div>
      <label for="demo-msg">Message</label>
      <textarea id="demo-msg" rows="3" placeholder="Comment pouvons-nous vous aider ?"></textarea>
    </div>
    <button type="button" class="form-preview-send" popovertarget="form-preview-note">Envoyer un aperçu</button>
  </div>
  <div id="form-preview-note" class="form-preview-note" popover>
    <p>Il s'agit d'une démonstration. Votre message n'a pas été envoyé.</p>
    <button type="button" popovertarget="form-preview-note" popovertargetaction="hide">Fermer</button>
  </div>
</div>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;form&gt;&#10;  &lt;p&gt;* Required&lt;/p&gt;&#10;  &lt;label&gt;Name *&#10;    &lt;input name="name"&#10;      required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Email *&#10;    &lt;input type="email"&#10;      name="email" required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Message&#10;    &lt;textarea name="message"&#10;      rows="3"&gt;&lt;/textarea&gt;&#10;  &lt;/label&gt;&#10;  &lt;button&gt;Send&lt;/button&gt;&#10;&lt;/form&gt;</code></pre>
</details>

<p class="component-note">Expliquez tout indicateur de champ obligatoire et utiliser du texte pour décrire les erreurs de validation.</p>

</article>

<article class="component-entry" aria-labelledby="status-inputs">

<h3 id="status-inputs">États de validation</h3>
<p class="component-description">Associez la couleur d'un champ à un message expliquant son état.</p>

<div class="component-preview">
<section aria-labelledby="status-inputs">
<div class="status-examples" role="group" aria-label="Démo des champs d'état">
  <div><label for="status-primary">Primaire</label><input id="status-primary" type="text" class="input-primary" placeholder="Référence de commande"></div>
  <div><label for="status-success">Enregistré</label><input id="status-success" type="text" class="input-success" value="Alex Morgan"></div>
  <div><label for="status-warning">À vérifier</label><input id="status-warning" type="text" class="input-warning" placeholder="Code postal"></div>
  <div><label for="status-error">Adresse e-mail non valide</label><input id="status-error" type="email" class="input-error" aria-invalid="true" value="not-an-email"></div>
  <div><label for="status-info">Facultatif</label><input id="status-info" type="text" class="input-info" placeholder="Nom de l'entreprise"></div>
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;input type="text"  class="input-primary"   placeholder="Primary"&gt;&#10;&lt;input type="text"  class="input-success"   placeholder="Saved"&gt;&#10;&lt;input type="text"  class="input-warning"   placeholder="Check this"&gt;&#10;&lt;input type="email" class="input-error"     value="not-an-email"&gt;&#10;&lt;input type="text"  class="input-info"      placeholder="FYI"&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="fieldsets">

<h3 id="fieldsets">Ensembles de champs</h3>
<p class="component-description">Regroupez les contrôles associés dans un ensemble de champs et attribuez une légende à ce groupe.</p>

<div class="component-preview">
<section aria-labelledby="fieldsets">
<fieldset>
  <legend>Préférences de notification</legend>
  <p>
    <input id="demo-email-pref" type="checkbox" checked>
    <label for="demo-email-pref">Récapitulatif par e-mail</label>
  </p>
  <p>
    <input id="demo-sms-pref" type="checkbox">
    <label for="demo-sms-pref">Alertes par SMS</label>
  </p>
</fieldset>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Notification preferences&lt;/legend&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="email-pref" type="checkbox" checked&gt;&#10;    &lt;label for="email-pref"&gt;Email digest&lt;/label&gt;&#10;  &lt;/p&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="sms-pref" type="checkbox"&gt;&#10;    &lt;label for="sms-pref"&gt;SMS alerts&lt;/label&gt;&#10;  &lt;/p&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="toggles">

<h3 id="toggles">Interrupteurs</h3>
<p class="component-description">Utilisez un commutateur lorsqu'un paramètre peut être activé ou désactivé.</p>

<div class="component-preview">
<section aria-labelledby="toggles">
<p>
  <label class="demo-toggle-label" for="updates-demo">
    <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
    <span>Activer les mises à jour automatiques</span>
  </label>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;label class="demo-toggle-label" for="updates-demo"&gt;&#10;  &lt;input id="updates-demo" type="checkbox" role="switch" class="toggle" checked&gt;&#10;  &lt;span&gt;Enable Automatic Updates&lt;/span&gt;&#10;&lt;/label&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="checkboxes">

<h3 id="checkboxes">Cases à cocher</h3>
<p class="component-description">Permettez aux utilisateurs de sélectionner autant d'options que nécessaire. Regroupez les choix apparentés sous une même légende.</p>

<div class="component-preview">
<fieldset>
  <legend>Nouvelles versions</legend>
  <label><input type="checkbox" name="updates" value="features" checked> Nouvelles fonctionnalités</label>
  <label><input type="checkbox" name="updates" value="maintenance"> Avis de maintenance</label>
</fieldset>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Release updates&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="features" checked&gt; New features&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="maintenance"&gt; Maintenance notices&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="radios">

<h3 id="radios">Boutons radio</h3>
<p class="component-description">Utilisez les boutons radio pour sélectionner une option parmi une courte liste.</p>

<div class="component-preview">
<fieldset>
  <legend>Mode de livraison</legend>
  <label><input type="radio" name="delivery" value="email" checked> E-mail</label>
  <label><input type="radio" name="delivery" value="workspace"> Boîte de réception de l’espace de travail</label>
</fieldset>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Delivery method&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="email" checked&gt; Email&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="workspace"&gt; Workspace inbox&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="range">

<h3 id="range">Curseur de plage</h3>
<p class="component-description">Permettez aux utilisateurs de choisir une valeur approximative comprise entre les limites affichées.</p>

<div class="component-preview">
<label for="preview-range">Zoom d'aperçu</label>
<input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100">
<p>De 50 % à 150 %</p>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;label for="preview-range"&gt;Preview zoom&lt;/label&gt;&#10;&lt;input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100"&gt;&#10;&lt;p&gt;50% to 150%&lt;/p&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="file-upload">

<h3 id="file-upload">Sélection de fichier</h3>
<p class="component-description">Affichez les formats acceptés à côté du sélecteur de fichiers natif.</p>

<div class="component-preview">
<label for="document-file">Description du projet</label>
<p id="document-formats">Fichiers PDF uniquement.</p>
<input class="file-upload" type="file" id="document-file"
  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats">
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;label for="document-file"&gt;Project brief&lt;/label&gt;&#10;&lt;p id="document-formats"&gt;PDF files only.&lt;/p&gt;&#10;&lt;input class="file-upload" type="file" id="document-file"&#10;  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats"&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="feedback">

<header class="component-category-header">
<h2 id="feedback">Retours</h2>
<p>Messages et états de chargement.</p>
</header>

<article class="component-entry" aria-labelledby="alerts">

<h3 id="alerts">Alertes</h3>
<p class="component-description">Confirmez un résultat, signalez un problème ou expliquez ce qui nécessite votre attention.</p>

<div class="component-preview">
<section aria-labelledby="alerts">
<div class="alert alert-primary" role="alert">
<strong>Attention.</strong> Ceci est une alerte principale.
</div>

<div class="alert alert-success" role="status">
<strong>Enregistré.</strong> Vos modifications ont été enregistrées.
</div>

<div class="alert alert-warning" role="alert">
<strong>Attention.</strong> Cette action a une incidence sur l'état partagé.
</div>

<div class="alert alert-error" role="alert">
<strong>Erreur.</strong> Impossible d'enregistrer le formulaire.
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="alert alert-primary" role="alert"&gt;&#10;  &lt;strong&gt;Heads up.&lt;/strong&gt; This is a primary alert.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-success" role="status"&gt;&#10;  &lt;strong&gt;Saved.&lt;/strong&gt; Your changes are persisted.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-warning" role="alert"&gt;&#10;  &lt;strong&gt;Careful.&lt;/strong&gt; This action affects shared state.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-error" role="alert"&gt;&#10;  &lt;strong&gt;Error.&lt;/strong&gt; Could not save the form.&#10;&lt;/div&gt;</code></pre>
</details>

<p class="component-note">Utilisez <code>role=status</code> pour les mises à jour courantes. Réservez <code>role=alert</code> aux problèmes nécessitant une attention immédiate.</p>

</article>

<article class="component-entry" aria-labelledby="loaders">

<h3 id="loaders">Indicateurs de chargement</h3>
<p class="component-description">Affichez un indicateur de chargement pendant que l'opération est en cours. Attribuez-lui une étiquette afin que les technologies d'assistance puissent l'identifier.</p>

<div class="component-preview">
<section aria-labelledby="loaders">
<p class="demo-controls-row">
  <span class="loader loader-sm" role="status" aria-label="Chargement, petit"></span>
  <span class="loader" role="status" aria-label="Chargement, par défaut"></span>
  <span class="loader loader-lg" role="status" aria-label="Chargement, grand"></span>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;span class="loader loader-sm" role="status" aria-label="Loading small"&gt;&lt;/span&gt;&#10;&lt;span class="loader" role="status" aria-label="Loading default"&gt;&lt;/span&gt;&#10;&lt;span class="loader loader-lg" role="status" aria-label="Loading large"&gt;&lt;/span&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="progress">

<h3 id="progress">Progression</h3>
<p class="component-description">Indiquez la part du travail déjà effectuée et affichez cette valeur sous forme de texte.</p>

<div class="component-preview">
<label for="import-progress">Importation des contacts : 7 sur 10</label>
<progress class="progress" id="import-progress" value="7" max="10">70 %</progress>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;label for="import-progress"&gt;Importing contacts: 7 of 10&lt;/label&gt;&#10;&lt;progress class="progress" id="import-progress" value="7" max="10"&gt;70%&lt;/progress&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="meter">

<h3 id="meter">Jauge</h3>
<p class="component-description">Indiquez la part utilisée d'une capacité connue.</p>

<div class="component-preview">
<label for="storage-meter">Espace utilisé : 42 sur 100 Go</label>
<meter class="meter" id="storage-meter" min="0" max="100"
  low="70" high="90" optimum="0" value="42">42 Go</meter>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;label for="storage-meter"&gt;Storage used: 42 of 100 GB&lt;/label&gt;&#10;&lt;meter class="meter" id="storage-meter" min="0" max="100"&#10;  low="70" high="90" optimum="0" value="42"&gt;42 GB&lt;/meter&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="skeleton">

<h3 id="skeleton">Squelettes de chargement</h3>
<p class="component-description">Réservez l'espace qu'occupera le résultat afin que la page reste stable pendant son chargement.</p>

<div class="component-preview">
<div role="status">
  <p>Chargement des détails du projet</p>
  <div class="skeleton skeleton-title" aria-hidden="true"></div>
  <div class="skeleton skeleton-text" aria-hidden="true"></div>
</div>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div role="status"&gt;&#10;  &lt;p&gt;Loading project details&lt;/p&gt;&#10;  &lt;div class="skeleton skeleton-title" aria-hidden="true"&gt;&lt;/div&gt;&#10;  &lt;div class="skeleton skeleton-text" aria-hidden="true"&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="empty">

<h3 id="empty">États vides</h3>
<p class="component-description">Expliquez pourquoi il n'y a pas de résultat et indiquez clairement la marche à suivre.</p>

<div class="component-preview">
<div class="empty empty-state">
  <p class="empty-title">Aucun projet enregistré</p>
  <p class="empty-description">Enregistrez un projet pour pouvoir le retrouver ici plus tard.</p>
  <div class="empty-actions"><a class="button secondary" href="/examples/">Parcourir les exemples</a></div>
</div>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="empty empty-state"&gt;&#10;  &lt;p class="empty-title"&gt;No saved projects&lt;/p&gt;&#10;  &lt;p class="empty-description"&gt;Save a project to find it here later.&lt;/p&gt;&#10;  &lt;div class="empty-actions"&gt;&lt;a class="button secondary" href="/examples/"&gt;Browse examples&lt;/a&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="surface">

<header class="component-category-header">
<h2 id="surface">Cartes et tableaux</h2>
<p>Regroupez les contenus et comparez les valeurs.</p>
</header>

<article class="component-entry" aria-labelledby="cards">

<h3 id="cards">Cartes</h3>
<p class="component-description">Utilisez une carte pour regrouper un titre, le texte qui l'accompagne et une action associée.</p>

<div class="component-preview">
<section class="row" aria-labelledby="cards">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Léger</h3>
      <p>Skeletonic Starter pèse moins de 1 ko gzippé.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Accessible</h3>
      <p>Focus visible et prise en charge de la réduction des animations.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Modulaire</h3>
      <p>Organisé en couches de cascade pour des surcharges faciles.</p>
    </div>
  </article>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;section class="row"&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Lightweight&lt;/h3&gt;&#10;      &lt;p&gt;Skeletonic Starter is under 1 kB gzipped.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Accessible&lt;/h3&gt;&#10;      &lt;p&gt;Visible focus and reduced-motion support.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Modular&lt;/h3&gt;&#10;      &lt;p&gt;Cascade-layered for easy overrides.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="tables">

<h3 id="tables">Tableaux</h3>
<p class="component-description">Utilisez des en-têtes de colonnes afin que les lecteurs puissent comparer une même valeur d'une ligne à l'autre.</p>

<div class="component-preview">
<section aria-labelledby="tables">
<table>
  <caption>État d'avancement des projets par responsable</caption>
  <thead><tr><th scope="col">Projet</th><th scope="col">Statut</th><th scope="col">Responsable</th></tr></thead>
  <tbody>
    <tr><th scope="row">Guide pratique</th><td>Prêt</td><td>Marin</td></tr>
    <tr><th scope="row">Notes de mise à jour</th><td>En relecture</td><td>Sam</td></tr>
    <tr><th scope="row">Référence de l'API</th><td>Brouillon</td><td>Ari</td></tr>
  </tbody>
</table>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;table&gt;&#10;  &lt;caption&gt;Project status by owner&lt;/caption&gt;&#10;  &lt;thead&gt;&lt;tr&gt;&lt;th scope="col"&gt;Project&lt;/th&gt;&lt;th scope="col"&gt;Status&lt;/th&gt;&lt;th scope="col"&gt;Owner&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;&#10;  &lt;tbody&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Field guide&lt;/th&gt;&lt;td&gt;Ready&lt;/td&gt;&lt;td&gt;Marin&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Release notes&lt;/th&gt;&lt;td&gt;In review&lt;/td&gt;&lt;td&gt;Sam&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;API reference&lt;/th&gt;&lt;td&gt;Draft&lt;/td&gt;&lt;td&gt;Ari&lt;/td&gt;&lt;/tr&gt;&#10;  &lt;/tbody&gt;&#10;&lt;/table&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="summary-list">

<h3 id="summary-list">Listes récapitulatives</h3>
<p class="component-description">Associez des libellés et des valeurs dans un écran de vérification, un reçu ou un panneau de paramètres.</p>

<div class="component-preview">
<dl class="summary-list">
  <div><dt>Destinataire</dt><dd>Sam Taylor</dd></div>
  <div><dt>Livraison</dt><dd>Jeudi, de 10 h à midi</dd></div>
  <div><dt>Instructions</dt><dd>À déposer à la réception</dd></div>
</dl>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;dl class="summary-list"&gt;&#10;  &lt;div&gt;&lt;dt&gt;Recipient&lt;/dt&gt;&lt;dd&gt;Sam Taylor&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Delivery&lt;/dt&gt;&lt;dd&gt;Thursday, 10 am to noon&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Instructions&lt;/dt&gt;&lt;dd&gt;Leave at reception&lt;/dd&gt;&lt;/div&gt;&#10;&lt;/dl&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatar">

<h3 id="avatar">Avatars</h3>
<p class="component-description">Affichez les initiales lorsqu'un profil n'a pas de photo. Laissez le nom de la personne visible à proximité.</p>

<div class="component-preview">
<div class="flex flex-middle gap-md">
  <span class="avatar rounded" aria-hidden="true"><span class="avatar-fallback">MT</span></span>
  <span><strong>Marin Taylor</strong><br>Responsable design</span>
</div>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="flex flex-middle gap-md"&gt;&#10;  &lt;span class="avatar rounded" aria-hidden="true"&gt;&lt;span class="avatar-fallback"&gt;MT&lt;/span&gt;&lt;/span&gt;&#10;  &lt;span&gt;&lt;strong&gt;Marin Taylor&lt;/strong&gt;&lt;br&gt;Design lead&lt;/span&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="typography">

<header class="component-category-header">
<h2 id="typography">Contenu</h2>
<p>Code, listes, liens et séparateurs.</p>
</header>

<article class="component-entry" aria-labelledby="code-blocks">

<h3 id="code-blocks">Code et raccourcis clavier</h3>
<p class="component-description">Mettez en forme la sortie technique avec code et les raccourcis clavier avec kbd.</p>

<div class="component-preview">
<section aria-labelledby="code-blocks">
<p><code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code></p>
<p><code class="success">Build complete</code></p>
<p><code class="warning">This option will be removed in the next release</code></p>
<p><code class="error">Could not save the changes</code></p>
<p><code class="info">use --gr-h1 to override the heading scale</code></p>
</section>
<section>
<p>Appuyez sur <kbd>Ctrl</kbd>+<kbd>K</kbd> pour accéder à la recherche.</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;code class="primary"&gt;npm install @sebastienrousseau/skeletonic-stylus&lt;/code&gt;&#10;&lt;code class="success"&gt;Build complete&lt;/code&gt;&#10;&lt;code class="warning"&gt;This option will be removed in the next release&lt;/code&gt;&#10;&lt;code class="error"&gt;Could not save the changes&lt;/code&gt;&#10;&lt;code class="info"&gt;use `--gr-h1` to override the heading scale&lt;/code&gt;&#10;&#10;Press &lt;kbd&gt;Ctrl&lt;/kbd&gt;+&lt;kbd&gt;K&lt;/kbd&gt; to focus the search.</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="lists">

<h3 id="lists">Listes</h3>
<p class="component-description">Choisissez une puce pour les éléments apparentés. Utilisez des listes numérotées lorsque l'ordre a son importance.</p>

<div class="component-preview">
<section aria-labelledby="lists">
<ul class="square">
  <li>Puces carrées</li>
  <li>Puces carrées</li>
</ul>

<ul class="circle">
  <li>Puces circulaires</li>
  <li>Puces circulaires</li>
</ul>

<ul class="disc">
  <li>Puces en forme de disque</li>
  <li>Puces en forme de disque</li>
</ul>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;ul class="square"&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="circle"&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="disc"&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;&lt;/ul&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dividers">

<h3 id="dividers">Séparateurs</h3>
<p class="component-description">Marquez un changement de sujet ou séparez des éléments apparentés. Choisissez un filet adapté à la séparation.</p>

<div class="component-preview">
<section aria-labelledby="dividers">
<div class="divider-gallery">
  <figure><figcaption><strong>Plein</strong><span>Marque un changement de sujet.</span></figcaption>
    <hr class="hr-solid"></figure>
  <figure><figcaption><strong>Tirets</strong><span>Sépare des groupes apparentés.</span></figcaption>
    <hr class="hr-dashed"></figure>
  <figure><figcaption><strong>Pointillé</strong><span>Ajoute une séparation légère dans une liste dense.</span></figcaption>
    <hr class="hr-dotted"></figure>
  <figure><figcaption><strong>Double</strong><span>Marque une séparation plus forte.</span></figcaption>
    <hr class="hr-doubled"></figure>
  <figure><figcaption><strong>Arrondi</strong><span>Un filet plus épais aux extrémités arrondies.</span></figcaption>
    <hr class="hr-rounded"></figure>
  <figure><figcaption><strong>Fondu</strong><span>Sépare les contenus peu prioritaires.</span></figcaption>
    <hr class="hr-blurred"></figure>
  <figure><figcaption><strong>Court</strong><span>Une courte séparation entre des blocs centrés.</span></figcaption>
    <hr class="hr-small"></figure>
  <figure><figcaption><strong>Cercle centré</strong><span>Un cercle décoratif sur le filet.</span></figcaption>
    <hr class="hr-icon"></figure>
  <figure><figcaption><strong>Étiqueté</strong><span>Nomme la section suivante.</span></figcaption>
    <hr class="hr-text" aria-label="Détails" data-content="Détails"></figure>
  <figure><figcaption><strong>Vertical</strong><span>Sépare les éléments d'une même ligne.</span></figcaption>
    <div class="divider-inline"><span>Étiquette</span><hr class="hr-vertical" aria-orientation="vertical"><span>Valeur</span></div></figure>
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;hr class="hr-dashed"&gt;&#10;&lt;hr class="hr-text" aria-label="Details" data-content="Details"&gt;&#10;&lt;hr class="hr-vertical" aria-orientation="vertical"&gt;</code></pre>
</details>

<p class="component-note">Utilisez un titre lorsque les lecteurs ont besoin d'accéder à une section. Un filet étiqueté ajoute une courte légende.</p>

</article>

<article class="component-entry" aria-labelledby="link-effects">

<h3 id="link-effects">Effets de lien</h3>
<p class="component-description">Choisissez un style de soulignement ou de mise entre crochets qui permette de repérer facilement le lien.</p>

<div class="component-preview">
<section aria-labelledby="link-effects">
<p class="demo-tags">
  <a href="#link-effects" class="link-1">lien-1</a> ·
  <a href="#link-effects" class="link-2">lien-2</a> ·
  <a href="#link-effects" class="link-3">lien-3</a> ·
  <a href="#link-effects" class="link-4">lien-4</a> ·
  <a href="#link-effects" class="link-5">lien-5</a> ·
  <a href="#link-effects" class="link-6">lien-6</a> ·
  <a href="#link-effects" class="link-7">lien-7</a> ·
  <a href="#link-effects" class="link-8">lien-8</a> ·
  <a href="#link-effects" class="link-9">lien-9</a> ·
  <a href="#link-effects" class="link-10">lien-10</a> ·
  <a href="#link-effects" class="link-11">lien-11</a> ·
  <a href="#link-effects" class="link-12">lien-12</a>
</p>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;a href="#" class="link-1"&gt;Underline left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-2"&gt;Underline right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-3"&gt;Underline grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-4"&gt;Underline shrink to centre&lt;/a&gt;&#10;&lt;a href="#" class="link-5"&gt;Top + bottom, left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-6"&gt;Top + bottom, right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-7"&gt;Top + bottom, grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-8"&gt;Top + bottom, opposite start&lt;/a&gt;&#10;&lt;a href="#" class="link-9"&gt;Underline going up&lt;/a&gt;&#10;&lt;a href="#" class="link-10"&gt;Underline going down&lt;/a&gt;&#10;&lt;a href="#" class="link-11"&gt;Expanding brackets&lt;/a&gt;&#10;&lt;a href="#" class="link-12"&gt;Shrinking brackets&lt;/a&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="layout">

<header class="component-category-header">
<h2 id="layout">Mise en page et médias</h2>
<p>Grilles, navigation et images adaptatives.</p>
</header>

<article class="component-entry" aria-labelledby="grid">

<h3 id="grid">Grille</h3>
<p class="component-description">Disposez les éléments associés en colonnes et laissez-les s'adapter automatiquement sur les écrans plus étroits.</p>

<div class="component-preview">
<section aria-labelledby="grid">
<div class="grid grid-cols-2 demo-grid">
  <div class="demo-cell">Moitié</div>
  <div class="demo-cell demo-cell-alt">Moitié</div>
</div>

<div class="grid grid-cols-3 demo-grid">
  <div class="demo-cell">Tiers</div>
  <div class="demo-cell demo-cell-alt">Tiers</div>
  <div class="demo-cell">Tiers</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2 demo-cell">
  Deux tiers (col-span-2)
  </div>
  <div class="demo-cell demo-cell-alt">Tiers</div>
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="grid grid-cols-2"&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div class="col-span-2"&gt;Two thirds&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="header">

<h3 id="header">En-tête adaptatif</h3>
<p class="component-description">Regroupez les liens principaux et donnez au menu une mise en page compacte sur un petit écran.</p>

<div class="component-preview">
<section aria-labelledby="header">
<header class="sk-header">
  <a class="sk-brand" href="#">Marque</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Afficher ou masquer la navigation">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">Accueil</a></li>
    <li><a href="#">Documentation</a></li>
    <li><a href="#">Composants</a></li>
    <li><a href="#">À propos</a></li>
  </ul>
</header>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&amp;lt;style&amp;gt;&#10;  /* Demo uses light-dark() so it adapts to colour-scheme. */&#10;  .sk-header{position:relative;display:flex;align-items:center;gap:1rem;padding:.75rem 1rem;border:1px solid var(--c-border);border-radius:.5rem;background:light-dark(#fff,#1a1a1a);color:light-dark(#1a1a1a,#f5f5f5);}&#10;  .sk-header .sk-brand{font-weight:600;color:light-dark(#0a0a0a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-toggle{position:absolute;left:-9999px;}&#10;  .sk-header .sk-burger{display:none;margin-left:auto;cursor:pointer;padding:.625rem .75rem;border:1px solid var(--c-border);border-radius:.375rem;font-size:1.125rem;line-height:1;min-width:2.75rem;min-height:2.75rem;color:inherit;background:transparent;}&#10;  .sk-header .sk-burger:focus-within,.sk-header .sk-toggle:focus-visible+.sk-burger{outline:2px solid hsl(210,100%,42%);outline-offset:2px;}&#10;  .sk-header .sk-menu{list-style:none;display:flex;gap:.25rem;margin:0 0 0 auto;padding:0;}&#10;  .sk-header .sk-menu a{display:inline-flex;align-items:center;min-height:2.75rem;padding:.5rem .875rem;border-radius:.375rem;color:light-dark(#1a1a1a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-menu a:hover{background:light-dark(#f4f4f5,#262629);}&#10;  @media (max-width:640px){&#10;    .sk-header .sk-burger{display:inline-flex;align-items:center;justify-content:center;}&#10;    .sk-header .sk-menu{display:none;flex-direction:column;gap:0;position:absolute;top:calc(100% + .25rem);left:0;right:0;background:light-dark(#fff,#1a1a1a);border:1px solid var(--c-border);border-radius:.5rem;padding:.375rem;box-shadow:0 4px 24px rgba(0,0,0,.18);z-index:10;}&#10;    .sk-header .sk-menu a{padding:.75rem 1rem;border-bottom:1px solid var(--c-border);}&#10;    .sk-header .sk-menu li:last-child a{border-bottom:0;}&#10;    .sk-header .sk-toggle:checked ~ .sk-menu{display:flex;}&#10;  }&#10;&amp;lt;/style&amp;gt;&#10;&lt;header class="sk-header"&gt;&#10;  &lt;a class="sk-brand" href="#"&gt;Brand&lt;/a&gt;&#10;  &lt;input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation"&gt;&#10;  &lt;label class="sk-burger" for="sk-nav-toggle" aria-hidden="true"&gt;☰&lt;/label&gt;&#10;  &lt;ul class="sk-menu"&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Docs&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Components&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;About&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/header&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatars">

<h3 id="avatars">Cadres multimédias</h3>
<p class="component-description">Réservez de l'espace avant le chargement d'une image. Le cadre au rapport d'or conserve les proportions de l'image et la centre entièrement.</p>

<div class="component-preview">
<section aria-labelledby="avatars">
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain logo-frame">
  <img src="/images/logo.svg" alt="Logo Skeletonic" width="642" height="565" loading="lazy">
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain"&gt;&#10;  &lt;img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy"&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="navigation">

<header class="component-category-header">
<h2 id="navigation">Navigation</h2>
<p>Aidez les visiteurs à se repérer et à voir la suite.</p>
</header>

<article class="component-entry" aria-labelledby="breadcrumb">

<h3 id="breadcrumb">Fil d'Ariane</h3>
<p class="component-description">Affichez le chemin vers la page parente et indiquez la page actuelle.</p>

<div class="component-preview">
<nav class="breadcrumb" aria-label="Exemple de fil d'Ariane">
  <ol class="breadcrumb-list">
    <li class="breadcrumb-item"><a class="breadcrumb-link" href="/">Accueil</a></li>
    <li class="breadcrumb-separator" aria-hidden="true"></li>
    <li class="breadcrumb-item"><span class="breadcrumb-page" aria-current="page">Composants</span></li>
  </ol>
</nav>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;nav class="breadcrumb" aria-label="Sample breadcrumb"&gt;&#10;  &lt;ol class="breadcrumb-list"&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;a class="breadcrumb-link" href="/"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-separator" aria-hidden="true"&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;span class="breadcrumb-page" aria-current="page"&gt;Components&lt;/span&gt;&lt;/li&gt;&#10;  &lt;/ol&gt;&#10;&lt;/nav&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="steps">

<h3 id="steps">Étapes</h3>
<p class="component-description">Indiquez l'étape en cours d'un processus qui s'étend sur plusieurs écrans.</p>

<div class="component-preview">
<ol class="steps" role="list" aria-label="Étapes de publication">
  <li>Brouillon</li>
  <li aria-current="step">Relecture</li>
  <li>Publication</li>
</ol>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;ol class="steps" role="list" aria-label="Publishing steps"&gt;&#10;  &lt;li&gt;Draft&lt;/li&gt;&#10;  &lt;li aria-current="step"&gt;Review&lt;/li&gt;&#10;  &lt;li&gt;Publish&lt;/li&gt;&#10;&lt;/ol&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="overlays">

<header class="component-category-header">
<h2 id="overlays">Superpositions et contenus repliables</h2>
<p>Révélez des détails ou gardez-les près d'un contrôle.</p>
</header>

<article class="component-entry" aria-labelledby="accordions">

<h3 id="accordions">Accordéons</h3>
<p class="component-description">Permettez aux lecteurs d'ouvrir une section pour obtenir plus de détails sans quitter la page.</p>

<div class="component-preview">
<details class="accordion-disclosure">
  <summary>Que comprend le Core ?</summary>
  <div class="content"><p>Le Core fournit la typographie, les utilitaires de mise en page et les tokens de thème.</p></div>
</details>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;details class="accordion-disclosure"&gt;&#10;  &lt;summary&gt;What does the core include?&lt;/summary&gt;&#10;  &lt;div class="content"&gt;&lt;p&gt;The core provides type, layout utilities and theme tokens.&lt;/p&gt;&lt;/div&gt;&#10;&lt;/details&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dropdowns">

<h3 id="dropdowns">Menus déroulants</h3>
<p class="component-description">Proposez des destinations associées à partir d'un seul bouton. Appuyez sur la touche Échap pour fermer le menu.</p>

<div class="component-preview">
<section aria-labelledby="dropdowns">
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  Parcourir la documentation
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/fr/premiers-pas/" class="dropdown-item">Premiers pas</a></li>
    <li><a href="/examples/" class="dropdown-item">Exemples</a></li>
    <li><a href="/fr/tokens/" class="dropdown-item">Tokens de thème</a></li>
  </ul>
</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger"&gt;&#10;  Browse documentation&#10;&lt;/button&gt;&#10;&lt;div id="demoDropdown" popover class="dropdown"&gt;&#10;  &lt;ul&gt;&#10;    &lt;li&gt;&lt;a href="/getting-started/" class="dropdown-item"&gt;Get started&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/examples/" class="dropdown-item"&gt;Examples&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/tokens/" class="dropdown-item"&gt;Theme tokens&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="modals">

<h3 id="modals">Boîtes de dialogue</h3>
<p class="component-description">Demandez au lecteur de prendre une décision avant de poursuivre. Le navigateur maintient le focus à l'intérieur de la fenêtre modale.</p>

<div class="component-preview">
<section aria-labelledby="modals">
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">Boîte de dialogue d'aperçu</h3>
  </div>
  <p>Sélectionnez « Confirmer » ou « Annuler » pour fermer cet exemple.</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">Annuler</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">Confirmer</button>
  </div>
</dialog>
<button type="button" class="button primary" commandfor="demoModal" command="show-modal">Ouvrir la boîte de dialogue</button>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle"&gt;&#10;  &lt;div class="modal-header"&gt;&#10;    &lt;h3 id="demoModalTitle"&gt;Preview dialog&lt;/h3&gt;&#10;  &lt;/div&gt;&#10;  &lt;p&gt;Choose Confirm or Cancel to close this example.&lt;/p&gt;&#10;  &lt;div class="modal-footer"&gt;&#10;    &lt;button type="button" class="button secondary" commandfor="demoModal" command="close"&gt;Cancel&lt;/button&gt;&#10;    &lt;button type="button" class="button primary" commandfor="demoModal" command="close"&gt;Confirm&lt;/button&gt;&#10;  &lt;/div&gt;&#10;&lt;/dialog&gt;&#10;&#10;&lt;button type="button" class="button primary" commandfor="demoModal" command="show-modal"&gt;Open Dialog&lt;/button&gt;</code></pre>
</details>

<p class="component-note">La boîte de dialogue native se ferme à l'aide de la touche Échap et redonne le focus à l'élément qui l'a déclenchée.</p>

</article>

<article class="component-entry" aria-labelledby="tooltips">

<h3 id="tooltips">Infobulles</h3>
<p class="component-description">Affichez une brève indication à côté d'un élément de contrôle. Dans cet exemple, l'infobulle s'affiche lorsque l'on appuie dessus ou à l'aide du clavier.</p>

<div class="component-preview">
<section aria-labelledby="tooltips">
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  Afficher l'astuce clavier
</button>
<div id="demoTooltip" popover class="tooltip">Appuyez sur Échap pour fermer.</div>
</section>
</div>

<details class="component-code">
<summary>Afficher le code HTML</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>Copier le code HTML</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Exemple HTML"><code>&lt;button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger"&gt;&#10;  Show keyboard hint&#10;&lt;/button&gt;&#10;&lt;div id="demoTooltip" popover class="tooltip"&gt;Press Escape to dismiss.&lt;/div&gt;</code></pre>
</details>

</article>

</section>

</div>

</div>

<script src="/js/component-guide.js" defer></script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "Composants Skeletonic CSS",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Boutons",
      "url": "https://skeletonic.com/fr/composants/#buttons"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Formes des boutons",
      "url": "https://skeletonic.com/fr/composants/#button-shapes"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Groupes de boutons",
      "url": "https://skeletonic.com/fr/composants/#button-groups"
    },
    {
      "@type": "ListItem",
      "position": 4,
      "name": "Badges",
      "url": "https://skeletonic.com/fr/composants/#badges"
    },
    {
      "@type": "ListItem",
      "position": 5,
      "name": "Champs de formulaire",
      "url": "https://skeletonic.com/fr/composants/#form-fields"
    },
    {
      "@type": "ListItem",
      "position": 6,
      "name": "États de validation",
      "url": "https://skeletonic.com/fr/composants/#status-inputs"
    },
    {
      "@type": "ListItem",
      "position": 7,
      "name": "Ensembles de champs",
      "url": "https://skeletonic.com/fr/composants/#fieldsets"
    },
    {
      "@type": "ListItem",
      "position": 8,
      "name": "Interrupteurs",
      "url": "https://skeletonic.com/fr/composants/#toggles"
    },
    {
      "@type": "ListItem",
      "position": 9,
      "name": "Cases à cocher",
      "url": "https://skeletonic.com/fr/composants/#checkboxes"
    },
    {
      "@type": "ListItem",
      "position": 10,
      "name": "Boutons radio",
      "url": "https://skeletonic.com/fr/composants/#radios"
    },
    {
      "@type": "ListItem",
      "position": 11,
      "name": "Curseur de plage",
      "url": "https://skeletonic.com/fr/composants/#range"
    },
    {
      "@type": "ListItem",
      "position": 12,
      "name": "Sélection de fichier",
      "url": "https://skeletonic.com/fr/composants/#file-upload"
    },
    {
      "@type": "ListItem",
      "position": 13,
      "name": "Alertes",
      "url": "https://skeletonic.com/fr/composants/#alerts"
    },
    {
      "@type": "ListItem",
      "position": 14,
      "name": "Indicateurs de chargement",
      "url": "https://skeletonic.com/fr/composants/#loaders"
    },
    {
      "@type": "ListItem",
      "position": 15,
      "name": "Progression",
      "url": "https://skeletonic.com/fr/composants/#progress"
    },
    {
      "@type": "ListItem",
      "position": 16,
      "name": "Jauge",
      "url": "https://skeletonic.com/fr/composants/#meter"
    },
    {
      "@type": "ListItem",
      "position": 17,
      "name": "Squelettes de chargement",
      "url": "https://skeletonic.com/fr/composants/#skeleton"
    },
    {
      "@type": "ListItem",
      "position": 18,
      "name": "États vides",
      "url": "https://skeletonic.com/fr/composants/#empty"
    },
    {
      "@type": "ListItem",
      "position": 19,
      "name": "Cartes",
      "url": "https://skeletonic.com/fr/composants/#cards"
    },
    {
      "@type": "ListItem",
      "position": 20,
      "name": "Tableaux",
      "url": "https://skeletonic.com/fr/composants/#tables"
    },
    {
      "@type": "ListItem",
      "position": 21,
      "name": "Listes récapitulatives",
      "url": "https://skeletonic.com/fr/composants/#summary-list"
    },
    {
      "@type": "ListItem",
      "position": 22,
      "name": "Avatars",
      "url": "https://skeletonic.com/fr/composants/#avatar"
    },
    {
      "@type": "ListItem",
      "position": 23,
      "name": "Code et raccourcis clavier",
      "url": "https://skeletonic.com/fr/composants/#code-blocks"
    },
    {
      "@type": "ListItem",
      "position": 24,
      "name": "Listes",
      "url": "https://skeletonic.com/fr/composants/#lists"
    },
    {
      "@type": "ListItem",
      "position": 25,
      "name": "Séparateurs",
      "url": "https://skeletonic.com/fr/composants/#dividers"
    },
    {
      "@type": "ListItem",
      "position": 26,
      "name": "Effets de lien",
      "url": "https://skeletonic.com/fr/composants/#link-effects"
    },
    {
      "@type": "ListItem",
      "position": 27,
      "name": "Grille",
      "url": "https://skeletonic.com/fr/composants/#grid"
    },
    {
      "@type": "ListItem",
      "position": 28,
      "name": "En-tête adaptatif",
      "url": "https://skeletonic.com/fr/composants/#header"
    },
    {
      "@type": "ListItem",
      "position": 29,
      "name": "Cadres multimédias",
      "url": "https://skeletonic.com/fr/composants/#avatars"
    },
    {
      "@type": "ListItem",
      "position": 30,
      "name": "Fil d'Ariane",
      "url": "https://skeletonic.com/fr/composants/#breadcrumb"
    },
    {
      "@type": "ListItem",
      "position": 31,
      "name": "Étapes",
      "url": "https://skeletonic.com/fr/composants/#steps"
    },
    {
      "@type": "ListItem",
      "position": 32,
      "name": "Accordéons",
      "url": "https://skeletonic.com/fr/composants/#accordions"
    },
    {
      "@type": "ListItem",
      "position": 33,
      "name": "Menus déroulants",
      "url": "https://skeletonic.com/fr/composants/#dropdowns"
    },
    {
      "@type": "ListItem",
      "position": 34,
      "name": "Boîtes de dialogue",
      "url": "https://skeletonic.com/fr/composants/#modals"
    },
    {
      "@type": "ListItem",
      "position": 35,
      "name": "Infobulles",
      "url": "https://skeletonic.com/fr/composants/#tooltips"
    }
  ]
}
</script>
