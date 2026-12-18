---
title: "CSS-Komponenten mit Live-HTML-Beispielen | Skeletonic"
description: "Testen Sie Buttons, Formulare, Karten, Hinweise, Dialoge und Grids von Skeletonic CSS, mit Live-Vorschau und HTML zum Kopieren für das optionale UI-Bundle."
layout: page
permalink: https://skeletonic.com/de/komponenten/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic Komponenten, Buttons, Karten, Formulare, Hinweise, Badges, Header, Navigationsleiste, Hamburger-Menü nur mit CSS"
language: de
translation_key: "/components/"
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "Ein Open-Source-CSS-Framework, das gzippt unter 1 kB beginnt, mit responsiven Layouts, fließender Typografie und optionalen UI-Komponenten."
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
nav_1_label: "Erste Schritte"
nav_1_url: "/de/erste-schritte/"
nav_2_label: "Komponenten"
nav_2_url: "/de/komponenten/"
nav_3_label: "Beispiele"
nav_3_url: "/examples/"
nav_4_label: "Vorlagen"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Über uns"
foot_a_1_label: "Über uns"
foot_a_1_url: "/de/ueber-uns/"
foot_a_2_label: "Erstellt mit SSG"
foot_a_2_url: "/made-with-ssg/index.html"
foot_b_title: "Rechtliches"
foot_b_1_label: "Barrierefreiheit"
foot_b_1_url: "/de/barrierefreiheit/"
foot_b_2_label: "Nutzungsbedingungen"
foot_b_2_url: "/de/nutzungsbedingungen/"
foot_b_3_label: "Datenschutzerklärung"
foot_b_3_url: "/de/datenschutz/"
foot_c_title: "Support"
foot_c_1_label: "Kontakt"
foot_c_1_url: "/de/kontakt/"
foot_d_title: "Folgen Sie uns"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "CSS-Komponenten"
lead: "Testen Sie jede Komponente und kopieren Sie dann ihr HTML."
---

<div class="component-guide">

<div class="component-rail"><nav aria-label="Komponentenbeispiele">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Buttons und Badges</a>
<ul>
<li><a href="#buttons">Buttons</a></li>
<li><a href="#button-shapes">Button-Formen</a></li>
<li><a href="#button-groups">Button-Gruppen</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formulare</a>
<ul>
<li><a href="#form-fields">Formularfelder</a></li>
<li><a href="#status-inputs">Validierungszustände</a></li>
<li><a href="#fieldsets">Fieldsets</a></li>
<li><a href="#toggles">Schalter</a></li>
<li><a href="#checkboxes">Checkboxen</a></li>
<li><a href="#radios">Radiobuttons</a></li>
<li><a href="#range">Schieberegler</a></li>
<li><a href="#file-upload">Dateiauswahl</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Rückmeldung</a>
<ul>
<li><a href="#alerts">Hinweise</a></li>
<li><a href="#loaders">Ladeanzeigen</a></li>
<li><a href="#progress">Fortschritt</a></li>
<li><a href="#meter">Messanzeige</a></li>
<li><a href="#skeleton">Lade-Platzhalter</a></li>
<li><a href="#empty">Leere Zustände</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Karten und Tabellen</a>
<ul>
<li><a href="#cards">Karten</a></li>
<li><a href="#tables">Tabellen</a></li>
<li><a href="#summary-list">Zusammenfassungslisten</a></li>
<li><a href="#avatar">Avatare</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Inhalt</a>
<ul>
<li><a href="#code-blocks">Code und Tastenkürzel</a></li>
<li><a href="#lists">Listen</a></li>
<li><a href="#dividers">Trennlinien</a></li>
<li><a href="#link-effects">Link-Effekte</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Layout und Medien</a>
<ul>
<li><a href="#grid">Grid</a></li>
<li><a href="#header">Responsiver Header</a></li>
<li><a href="#avatars">Medienrahmen</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navigation</a>
<ul>
<li><a href="#breadcrumb">Breadcrumbs</a></li>
<li><a href="#steps">Schritte</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Overlays und Aufklappbares</a>
<ul>
<li><a href="#accordions">Akkordeons</a></li>
<li><a href="#dropdowns">Dropdowns</a></li>
<li><a href="#modals">Dialoge</a></li>
<li><a href="#tooltips">Tooltips</a></li>
</ul>
</div>
</nav></div>

<div class="component-toolbar">
<details class="component-index">
<summary>Komponenten ansehen</summary>
<nav aria-label="Komponentenbeispiele">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">Buttons und Badges</a>
<ul>
<li><a href="#buttons">Buttons</a></li>
<li><a href="#button-shapes">Button-Formen</a></li>
<li><a href="#button-groups">Button-Gruppen</a></li>
<li><a href="#badges">Badges</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">Formulare</a>
<ul>
<li><a href="#form-fields">Formularfelder</a></li>
<li><a href="#status-inputs">Validierungszustände</a></li>
<li><a href="#fieldsets">Fieldsets</a></li>
<li><a href="#toggles">Schalter</a></li>
<li><a href="#checkboxes">Checkboxen</a></li>
<li><a href="#radios">Radiobuttons</a></li>
<li><a href="#range">Schieberegler</a></li>
<li><a href="#file-upload">Dateiauswahl</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">Rückmeldung</a>
<ul>
<li><a href="#alerts">Hinweise</a></li>
<li><a href="#loaders">Ladeanzeigen</a></li>
<li><a href="#progress">Fortschritt</a></li>
<li><a href="#meter">Messanzeige</a></li>
<li><a href="#skeleton">Lade-Platzhalter</a></li>
<li><a href="#empty">Leere Zustände</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">Karten und Tabellen</a>
<ul>
<li><a href="#cards">Karten</a></li>
<li><a href="#tables">Tabellen</a></li>
<li><a href="#summary-list">Zusammenfassungslisten</a></li>
<li><a href="#avatar">Avatare</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">Inhalt</a>
<ul>
<li><a href="#code-blocks">Code und Tastenkürzel</a></li>
<li><a href="#lists">Listen</a></li>
<li><a href="#dividers">Trennlinien</a></li>
<li><a href="#link-effects">Link-Effekte</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">Layout und Medien</a>
<ul>
<li><a href="#grid">Grid</a></li>
<li><a href="#header">Responsiver Header</a></li>
<li><a href="#avatars">Medienrahmen</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">Navigation</a>
<ul>
<li><a href="#breadcrumb">Breadcrumbs</a></li>
<li><a href="#steps">Schritte</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">Overlays und Aufklappbares</a>
<ul>
<li><a href="#accordions">Akkordeons</a></li>
<li><a href="#dropdowns">Dropdowns</a></li>
<li><a href="#modals">Dialoge</a></li>
<li><a href="#tooltips">Tooltips</a></li>
</ul>
</div>
</nav>
</details>
<a href="https://docs.skeletonic.com/components/">Vollständige Referenz</a>
</div>

