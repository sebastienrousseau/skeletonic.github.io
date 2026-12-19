---
title: "Skeletonic CSS のアクセシビリティと WCAG 2.2 対応"
description: "Skeletonic がキーボードフォーカス、コントラスト、スキップリンク、動きの軽減、ライト／ダークテーマをどう扱うかと、サイトでまだテストすべき点を解説します。標準の RTL 対応やオプトインできるミックスインも紹介します。"
layout: page
permalink: https://skeletonic.com/ja/akseshibirithi/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "wcag 2.2、アクセシビリティ、フォーカスの可視化、スキップリンク、prefers-reduced-motion、コントラスト"
language: ja
schema_type: "TechArticle"
translation_key: "/accessibility/"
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
software_version: "0.0.16"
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
headline: "Skeletonic CSS のアクセシビリティ"
---

まずはセマンティックな HTML から始めましょう。Skeletonic は、見えるフォーカススタイル、動きの軽減への対応、右から左へのレイアウト用の CSS 論理プロパティを提供します。作成したページの色、ラベル、キーボード操作は、以下のチェックで確認してください。

<hr class="hr-text" data-content="標準で対応">

## アクセシビリティ機能

| WCAG 2.2 達成基準 | ライブラリが提供するもの | 確認方法 |
|---|---|---|
| **1.4.3 コントラスト（最低限） – AA** | `--cl-primary` と `--cl-secondary` を白地に対して 4.5:1 以上になるよう暗く調整 | DevTools → コントラストチェッカー |
| **1.4.11 非テキストのコントラスト – AA** | フォームの枠線、ボタン、バッジはすべて 3:1 以上 | 同上 |
| **2.4.7 フォーカスの可視化 – AA** | フォーカス可能なすべての要素に `:focus-visible` のリング（暗い背景では黄色、明るい背景では青） | `Tab` で任意のページを移動 |
| **2.4.11 フォーカスが隠されない – AA（2.2 で新設）** | 固定ヘッダーの高さを抑え、フォーカス時の scroll-margin を確保 | `Tab` で固定ヘッダーの下まで移動 |
| **2.5.8 ターゲットのサイズ – AA（2.2 で新設）** | ボタン／リンク：当たり判定 24×24 CSS px 以上 | DevTools のボックスモデル |
| **1.4.12 テキストの間隔 – AA** | すべての要素がユーザーによる line-height / letter-spacing の上書きを反映 | DevTools で上書き |
| **2.3.3 インタラクションによるアニメーション – AAA** | すべてのアニメーションクラスを次の条件で囲んでいます： `@media (prefers-reduced-motion: no-preference)` | OS の「視差効果を減らす」設定 |
| **1.4.10 リフロー – AA** | 320 px で横スクロールなしにレイアウトが機能 | DevTools の狭いビューポート |
| **ダークモード** | `prefers-color-scheme: dark` がトークンを自動で切り替え | OS のダークモード切り替え |
| **RTL & 論理プロパティ（3.1.2 / 1.4.10）** | 方向に依存する CSS はすべて `margin-inline-*`、`padding-inline-*`、`border-inline-*`、`inset-inline-*`、`text-align: start/end` を使用しています。サイドバー、リンクの下線アニメーション、コードブロックのアクセント線は次の設定で反転します： `<html dir="rtl">` | `<html dir="rtl">` の切り替え |
| **`forced-colors: active`**（Windows ハイコントラストモード） | すべてのフォーカスルールに `CanvasText` のアウトラインによるフォールバックがあります。ハイコントラストモードでもコンテンツは消えません | Edge → 設定 → ハイコントラスト |

<hr class="hr-text" data-content="Mixins">

## Stylus オプトインできるミックスイン

ソースからコンパイルする場合、`src/stylus/utilities/mixins.styl` で次のミックスインを利用できます：

| ミックスイン | 用途 |
|---|---|
| `focus-ring()` | 次を尊重するハイコントラストのフォーカスリング： `:focus-visible` |
| `visually-hidden()` | フォーカス可能なまま残るスクリーンリーダー専用テキスト |
| `skip-link()` | フォーカス時に表示されるアンカー |
| `reduced-motion()` | 任意のブロックを次で囲みます： `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Windows ハイコントラストモード向けの調整 |
| `target-size(24px)` | クリック可能な要素を最小タップサイズまでパディングで広げる |

例：

```stylus
// Apply a strong focus ring on a custom button
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="スキップリンク">

## スキップリンクのヘルパー

これを **`<body>` 内の最初**に置きます：

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

このクラスはコアスタイルシートには**含まれていません**（そのためページの容量は増えません）。自分で書く 4 行のスニペットか、付属の `skip-link()` ミックスインを使います。このサイトでも使っています。ページにフォーカスして Tab キーを押すと、左上に表示されます。

<hr class="hr-text" data-content="RTL">

## 標準で RTL に対応

`<html>`（または任意のサブツリー）に `dir="rtl"` を設定すると、CSS を 1 行も追加せずにインライン軸が反転します：

```html
<html lang="ar" dir="rtl">
  …
  <body>
    <a href="#main" class="skip-link">تخطي إلى المحتوى</a>
    …
  </body>
</html>
```

自動で反転するもの：パディング、マージン、ボーダー、フォームとテーブルの配置、`components/navbar.styl` のオフキャンバスのハンバーガーサイドバー、12 種類の `.link-1`…`.link-12` 下線アニメーション（`elements/link-effects.styl` 内の `[dir="rtl"]` 上書きブロックにより、RTL でも「from-start」／「from-end」の意味を明示的に保ちます）。反転しないもの：`<code>` と `<pre>` のブロック。コードは慣例として左から右に書くため、`direction: ltr` のままです。

<hr class="hr-text" data-content="テーマ化できる見出し">

## `--gr-h1`… でテーマ化できる見出し`--gr-h6`

v2.0.0 では `<h1>`–`<h6>` のルールが実行時の CSS カスタムプロパティに接続されているため、Stylus を再コンパイルせずにタイポグラフィのテーマを変えられます。デフォルトは比率 1.27（短三度）です：

```css
:root {
  --gr-h1: 4.2rem;
  --gr-h2: 3.3rem;
  --gr-h3: 2.6rem;
  --gr-h4: 2.0rem;
  --gr-h5: 1.6rem;
  --gr-h6: 1.3rem;
}
```

任意の祖先要素で上書きできます：

```css
.my-section {
  --gr-h1: 3.0rem;  /* tighter for an in-page hero */
  --gr-h2: 2.4rem;
}
```

行の高さも同じパターンです：`--gr-lh-h1` … `--gr-lh-h6`。

<hr class="hr-text" data-content="検証">

## 自分のページを検証する

ライブラリには `scripts/` 配下に `a11y-test.mjs` スクリプトが含まれており、渡したすべての URL に対して [axe-core](https://github.com/dequelabs/axe-core) を実行します。

```bash
node scripts/a11y-test.mjs https://example.com
```

CI は、プッシュのたびに `dist/index.html` のショーケースページに対してこのスクリプトを実行します。

[v2.0.0 リリースについて読む →](/ja/henkou-rireki/) · [セキュリティページを見る →](/ja/sekiyurithi/)
