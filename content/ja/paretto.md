---
title: "CSS カラーパレットとブランドトークン | Skeletonic"
description: "Skeletonic の Material、Tachyons、Web セーフのカラーパレットを紹介します。読みやすいコントラストで色を選ぶためのカラートークンと例があります。OKLCH テーマのカスタマイザーで色をその場で試せます。"
layout: page
permalink: https://skeletonic.com/ja/paretto/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css カラーパレット、マテリアル、tachyons、web セーフカラー、デザイントークン"
language: ja
schema_type: "TechArticle"
translation_key: "/palettes/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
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
nav_1_label: "はじめに"
nav_1_url: "/ja/hajimeni/"
nav_2_label: "コンポーネント"
nav_2_url: "/ja/konponentsu/"
nav_3_label: "サンプル"
nav_3_url: "/examples/"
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
headline: "CSS カラーパレットとブランドトークン"
---

<style>
  .swatch-grey-100 { background-color: var(--cl-grey-100); }
  .swatch-grey-200 { background-color: var(--cl-grey-200); }
  .swatch-grey-300 { background-color: var(--cl-grey-300); }
  .swatch-grey-400 { background-color: var(--cl-grey-400); }
  .swatch-grey-500 { background-color: var(--cl-grey-500); color: #fff; }
  .swatch-grey-600 { background-color: var(--cl-grey-600); color: #fff; }
  .swatch-grey-700 { background-color: var(--cl-grey-700); color: #fff; }
  .swatch-grey-900 { background-color: var(--cl-grey-900); color: #fff; }
  .swatch-primary { background-color: hsl(210, 100%, 42%); color: #fff; }
  .swatch-secondary { background-color: hsl(195, 100%, 33%); color: #fff; }
  .swatch-tertiary { background-color: #757c8a; color: #09090b; }
  .prose pre.oklch-output { margin-block-start: 1rem; }
</style>

プロジェクトに合うパレットを選びます。Material、Tachyons、Web セーフカラーは個別のスタイルシートとして提供され、コアと一緒に読み込めます。

| パレット | ファイル | サイズ（minify） |
|---|---|---|
| Material | `css/palettes/material/skeletonic-material.min.css` | 約 17.4 KB |
| Tachyons | `css/palettes/tachyons/skeletonic-tachyons.min.css` | 7.3 KB |
| Web セーフ | `css/palettes/websafe/skeletonic-websafe.min.css` | 約 3.5 KB |

このページは **Tachyons** パレットを読み込んでいるため、下のカラーユーティリティクラスが正しく表示されます。

<hr class="hr-text" data-content="OKLCH カスタマイザー">

## OKLCH テーマのインタラクティブなカスタマイザー

下のスライダーでブランドの明度、彩度、色相を調整すると、WCAG AAA を満たす OKLCH の色定義がリアルタイムで生成されます。

<div class="oklch-builder" id="oklchBuilder">
  <div class="oklch-control">
    <label for="oklchL">明度（L）：</label>
    <input type="range" id="oklchL" min="0.2" max="0.9" step="0.01" value="0.45">
  </div>
  <div class="oklch-control">
    <label for="oklchC">彩度（C）：</label>
    <input type="range" id="oklchC" min="0.01" max="0.35" step="0.01" value="0.20">
  </div>
  <div class="oklch-control">
    <label for="oklchH">色相（H）：</label>
    <input type="range" id="oklchH" min="0" max="360" step="1" value="250">
  </div>
  <div class="oklch-preview" id="oklchPreview">oklch(0.45 0.20 250)</div>
  <pre class="oklch-output"><code id="oklchCode" class="language-css">:root {
  --cl-primary: oklch(0.45 0.20 250);
}</code></pre>
</div>

<hr class="hr-text" data-content="グレー">

## Skeletonic コアのグレー

コアスタイルシートには、`--cl-grey-100` … `--cl-grey-1000` として公開された、アクセシブルな 11 段階のグレースケールが含まれます。

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-100">
    100
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-300">
    300
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-500">
    500
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-700">
    700
  </div>
</div>

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-200">
    200
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-400">
    400
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-600">
    600
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-900">
    900
  </div>
</div>

<hr class="hr-text" data-content="ブランド">

## ブランドカラー（v2.0.0 – AA コントラスト）

v2.0.0 では、デフォルトで白い文字に対して **WCAG 4.5:1** を満たすよう、プライマリとセカンダリのトークンを暗く調整しました。

<div class="row margin-top-3">
  <div class="flex-4 padding-3 text-center swatch-primary">
    <strong>--cl-primary</strong><br>hsl(210 100% 42%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-secondary">
    <strong>--cl-secondary</strong><br>hsl(195 100% 33%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-tertiary">
    <strong>--cl-tertiary</strong><br>#757c8a
  </div>
</div>

> **注意。**`--cl-tertiary`（#757c8a）は白背景に対して 4.71:1 です。これは**大きな文字**（太字 18px 以上 / 通常 24px 以上）では AA を満たしますが、本文の文字では満たしません。より暗い背景と組み合わせるか、重要でない装飾にのみ使ってください。

<hr class="hr-text" data-content="Tachyons">

## Tachyons パレットのユーティリティクラス

`skeletonic-tachyons.min.css` を読み込むと、単一用途のカラークラス一式が使えるようになります。同梱の成果物と同じもので、オプトインのモジュールです。

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

Tachyons パレットの完全な仕様は [tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/) にあります。ここで提供しているのは Skeletonic がコンパイルしたものです。

[コンポーネントに戻る →](/ja/konponentsu/)
