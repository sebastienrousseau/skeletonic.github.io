---
title: "Skeletonic CSS | 軽量なレスポンシブ CSS フレームワーク"
description: "gzip で 1 kB 未満の Skeletonic Starter でレスポンシブなサイトを作れます。流動的なタイポグラフィと柔軟なレイアウトを備え、フォームやコンポーネントは必要に応じて追加できます。テーマも CSS だけで調整できます。"
layout: index
permalink: https://skeletonic.com/ja/
date: 2026-05-01
author: Sebastien Rousseau
theme_color: "#315777"
# The manifest uses these keys for the short name and toolbar colour.
short_name: "Skeletonic"
theme-color: "#315777"
keywords: "css、stylus、css フレームワーク、oklch、css grid、コンテナクエリ、view transitions、css カスケードレイヤー、アクセシブルな css、wcag 2.2、rtl、javascript 不要、htmx"
language: ja
translation_key: "/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
banner: "https://cloudcdn.pro/skeletonic/v1/banner/skeletonic.webp"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css_2: "/css/site.css"
tagline: "gzip 圧縮で 1 kB 未満から始められるオープンソースの CSS フレームワーク。レスポンシブレイアウト、流動的なタイポグラフィ、オプションの UI コンポーネントを備えています。"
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
headline: "レスポンシブな CSS。軽さを保つ設計。"
lead: "素の HTML と 1 つのスタイルシートで作れます。レスポンシブなグリッドと柔軟なレイアウトを使い、必要になったらコンポーネントを追加します。"
nav_1_label: "ドキュメント"
nav_1_url: "/ja/hajimeni/"
nav_4_label: "テンプレート"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "概要"
foot_a_1_label: "このプロジェクトについて"
foot_a_1_url: "/ja/gaiyo/"
foot_a_2_label: "SSG で作成"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "法的情報"
foot_b_1_label: "アクセシビリティ"
foot_b_1_url: "/ja/akseshibirithi/"
foot_b_2_label: "利用規約"
foot_b_2_url: "/ja/riyou-kiyaku/"
foot_b_3_label: "プライバシーポリシー"
foot_b_3_url: "/ja/puraibashi/"
foot_c_title: "サポート"
foot_c_1_label: "お問い合わせ"
foot_c_1_url: "/ja/otoiawase/"
foot_d_title: "フォロー"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
---

<div class="roots-guide">
  <img class="roots-logo" src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Skeletonic" width="642" height="565" fetchpriority="high">
  <div class="roots-start">
    <a class="roots-button" href="#start">Skeletonic を追加</a>
    <a class="roots-secondary" href="/ja/konponentsu/">コンポーネントを見る</a>
  </div>
  <section class="roots-benefits" aria-label="同梱物">
    <div>
      <h2>gzip で 1 kB 未満</h2>
      <p>Skeletonic Starter は、1 つのスタイルシートで流動的なタイポグラフィ、レスポンシブレイアウト、基本的なコントロールを提供します。</p>
    </div>
    <div>
      <h2>オプションの UI コンポーネント</h2>
      <p>UI スタイルシートでボタン、フォーム、ダイアログを追加できます。ライブラリは CSS だけで動作します。</p>
    </div>
    <div>
      <h2>CSS でテーマを調整</h2>
      <p><a href="/ja/tokens/">CSS カスタムプロパティ</a>で色や余白を変えられます。さらに細かく制御したいときは Stylus のソースを使います。</p>
    </div>
  </section>
  <nav class="roots-nav" aria-label="このページの内容">
    <a href="#start">インストール</a>
    <a href="#grid">グリッド</a>
    <a href="#type">タイポグラフィ</a>
    <a href="#forms">フォーム</a>
    <a href="/examples/">サンプル</a>
  </nav>
  <section id="start" aria-labelledby="install-heading">
    <h2 id="install-heading">Skeletonic CSS のインストール</h2>
    <p><a href="/css/skeletonic-starter.min.css" download>Skeletonic Starter</a> をダウンロードし、HTML ファイルと同じ場所に保存します。ページの <code>&lt;head&gt;</code> の中に次のリンクを追加してください。</p>
    <pre tabindex="0" role="region" aria-label="スタイルシートのリンク"><code>&lt;link rel="stylesheet"
  href="skeletonic-starter.min.css"&gt;</code></pre>
    <p>完全な Core、オプションの UI バンドル、Stylus のソースについては<a href="/ja/hajimeni/">インストールガイド</a>をご覧ください。</p>
  </section>
  <section id="grid" aria-labelledby="grid-heading">
    <h2 id="grid-heading">レスポンシブグリッド</h2>
    <p>コンテナに <code>.auto-grid</code> を追加します。列が利用できる幅を分け合い、小さな画面では縦に積み重なります。</p>
    <div class="auto-grid roots-grid">
      <div>1 列目</div>
      <div>2 列目</div>
    </div>
    <p><a href="/examples/#responsive-grid">レスポンシブグリッドの例を見る</a></p>
  </section>
  <section id="type" aria-labelledby="type-heading">
    <h2 id="type-heading">流動的なタイポグラフィ</h2>
    <h3 class="roots-type">どの画面でも読みやすい間隔。</h3>
    <p>ビューポートの変化に合わせて、テキスト、余白、コントロールが一緒に拡大縮小します。画像はコンテナに収まり、縦横比を保ちます。本文にはデバイスのシステムフォントを使います。</p>
  </section>
  <section id="forms" aria-labelledby="forms-heading">
    <h2 id="forms-heading">フォーム</h2>
    <p>Skeletonic が<a href="/ja/konponentsu/#form-fields">フォームコントロールと検証状態</a>にどうスタイルを付けるかをご覧ください。</p>
    <div id="project-demo" hidden>
      <p>プロジェクトに名前を付け、表示する列の数を選びます。</p>
      <div class="roots-fields">
        <div>
          <label for="project">プロジェクト名</label>
          <input id="project" type="text" maxlength="60" placeholder="週末のプロジェクト">
        </div>
        <div>
          <label for="layout">レイアウト</label>
          <select id="layout">
            <option value="1">1 列</option>
            <option value="2">2 列</option>
            <option value="3">3 列</option>
          </select>
        </div>
      </div>
      <div class="project-preview" role="group" aria-label="レイアウトのプレビュー">
        <p id="project-preview-name">週末のプロジェクト</p>
        <div id="project-preview-grid" class="project-preview-grid" data-columns="1" aria-hidden="true">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
    <script src="/js/project-demo.js" defer></script>
  </section>
</div>