<div class="component-content">

<section class="component-category" aria-labelledby="inputs">

<header class="component-category-header">
<h2 id="inputs">Buttons und Badges</h2>
<p>Aktionen und Statuslabels.</p>
</header>

<article class="component-entry" aria-labelledby="buttons">

<h3 id="buttons">Buttons</h3>
<p class="component-description">Geben Sie der Hauptaktion einen gefüllten Button. Nutzen Sie einen Outline-Button für eine zurückhaltendere Aktion.</p>

<div class="component-preview">
<section aria-labelledby="buttons">
<p>
  <button type="button" class="button primary">Primär</button>
  <button type="button" class="button secondary">Sekundär</button>
  <button type="button" class="button tertiary">Tertiär</button>
</p>
</section>
<p class="button-variants">
  <button type="button" class="button primary-outline">Primär, Outline</button>
  <button type="button" class="button secondary-outline">Sekundär, Outline</button>
</p>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;button type="button" class="button primary"&gt;Primary&lt;/button&gt;&#10;&lt;button type="button" class="button secondary"&gt;Secondary&lt;/button&gt;&#10;&lt;button type="button" class="button tertiary"&gt;Tertiary&lt;/button&gt;&#10;&#10;&lt;button type="button" class="button primary-outline"&gt;Primary outline&lt;/button&gt;&#10;&lt;button type="button" class="button secondary-outline"&gt;Secondary outline&lt;/button&gt;</code></pre>
</details>

<p class="component-note">Nutzen Sie <code>&lt;button&gt;</code> für Aktionen und <code>&lt;a href&gt;</code> für Ziele.</p>

</article>

<article class="component-entry" aria-labelledby="button-shapes">

<h3 id="button-shapes">Button-Formen</h3>
<p class="component-description">Wählen Sie eine Form, die zum Label oder Icon passt. Geben Sie Buttons, die nur ein Icon zeigen, einen zugänglichen Namen.</p>

<div class="component-preview">
<section aria-labelledby="button-shapes">
<p>
  <button type="button" class="btn">Eckig</button>
  <button type="button" class="btn btn-round" aria-label="Runde Schaltfläche">●</button>
  <button type="button" class="btn btn-oval">Oval</button>
  <button type="button" class="btn btn-outline">Outline</button>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;button type="button" class="btn"&gt;Square&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-round" aria-label="Round button"&gt;●&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-oval"&gt;Oval&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-outline"&gt;Outline&lt;/button&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="button-groups">

<h3 id="button-groups">Button-Gruppen</h3>
<p class="component-description">Halten Sie zusammengehörige Aktionen beisammen. Fügen Sie die Klasse block hinzu, wenn eine Aktion ihre ganze Zeile füllen soll.</p>

<div class="component-preview">
<section aria-labelledby="button-groups">
<div class="button-group">
  <a href="#button-groups" class="button primary">Speichern</a>
  <a href="#button-groups" class="button secondary">Als Entwurf speichern</a>
  <a href="#button-groups" class="button warning">Verwerfen</a>
</div>
<p class="demo-spaced">
  <a href="#button-groups" class="button primary block">Call to Action in voller Breite</a>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="button-group"&gt;&#10;  &lt;a href="#button-groups" class="button primary"&gt;Save&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button secondary"&gt;Save as draft&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button warning"&gt;Discard&lt;/a&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;a href="#button-groups" class="button primary block"&gt;Full-width call to action&lt;/a&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="badges">

<h3 id="badges">Badges</h3>
<p class="component-description">Benennen Sie einen Status oder eine Kategorie mit einem kurzen Label.</p>

<div class="component-preview">
<section aria-labelledby="badges">
<p>
  <span class="badge">Standard</span>
  <span class="badge primary">Primär</span>
  <span class="badge success">Erfolg</span>
  <span class="badge warning">Warnung</span>
  <span class="badge danger">Gefahr</span>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;span class="badge"&gt;Default&lt;/span&gt;&#10;&lt;span class="badge primary"&gt;Primary&lt;/span&gt;&#10;&lt;span class="badge success"&gt;Success&lt;/span&gt;&#10;&lt;span class="badge warning"&gt;Warning&lt;/span&gt;&#10;&lt;span class="badge danger"&gt;Danger&lt;/span&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="forms">

<header class="component-category-header">
<h2 id="forms">Formulare</h2>
<p>Felder, Labels und Eingabezustände.</p>
</header>

<article class="component-entry" aria-labelledby="form-fields">

<h3 id="form-fields">Formularfelder</h3>
<p class="component-description">Setzen Sie ein sichtbares Label über jedes Feld. Richten Sie die Bedienelemente an derselben Kante aus.</p>

<div class="component-preview">
<div class="form-preview">
  <div class="form-preview-fields">
    <div>
      <label for="demo-name">Name</label>
      <input id="demo-name" type="text" placeholder="Alex Morgan" autocomplete="name">
    </div>
    <div>
      <label for="demo-email">E-Mail</label>
      <input id="demo-email" type="email" placeholder="alex@example.com" autocomplete="email">
    </div>
    <div>
      <label for="demo-msg">Nachricht</label>
      <textarea id="demo-msg" rows="3" placeholder="Wie können wir helfen?"></textarea>
    </div>
    <button type="button" class="form-preview-send" popovertarget="form-preview-note">Vorschau senden</button>
  </div>
  <div id="form-preview-note" class="form-preview-note" popover>
    <p>Dies ist eine Demo. Ihre Nachricht wurde nicht gesendet.</p>
    <button type="button" popovertarget="form-preview-note" popovertargetaction="hide">Schließen</button>
  </div>
</div>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;form&gt;&#10;  &lt;p&gt;* Required&lt;/p&gt;&#10;  &lt;label&gt;Name *&#10;    &lt;input name="name"&#10;      required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Email *&#10;    &lt;input type="email"&#10;      name="email" required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Message&#10;    &lt;textarea name="message"&#10;      rows="3"&gt;&lt;/textarea&gt;&#10;  &lt;/label&gt;&#10;  &lt;button&gt;Send&lt;/button&gt;&#10;&lt;/form&gt;</code></pre>
</details>

<p class="component-note">Erklären Sie jede Markierung für Pflichtfelder und beschreiben Sie Validierungsfehler mit Text.</p>

</article>

<article class="component-entry" aria-labelledby="status-inputs">

<h3 id="status-inputs">Validierungszustände</h3>
<p class="component-description">Kombinieren Sie die Farbe eines Feldes mit einer Meldung, die seinen Zustand erklärt.</p>

<div class="component-preview">
<section aria-labelledby="status-inputs">
<div class="status-examples" role="group" aria-label="Demo der Statusfelder">
  <div><label for="status-primary">Primär</label><input id="status-primary" type="text" class="input-primary" placeholder="Bestellnummer"></div>
  <div><label for="status-success">Gespeichert</label><input id="status-success" type="text" class="input-success" value="Alex Morgan"></div>
  <div><label for="status-warning">Bitte prüfen</label><input id="status-warning" type="text" class="input-warning" placeholder="Postleitzahl"></div>
  <div><label for="status-error">Ungültige E-Mail</label><input id="status-error" type="email" class="input-error" aria-invalid="true" value="not-an-email"></div>
  <div><label for="status-info">Optional</label><input id="status-info" type="text" class="input-info" placeholder="Firmenname"></div>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;input type="text"  class="input-primary"   placeholder="Primary"&gt;&#10;&lt;input type="text"  class="input-success"   placeholder="Saved"&gt;&#10;&lt;input type="text"  class="input-warning"   placeholder="Check this"&gt;&#10;&lt;input type="email" class="input-error"     value="not-an-email"&gt;&#10;&lt;input type="text"  class="input-info"      placeholder="FYI"&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="fieldsets">

<h3 id="fieldsets">Fieldsets</h3>
<p class="component-description">Fassen Sie zusammengehörige Bedienelemente in einem Fieldset zusammen und geben Sie der Gruppe eine Legende.</p>

<div class="component-preview">
<section aria-labelledby="fieldsets">
<fieldset>
  <legend>Benachrichtigungseinstellungen</legend>
  <p>
    <input id="demo-email-pref" type="checkbox" checked>
    <label for="demo-email-pref">E-Mail-Zusammenfassung</label>
  </p>
  <p>
    <input id="demo-sms-pref" type="checkbox">
    <label for="demo-sms-pref">SMS-Hinweise</label>
  </p>
</fieldset>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Notification preferences&lt;/legend&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="email-pref" type="checkbox" checked&gt;&#10;    &lt;label for="email-pref"&gt;Email digest&lt;/label&gt;&#10;  &lt;/p&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="sms-pref" type="checkbox"&gt;&#10;    &lt;label for="sms-pref"&gt;SMS alerts&lt;/label&gt;&#10;  &lt;/p&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="toggles">

<h3 id="toggles">Schalter</h3>
<p class="component-description">Nutzen Sie einen Schalter, wenn eine Einstellung an oder aus sein kann.</p>

<div class="component-preview">
<section aria-labelledby="toggles">
<p>
  <label class="demo-toggle-label" for="updates-demo">
    <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
    <span>Automatische Updates aktivieren</span>
  </label>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;label class="demo-toggle-label" for="updates-demo"&gt;&#10;  &lt;input id="updates-demo" type="checkbox" role="switch" class="toggle" checked&gt;&#10;  &lt;span&gt;Enable Automatic Updates&lt;/span&gt;&#10;&lt;/label&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="checkboxes">

<h3 id="checkboxes">Checkboxen</h3>
<p class="component-description">Lassen Sie Nutzer so viele Optionen wählen, wie sie brauchen. Fassen Sie zusammengehörige Optionen unter einer Legende zusammen.</p>

<div class="component-preview">
<fieldset>
  <legend>Release-Updates</legend>
  <label><input type="checkbox" name="updates" value="features" checked> Neue Funktionen</label>
  <label><input type="checkbox" name="updates" value="maintenance"> Wartungshinweise</label>
</fieldset>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Release updates&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="features" checked&gt; New features&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="maintenance"&gt; Maintenance notices&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="radios">

<h3 id="radios">Radiobuttons</h3>
<p class="component-description">Nutzen Sie Radiobuttons für eine Auswahl aus einer kurzen Liste.</p>

<div class="component-preview">
<fieldset>
  <legend>Zustellart</legend>
  <label><input type="radio" name="delivery" value="email" checked> E-Mail</label>
  <label><input type="radio" name="delivery" value="workspace"> Posteingang im Workspace</label>
</fieldset>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Delivery method&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="email" checked&gt; Email&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="workspace"&gt; Workspace inbox&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="range">

<h3 id="range">Schieberegler</h3>
<p class="component-description">Lassen Sie Nutzer einen ungefähren Wert zwischen sichtbaren Grenzen wählen.</p>

<div class="component-preview">
<label for="preview-range">Vorschau-Zoom</label>
<input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100">
<p>50 % bis 150 %</p>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;label for="preview-range"&gt;Preview zoom&lt;/label&gt;&#10;&lt;input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100"&gt;&#10;&lt;p&gt;50% to 150%&lt;/p&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="file-upload">

<h3 id="file-upload">Dateiauswahl</h3>
<p class="component-description">Zeigen Sie die erlaubten Formate neben der nativen Dateiauswahl an.</p>

<div class="component-preview">
<label for="document-file">Projektbriefing</label>
<p id="document-formats">Nur PDF-Dateien.</p>
<input class="file-upload" type="file" id="document-file"
  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats">
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;label for="document-file"&gt;Project brief&lt;/label&gt;&#10;&lt;p id="document-formats"&gt;PDF files only.&lt;/p&gt;&#10;&lt;input class="file-upload" type="file" id="document-file"&#10;  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats"&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="feedback">

<header class="component-category-header">
<h2 id="feedback">Rückmeldung</h2>
<p>Meldungen und Ladezustände.</p>
</header>

<article class="component-entry" aria-labelledby="alerts">

<h3 id="alerts">Hinweise</h3>
<p class="component-description">Bestätigen Sie ein Ergebnis, melden Sie ein Problem oder erklären Sie, was Aufmerksamkeit braucht.</p>

<div class="component-preview">
<section aria-labelledby="alerts">
<div class="alert alert-primary" role="alert">
<strong>Achtung.</strong> Dies ist ein primärer Hinweis.
</div>

<div class="alert alert-success" role="status">
<strong>Gespeichert.</strong> Ihre Änderungen sind gesichert.
</div>

<div class="alert alert-warning" role="alert">
<strong>Vorsicht.</strong> Diese Aktion betrifft einen gemeinsam genutzten Zustand.
</div>

<div class="alert alert-error" role="alert">
<strong>Fehler.</strong> Das Formular konnte nicht gespeichert werden.
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="alert alert-primary" role="alert"&gt;&#10;  &lt;strong&gt;Heads up.&lt;/strong&gt; This is a primary alert.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-success" role="status"&gt;&#10;  &lt;strong&gt;Saved.&lt;/strong&gt; Your changes are persisted.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-warning" role="alert"&gt;&#10;  &lt;strong&gt;Careful.&lt;/strong&gt; This action affects shared state.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-error" role="alert"&gt;&#10;  &lt;strong&gt;Error.&lt;/strong&gt; Could not save the form.&#10;&lt;/div&gt;</code></pre>
</details>

<p class="component-note">Nutzen Sie <code>role=status</code> für Routine-Updates. Reservieren Sie <code>role=alert</code> für Probleme, die sofort Aufmerksamkeit brauchen.</p>

</article>

<article class="component-entry" aria-labelledby="loaders">

<h3 id="loaders">Ladeanzeigen</h3>
<p class="component-description">Zeigen Sie eine Ladeanzeige, solange etwas verarbeitet wird. Beschriften Sie sie, damit assistive Technologien sie erkennen.</p>

<div class="component-preview">
<section aria-labelledby="loaders">
<p class="demo-controls-row">
  <span class="loader loader-sm" role="status" aria-label="Wird geladen, klein"></span>
  <span class="loader" role="status" aria-label="Wird geladen, Standard"></span>
  <span class="loader loader-lg" role="status" aria-label="Wird geladen, groß"></span>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;span class="loader loader-sm" role="status" aria-label="Loading small"&gt;&lt;/span&gt;&#10;&lt;span class="loader" role="status" aria-label="Loading default"&gt;&lt;/span&gt;&#10;&lt;span class="loader loader-lg" role="status" aria-label="Loading large"&gt;&lt;/span&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="progress">

<h3 id="progress">Fortschritt</h3>
<p class="component-description">Zeigen Sie, wie viel erledigt ist, und geben Sie den Wert als Text an.</p>

<div class="component-preview">
<label for="import-progress">Kontakte werden importiert: 7 von 10</label>
<progress class="progress" id="import-progress" value="7" max="10">70 %</progress>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;label for="import-progress"&gt;Importing contacts: 7 of 10&lt;/label&gt;&#10;&lt;progress class="progress" id="import-progress" value="7" max="10"&gt;70%&lt;/progress&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="meter">

<h3 id="meter">Messanzeige</h3>
<p class="component-description">Zeigen Sie, wie viel einer bekannten Kapazität belegt ist.</p>

<div class="component-preview">
<label for="storage-meter">Belegter Speicher: 42 von 100 GB</label>
<meter class="meter" id="storage-meter" min="0" max="100"
  low="70" high="90" optimum="0" value="42">42 GB</meter>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;label for="storage-meter"&gt;Storage used: 42 of 100 GB&lt;/label&gt;&#10;&lt;meter class="meter" id="storage-meter" min="0" max="100"&#10;  low="70" high="90" optimum="0" value="42"&gt;42 GB&lt;/meter&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="skeleton">

<h3 id="skeleton">Lade-Platzhalter</h3>
<p class="component-description">Reservieren Sie den Platz, den ein Ergebnis einnehmen wird, damit die Seite beim Laden ruhig bleibt.</p>

<div class="component-preview">
<div role="status">
  <p>Projektdetails werden geladen</p>
  <div class="skeleton skeleton-title" aria-hidden="true"></div>
  <div class="skeleton skeleton-text" aria-hidden="true"></div>
</div>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div role="status"&gt;&#10;  &lt;p&gt;Loading project details&lt;/p&gt;&#10;  &lt;div class="skeleton skeleton-title" aria-hidden="true"&gt;&lt;/div&gt;&#10;  &lt;div class="skeleton skeleton-text" aria-hidden="true"&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="empty">

<h3 id="empty">Leere Zustände</h3>
<p class="component-description">Erklären Sie ein leeres Ergebnis und bieten Sie einen klaren nächsten Schritt an.</p>

<div class="component-preview">
<div class="empty empty-state">
  <p class="empty-title">Keine gespeicherten Projekte</p>
  <p class="empty-description">Speichern Sie ein Projekt, um es später hier wiederzufinden.</p>
  <div class="empty-actions"><a class="button secondary" href="/examples/">Beispiele ansehen</a></div>
</div>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="empty empty-state"&gt;&#10;  &lt;p class="empty-title"&gt;No saved projects&lt;/p&gt;&#10;  &lt;p class="empty-description"&gt;Save a project to find it here later.&lt;/p&gt;&#10;  &lt;div class="empty-actions"&gt;&lt;a class="button secondary" href="/examples/"&gt;Browse examples&lt;/a&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="surface">

<header class="component-category-header">
<h2 id="surface">Karten und Tabellen</h2>
<p>Inhalte gruppieren und Werte vergleichen.</p>
</header>

<article class="component-entry" aria-labelledby="cards">

<h3 id="cards">Karten</h3>
<p class="component-description">Nutzen Sie eine Karte, um eine Überschrift, ihren Begleittext und eine zugehörige Aktion zu gruppieren.</p>

<div class="component-preview">
<section class="row" aria-labelledby="cards">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Leichtgewichtig</h3>
      <p>Skeletonic Starter ist gzippt kleiner als 1 kB.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Barrierefrei</h3>
      <p>Sichtbarer Fokus und Unterstützung für reduzierte Bewegung.</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">Modular</h3>
      <p>In Cascade Layers organisiert, für einfache Overrides.</p>
    </div>
  </article>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;section class="row"&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Lightweight&lt;/h3&gt;&#10;      &lt;p&gt;Skeletonic Starter is under 1 kB gzipped.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Accessible&lt;/h3&gt;&#10;      &lt;p&gt;Visible focus and reduced-motion support.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Modular&lt;/h3&gt;&#10;      &lt;p&gt;Cascade-layered for easy overrides.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="tables">

<h3 id="tables">Tabellen</h3>
<p class="component-description">Nutzen Sie Spaltenüberschriften, damit Leser denselben Wert über mehrere Zeilen vergleichen können.</p>

<div class="component-preview">
<section aria-labelledby="tables">
<table>
  <caption>Projektstatus nach Verantwortlichen</caption>
  <thead><tr><th scope="col">Projekt</th><th scope="col">Status</th><th scope="col">Verantwortlich</th></tr></thead>
  <tbody>
    <tr><th scope="row">Praxisleitfaden</th><td>Fertig</td><td>Marin</td></tr>
    <tr><th scope="row">Release Notes</th><td>In Prüfung</td><td>Sam</td></tr>
    <tr><th scope="row">API-Referenz</th><td>Entwurf</td><td>Ari</td></tr>
  </tbody>
</table>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;table&gt;&#10;  &lt;caption&gt;Project status by owner&lt;/caption&gt;&#10;  &lt;thead&gt;&lt;tr&gt;&lt;th scope="col"&gt;Project&lt;/th&gt;&lt;th scope="col"&gt;Status&lt;/th&gt;&lt;th scope="col"&gt;Owner&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;&#10;  &lt;tbody&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Field guide&lt;/th&gt;&lt;td&gt;Ready&lt;/td&gt;&lt;td&gt;Marin&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Release notes&lt;/th&gt;&lt;td&gt;In review&lt;/td&gt;&lt;td&gt;Sam&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;API reference&lt;/th&gt;&lt;td&gt;Draft&lt;/td&gt;&lt;td&gt;Ari&lt;/td&gt;&lt;/tr&gt;&#10;  &lt;/tbody&gt;&#10;&lt;/table&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="summary-list">

<h3 id="summary-list">Zusammenfassungslisten</h3>
<p class="component-description">Stellen Sie Labels und Werte paarweise dar, etwa in einer Prüfansicht, einem Beleg oder einem Einstellungsbereich.</p>

<div class="component-preview">
<dl class="summary-list">
  <div><dt>Empfänger</dt><dd>Sam Taylor</dd></div>
  <div><dt>Zustellung</dt><dd>Donnerstag, 10 bis 12 Uhr</dd></div>
  <div><dt>Hinweise</dt><dd>Am Empfang abgeben</dd></div>
</dl>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;dl class="summary-list"&gt;&#10;  &lt;div&gt;&lt;dt&gt;Recipient&lt;/dt&gt;&lt;dd&gt;Sam Taylor&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Delivery&lt;/dt&gt;&lt;dd&gt;Thursday, 10 am to noon&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Instructions&lt;/dt&gt;&lt;dd&gt;Leave at reception&lt;/dd&gt;&lt;/div&gt;&#10;&lt;/dl&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatar">

<h3 id="avatar">Avatare</h3>
<p class="component-description">Zeigen Sie Initialen, wenn ein Profil kein Foto hat. Lassen Sie den Namen der Person in der Nähe sichtbar.</p>

<div class="component-preview">
<div class="flex flex-middle gap-md">
  <span class="avatar rounded" aria-hidden="true"><span class="avatar-fallback">MT</span></span>
  <span><strong>Marin Taylor</strong><br>Design Lead</span>
</div>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="flex flex-middle gap-md"&gt;&#10;  &lt;span class="avatar rounded" aria-hidden="true"&gt;&lt;span class="avatar-fallback"&gt;MT&lt;/span&gt;&lt;/span&gt;&#10;  &lt;span&gt;&lt;strong&gt;Marin Taylor&lt;/strong&gt;&lt;br&gt;Design lead&lt;/span&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="typography">

<header class="component-category-header">
<h2 id="typography">Inhalt</h2>
<p>Code, Listen, Links und Trennlinien.</p>
</header>

<article class="component-entry" aria-labelledby="code-blocks">

<h3 id="code-blocks">Code und Tastenkürzel</h3>
<p class="component-description">Gestalten Sie technische Ausgaben mit code und Tastenkürzel mit kbd.</p>

<div class="component-preview">
<section aria-labelledby="code-blocks">
<p><code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code></p>
<p><code class="success">Build complete</code></p>
<p><code class="warning">This option will be removed in the next release</code></p>
<p><code class="error">Could not save the changes</code></p>
<p><code class="info">use --gr-h1 to override the heading scale</code></p>
</section>
<section>
<p>Drücken Sie <kbd>Ctrl</kbd>+<kbd>K</kbd>, um zur Suche zu springen.</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;code class="primary"&gt;npm install @sebastienrousseau/skeletonic-stylus&lt;/code&gt;&#10;&lt;code class="success"&gt;Build complete&lt;/code&gt;&#10;&lt;code class="warning"&gt;This option will be removed in the next release&lt;/code&gt;&#10;&lt;code class="error"&gt;Could not save the changes&lt;/code&gt;&#10;&lt;code class="info"&gt;use `--gr-h1` to override the heading scale&lt;/code&gt;&#10;&#10;Press &lt;kbd&gt;Ctrl&lt;/kbd&gt;+&lt;kbd&gt;K&lt;/kbd&gt; to focus the search.</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="lists">

<h3 id="lists">Listen</h3>
<p class="component-description">Wählen Sie ein Aufzählungszeichen für zusammengehörige Einträge. Nutzen Sie nummerierte Listen, wenn die Reihenfolge zählt.</p>

<div class="component-preview">
<section aria-labelledby="lists">
<ul class="square">
  <li>Eckige Aufzählungspunkte</li>
  <li>Eckige Aufzählungspunkte</li>
</ul>

<ul class="circle">
  <li>Kreis-Aufzählungspunkte</li>
  <li>Kreis-Aufzählungspunkte</li>
</ul>

<ul class="disc">
  <li>Gefüllte Aufzählungspunkte</li>
  <li>Gefüllte Aufzählungspunkte</li>
</ul>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;ul class="square"&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="circle"&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="disc"&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;&lt;/ul&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dividers">

<h3 id="dividers">Trennlinien</h3>
<p class="component-description">Markieren Sie einen Themenwechsel oder trennen Sie zusammengehörige Einträge. Wählen Sie eine Linie, die zur Grenze passt.</p>

<div class="component-preview">
<section aria-labelledby="dividers">
<div class="divider-gallery">
  <figure><figcaption><strong>Durchgezogen</strong><span>Markiert einen Themenwechsel.</span></figcaption>
    <hr class="hr-solid"></figure>
  <figure><figcaption><strong>Gestrichelt</strong><span>Trennt zusammengehörige Gruppen.</span></figcaption>
    <hr class="hr-dashed"></figure>
  <figure><figcaption><strong>Gepunktet</strong><span>Setzt eine leichte Pause in einer dichten Liste.</span></figcaption>
    <hr class="hr-dotted"></figure>
  <figure><figcaption><strong>Doppelt</strong><span>Markiert eine stärkere Grenze.</span></figcaption>
    <hr class="hr-doubled"></figure>
  <figure><figcaption><strong>Abgerundet</strong><span>Eine dickere Linie mit weichen Enden.</span></figcaption>
    <hr class="hr-rounded"></figure>
  <figure><figcaption><strong>Weich ausgeblendet</strong><span>Trennt Inhalte mit geringer Priorität.</span></figcaption>
    <hr class="hr-blurred"></figure>
  <figure><figcaption><strong>Kurz</strong><span>Setzt eine kurze Pause zwischen zentrierte Blöcke.</span></figcaption>
    <hr class="hr-small"></figure>
  <figure><figcaption><strong>Kreis in der Mitte</strong><span>Ein dekorativer Kreis auf der Linie.</span></figcaption>
    <hr class="hr-icon"></figure>
  <figure><figcaption><strong>Beschriftet</strong><span>Benennt den nächsten Abschnitt.</span></figcaption>
    <hr class="hr-text" aria-label="Details" data-content="Details"></figure>
  <figure><figcaption><strong>Vertikal</strong><span>Trennt Einträge in derselben Zeile.</span></figcaption>
    <div class="divider-inline"><span>Label</span><hr class="hr-vertical" aria-orientation="vertical"><span>Wert</span></div></figure>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;hr class="hr-dashed"&gt;&#10;&lt;hr class="hr-text" aria-label="Details" data-content="Details"&gt;&#10;&lt;hr class="hr-vertical" aria-orientation="vertical"&gt;</code></pre>
</details>

<p class="component-note">Nutzen Sie eine Überschrift, wenn Leser zu einem Abschnitt springen müssen. Eine beschriftete Linie ergänzt eine kurze Bildunterschrift.</p>

</article>

<article class="component-entry" aria-labelledby="link-effects">

<h3 id="link-effects">Link-Effekte</h3>
<p class="component-description">Wählen Sie eine Unterstreichung oder Klammern, damit der Link leicht zu finden ist.</p>

<div class="component-preview">
<section aria-labelledby="link-effects">
<p class="demo-tags">
  <a href="#link-effects" class="link-1">link-1</a> ·
  <a href="#link-effects" class="link-2">link-2</a> ·
  <a href="#link-effects" class="link-3">link-3</a> ·
  <a href="#link-effects" class="link-4">link-4</a> ·
  <a href="#link-effects" class="link-5">link-5</a> ·
  <a href="#link-effects" class="link-6">link-6</a> ·
  <a href="#link-effects" class="link-7">link-7</a> ·
  <a href="#link-effects" class="link-8">link-8</a> ·
  <a href="#link-effects" class="link-9">link-9</a> ·
  <a href="#link-effects" class="link-10">link-10</a> ·
  <a href="#link-effects" class="link-11">link-11</a> ·
  <a href="#link-effects" class="link-12">link-12</a>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;a href="#" class="link-1"&gt;Underline left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-2"&gt;Underline right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-3"&gt;Underline grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-4"&gt;Underline shrink to centre&lt;/a&gt;&#10;&lt;a href="#" class="link-5"&gt;Top + bottom, left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-6"&gt;Top + bottom, right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-7"&gt;Top + bottom, grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-8"&gt;Top + bottom, opposite start&lt;/a&gt;&#10;&lt;a href="#" class="link-9"&gt;Underline going up&lt;/a&gt;&#10;&lt;a href="#" class="link-10"&gt;Underline going down&lt;/a&gt;&#10;&lt;a href="#" class="link-11"&gt;Expanding brackets&lt;/a&gt;&#10;&lt;a href="#" class="link-12"&gt;Shrinking brackets&lt;/a&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="layout">

<header class="component-category-header">
<h2 id="layout">Layout und Medien</h2>
<p>Grids, Navigation und responsive Bilder.</p>
</header>

<article class="component-entry" aria-labelledby="grid">

<h3 id="grid">Grid</h3>
<p class="component-description">Ordnen Sie zusammengehörige Einträge in Spalten an und lassen Sie sie auf schmaleren Bildschirmen umbrechen.</p>

<div class="component-preview">
<section aria-labelledby="grid">
<div class="grid grid-cols-2 demo-grid">
  <div class="demo-cell">Hälfte</div>
  <div class="demo-cell demo-cell-alt">Hälfte</div>
</div>

<div class="grid grid-cols-3 demo-grid">
  <div class="demo-cell">Drittel</div>
  <div class="demo-cell demo-cell-alt">Drittel</div>
  <div class="demo-cell">Drittel</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2 demo-cell">
  Zwei Drittel (col-span-2)
  </div>
  <div class="demo-cell demo-cell-alt">Drittel</div>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="grid grid-cols-2"&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div class="col-span-2"&gt;Two thirds&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="header">

<h3 id="header">Responsiver Header</h3>
<p class="component-description">Halten Sie die wichtigsten Links beisammen und geben Sie dem Menü auf kleinen Bildschirmen ein kompaktes Layout.</p>

<div class="component-preview">
<section aria-labelledby="header">
<header class="sk-header">
  <a class="sk-brand" href="#">Marke</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Navigation ein- oder ausblenden">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">Startseite</a></li>
    <li><a href="#">Doku</a></li>
    <li><a href="#">Komponenten</a></li>
    <li><a href="#">Über uns</a></li>
  </ul>
</header>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&amp;lt;style&amp;gt;&#10;  /* Demo uses light-dark() so it adapts to colour-scheme. */&#10;  .sk-header{position:relative;display:flex;align-items:center;gap:1rem;padding:.75rem 1rem;border:1px solid var(--c-border);border-radius:.5rem;background:light-dark(#fff,#1a1a1a);color:light-dark(#1a1a1a,#f5f5f5);}&#10;  .sk-header .sk-brand{font-weight:600;color:light-dark(#0a0a0a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-toggle{position:absolute;left:-9999px;}&#10;  .sk-header .sk-burger{display:none;margin-left:auto;cursor:pointer;padding:.625rem .75rem;border:1px solid var(--c-border);border-radius:.375rem;font-size:1.125rem;line-height:1;min-width:2.75rem;min-height:2.75rem;color:inherit;background:transparent;}&#10;  .sk-header .sk-burger:focus-within,.sk-header .sk-toggle:focus-visible+.sk-burger{outline:2px solid hsl(210,100%,42%);outline-offset:2px;}&#10;  .sk-header .sk-menu{list-style:none;display:flex;gap:.25rem;margin:0 0 0 auto;padding:0;}&#10;  .sk-header .sk-menu a{display:inline-flex;align-items:center;min-height:2.75rem;padding:.5rem .875rem;border-radius:.375rem;color:light-dark(#1a1a1a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-menu a:hover{background:light-dark(#f4f4f5,#262629);}&#10;  @media (max-width:640px){&#10;    .sk-header .sk-burger{display:inline-flex;align-items:center;justify-content:center;}&#10;    .sk-header .sk-menu{display:none;flex-direction:column;gap:0;position:absolute;top:calc(100% + .25rem);left:0;right:0;background:light-dark(#fff,#1a1a1a);border:1px solid var(--c-border);border-radius:.5rem;padding:.375rem;box-shadow:0 4px 24px rgba(0,0,0,.18);z-index:10;}&#10;    .sk-header .sk-menu a{padding:.75rem 1rem;border-bottom:1px solid var(--c-border);}&#10;    .sk-header .sk-menu li:last-child a{border-bottom:0;}&#10;    .sk-header .sk-toggle:checked ~ .sk-menu{display:flex;}&#10;  }&#10;&amp;lt;/style&amp;gt;&#10;&lt;header class="sk-header"&gt;&#10;  &lt;a class="sk-brand" href="#"&gt;Brand&lt;/a&gt;&#10;  &lt;input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation"&gt;&#10;  &lt;label class="sk-burger" for="sk-nav-toggle" aria-hidden="true"&gt;☰&lt;/label&gt;&#10;  &lt;ul class="sk-menu"&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Docs&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Components&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;About&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/header&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatars">

<h3 id="avatars">Medienrahmen</h3>
<p class="component-description">Reservieren Sie Platz, bevor ein Bild lädt. Der Rahmen im Goldenen Schnitt behält seine Proportionen und zentriert das ganze Bild.</p>

<div class="component-preview">
<section aria-labelledby="avatars">
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain logo-frame">
  <img src="/images/logo.svg" alt="Skeletonic-Logo" width="642" height="565" loading="lazy">
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain"&gt;&#10;  &lt;img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy"&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="navigation">

<header class="component-category-header">
<h2 id="navigation">Navigation</h2>
<p>Helfen Sie Nutzern, sich zu orientieren und zu sehen, was als Nächstes kommt.</p>
</header>

<article class="component-entry" aria-labelledby="breadcrumb">

<h3 id="breadcrumb">Breadcrumbs</h3>
<p class="component-description">Zeigen Sie den Weg zurück zur übergeordneten Seite und markieren Sie die aktuelle Position.</p>

<div class="component-preview">
<nav class="breadcrumb" aria-label="Beispiel-Brotkrumennavigation">
  <ol class="breadcrumb-list">
    <li class="breadcrumb-item"><a class="breadcrumb-link" href="/">Startseite</a></li>
    <li class="breadcrumb-separator" aria-hidden="true"></li>
    <li class="breadcrumb-item"><span class="breadcrumb-page" aria-current="page">Komponenten</span></li>
  </ol>
</nav>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;nav class="breadcrumb" aria-label="Sample breadcrumb"&gt;&#10;  &lt;ol class="breadcrumb-list"&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;a class="breadcrumb-link" href="/"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-separator" aria-hidden="true"&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;span class="breadcrumb-page" aria-current="page"&gt;Components&lt;/span&gt;&lt;/li&gt;&#10;  &lt;/ol&gt;&#10;&lt;/nav&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="steps">

<h3 id="steps">Schritte</h3>
<p class="component-description">Markieren Sie die aktuelle Phase eines Prozesses, der sich über mehrere Ansichten erstreckt.</p>

<div class="component-preview">
<ol class="steps" role="list" aria-label="Veröffentlichungsschritte">
  <li>Entwurf</li>
  <li aria-current="step">Prüfung</li>
  <li>Veröffentlichung</li>
</ol>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;ol class="steps" role="list" aria-label="Publishing steps"&gt;&#10;  &lt;li&gt;Draft&lt;/li&gt;&#10;  &lt;li aria-current="step"&gt;Review&lt;/li&gt;&#10;  &lt;li&gt;Publish&lt;/li&gt;&#10;&lt;/ol&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="overlays">

<header class="component-category-header">
<h2 id="overlays">Overlays und Aufklappbares</h2>
<p>Details einblenden oder nah an einem Bedienelement halten.</p>
</header>

<article class="component-entry" aria-labelledby="accordions">

<h3 id="accordions">Akkordeons</h3>
<p class="component-description">Lassen Sie Leser einen Abschnitt für mehr Details öffnen, ohne die Seite zu verlassen.</p>

<div class="component-preview">
<details class="accordion-disclosure">
  <summary>Was enthält der Core?</summary>
  <div class="content"><p>Der Core liefert Typografie, Layout-Utilities und Theme-Tokens.</p></div>
</details>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;details class="accordion-disclosure"&gt;&#10;  &lt;summary&gt;What does the core include?&lt;/summary&gt;&#10;  &lt;div class="content"&gt;&lt;p&gt;The core provides type, layout utilities and theme tokens.&lt;/p&gt;&lt;/div&gt;&#10;&lt;/details&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dropdowns">

<h3 id="dropdowns">Dropdowns</h3>
<p class="component-description">Bieten Sie verwandte Ziele über einen einzigen Button an. Mit Escape schließt sich das Menü.</p>

<div class="component-preview">
<section aria-labelledby="dropdowns">
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  Dokumentation ansehen
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/de/erste-schritte/" class="dropdown-item">Erste Schritte</a></li>
    <li><a href="/examples/" class="dropdown-item">Beispiele</a></li>
    <li><a href="/de/tokens/" class="dropdown-item">Theme-Tokens</a></li>
  </ul>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger"&gt;&#10;  Browse documentation&#10;&lt;/button&gt;&#10;&lt;div id="demoDropdown" popover class="dropdown"&gt;&#10;  &lt;ul&gt;&#10;    &lt;li&gt;&lt;a href="/getting-started/" class="dropdown-item"&gt;Get started&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/examples/" class="dropdown-item"&gt;Examples&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/tokens/" class="dropdown-item"&gt;Theme tokens&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="modals">

<h3 id="modals">Dialoge</h3>
<p class="component-description">Fragen Sie eine Entscheidung ab, bevor der Leser weitermacht. Der Browser hält den Fokus im Modal.</p>

<div class="component-preview">
<section aria-labelledby="modals">
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">Vorschau-Dialog</h3>
  </div>
  <p>Wählen Sie Bestätigen oder Abbrechen, um dieses Beispiel zu schließen.</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">Abbrechen</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">Bestätigen</button>
  </div>
</dialog>
<button type="button" class="button primary" commandfor="demoModal" command="show-modal">Dialog öffnen</button>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle"&gt;&#10;  &lt;div class="modal-header"&gt;&#10;    &lt;h3 id="demoModalTitle"&gt;Preview dialog&lt;/h3&gt;&#10;  &lt;/div&gt;&#10;  &lt;p&gt;Choose Confirm or Cancel to close this example.&lt;/p&gt;&#10;  &lt;div class="modal-footer"&gt;&#10;    &lt;button type="button" class="button secondary" commandfor="demoModal" command="close"&gt;Cancel&lt;/button&gt;&#10;    &lt;button type="button" class="button primary" commandfor="demoModal" command="close"&gt;Confirm&lt;/button&gt;&#10;  &lt;/div&gt;&#10;&lt;/dialog&gt;&#10;&#10;&lt;button type="button" class="button primary" commandfor="demoModal" command="show-modal"&gt;Open Dialog&lt;/button&gt;</code></pre>
</details>

<p class="component-note">Der native Dialog schließt sich mit Escape und gibt den Fokus an sein Auslöseelement zurück.</p>

</article>

<article class="component-entry" aria-labelledby="tooltips">

<h3 id="tooltips">Tooltips</h3>
<p class="component-description">Zeigen Sie einen kurzen Hinweis neben einem Bedienelement. Dieses Beispiel öffnet sich per Tippen oder Tastatur.</p>

<div class="component-preview">
<section aria-labelledby="tooltips">
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  Tastaturhinweis anzeigen
</button>
<div id="demoTooltip" popover class="tooltip">Mit Escape schließen.</div>
</section>
</div>

<details class="component-code">
<summary>HTML anzeigen</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML kopieren</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="Beispiel-HTML"><code>&lt;button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger"&gt;&#10;  Show keyboard hint&#10;&lt;/button&gt;&#10;&lt;div id="demoTooltip" popover class="tooltip"&gt;Press Escape to dismiss.&lt;/div&gt;</code></pre>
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
  "name": "Skeletonic-CSS-Komponenten",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Buttons",
      "url": "https://skeletonic.com/de/komponenten/#buttons"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Button-Formen",
      "url": "https://skeletonic.com/de/komponenten/#button-shapes"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Button-Gruppen",
      "url": "https://skeletonic.com/de/komponenten/#button-groups"
    },
    {
      "@type": "ListItem",
      "position": 4,
      "name": "Badges",
      "url": "https://skeletonic.com/de/komponenten/#badges"
    },
    {
      "@type": "ListItem",
      "position": 5,
      "name": "Formularfelder",
      "url": "https://skeletonic.com/de/komponenten/#form-fields"
    },
    {
      "@type": "ListItem",
      "position": 6,
      "name": "Validierungszustände",
      "url": "https://skeletonic.com/de/komponenten/#status-inputs"
    },
    {
      "@type": "ListItem",
      "position": 7,
      "name": "Fieldsets",
      "url": "https://skeletonic.com/de/komponenten/#fieldsets"
    },
    {
      "@type": "ListItem",
      "position": 8,
      "name": "Schalter",
      "url": "https://skeletonic.com/de/komponenten/#toggles"
    },
    {
      "@type": "ListItem",
      "position": 9,
      "name": "Checkboxen",
      "url": "https://skeletonic.com/de/komponenten/#checkboxes"
    },
    {
      "@type": "ListItem",
      "position": 10,
      "name": "Radiobuttons",
      "url": "https://skeletonic.com/de/komponenten/#radios"
    },
    {
      "@type": "ListItem",
      "position": 11,
      "name": "Schieberegler",
      "url": "https://skeletonic.com/de/komponenten/#range"
    },
    {
      "@type": "ListItem",
      "position": 12,
      "name": "Dateiauswahl",
      "url": "https://skeletonic.com/de/komponenten/#file-upload"
    },
    {
      "@type": "ListItem",
      "position": 13,
      "name": "Hinweise",
      "url": "https://skeletonic.com/de/komponenten/#alerts"
    },
    {
      "@type": "ListItem",
      "position": 14,
      "name": "Ladeanzeigen",
      "url": "https://skeletonic.com/de/komponenten/#loaders"
    },
    {
      "@type": "ListItem",
      "position": 15,
      "name": "Fortschritt",
      "url": "https://skeletonic.com/de/komponenten/#progress"
    },
    {
      "@type": "ListItem",
      "position": 16,
      "name": "Messanzeige",
      "url": "https://skeletonic.com/de/komponenten/#meter"
    },
    {
      "@type": "ListItem",
      "position": 17,
      "name": "Lade-Platzhalter",
      "url": "https://skeletonic.com/de/komponenten/#skeleton"
    },
    {
      "@type": "ListItem",
      "position": 18,
      "name": "Leere Zustände",
      "url": "https://skeletonic.com/de/komponenten/#empty"
    },
    {
      "@type": "ListItem",
      "position": 19,
      "name": "Karten",
      "url": "https://skeletonic.com/de/komponenten/#cards"
    },
    {
      "@type": "ListItem",
      "position": 20,
      "name": "Tabellen",
      "url": "https://skeletonic.com/de/komponenten/#tables"
    },
    {
      "@type": "ListItem",
      "position": 21,
      "name": "Zusammenfassungslisten",
      "url": "https://skeletonic.com/de/komponenten/#summary-list"
    },
    {
      "@type": "ListItem",
      "position": 22,
      "name": "Avatare",
      "url": "https://skeletonic.com/de/komponenten/#avatar"
    },
    {
      "@type": "ListItem",
      "position": 23,
      "name": "Code und Tastenkürzel",
      "url": "https://skeletonic.com/de/komponenten/#code-blocks"
    },
    {
      "@type": "ListItem",
      "position": 24,
      "name": "Listen",
      "url": "https://skeletonic.com/de/komponenten/#lists"
    },
    {
      "@type": "ListItem",
      "position": 25,
      "name": "Trennlinien",
      "url": "https://skeletonic.com/de/komponenten/#dividers"
    },
    {
      "@type": "ListItem",
      "position": 26,
      "name": "Link-Effekte",
      "url": "https://skeletonic.com/de/komponenten/#link-effects"
    },
    {
      "@type": "ListItem",
      "position": 27,
      "name": "Grid",
      "url": "https://skeletonic.com/de/komponenten/#grid"
    },
    {
      "@type": "ListItem",
      "position": 28,
      "name": "Responsiver Header",
      "url": "https://skeletonic.com/de/komponenten/#header"
    },
    {
      "@type": "ListItem",
      "position": 29,
      "name": "Medienrahmen",
      "url": "https://skeletonic.com/de/komponenten/#avatars"
    },
    {
      "@type": "ListItem",
      "position": 30,
      "name": "Breadcrumbs",
      "url": "https://skeletonic.com/de/komponenten/#breadcrumb"
    },
    {
      "@type": "ListItem",
      "position": 31,
      "name": "Schritte",
      "url": "https://skeletonic.com/de/komponenten/#steps"
    },
    {
      "@type": "ListItem",
      "position": 32,
      "name": "Akkordeons",
      "url": "https://skeletonic.com/de/komponenten/#accordions"
    },
    {
      "@type": "ListItem",
      "position": 33,
      "name": "Dropdowns",
      "url": "https://skeletonic.com/de/komponenten/#dropdowns"
    },
    {
      "@type": "ListItem",
      "position": 34,
      "name": "Dialoge",
      "url": "https://skeletonic.com/de/komponenten/#modals"
    },
    {
      "@type": "ListItem",
      "position": 35,
      "name": "Tooltips",
      "url": "https://skeletonic.com/de/komponenten/#tooltips"
    }
  ]
}
</script>
