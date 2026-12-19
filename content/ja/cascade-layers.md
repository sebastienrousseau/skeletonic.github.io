---
title: "CSS カスケードレイヤー | Skeletonic"
description: "Skeletonic を名前付きの CSS カスケードレイヤーで読み込み、独自のスタイルでカスタマイズします。読み込み順と実践的な上書きの例を紹介します。サブレイヤーの構成と、主要なブラウザの対応状況もあわせてまとめています。"
layout: page
permalink: https://skeletonic.com/ja/cascade-layers/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css カスケードレイヤー、@layer、css 詳細度、!important、css の上書き、フレームワークの上書き"
language: "ja"
schema_type: "TechArticle"
translation_key: "/cascade-layers/"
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
headline: "CSS カスケードレイヤー"
---

Skeletonic が提供するすべてのルールは、1 つの CSS [カスケードレイヤー](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer)に包まれています。コンパイル済みの `skeletonic.min.css` は次の宣言で始まります：

```css
@layer skeletonic.reset, skeletonic.tokens, skeletonic.layout,
       skeletonic.elements, skeletonic.components, skeletonic.utilities;
@layer skeletonic { /* …everything else… */ }
```

レイヤー内のカスケード順は、概念上の積み重ねと同じです：リセット → トークン → レイアウト → 要素 → コンポーネント → ユーティリティ。

<hr class="hr-text" data-content="理由">

## なぜ重要なのか

**レイヤーの外に書いたものは常に優先されます。**コンポーネントの CSS、ダークモードの調整、そのページだけのスタイルも同様で、詳細度の小細工も `!important` も、フレームワークのセレクタより詳細度を上げる工夫も不要です。

試してみましょう。Skeletonic を読み込んでいるページに次を追加します：

```css
.button {
  background: hot pink;
  border-radius: 0;
}
```

Skeletonic 自身の `.button` セレクタがまったく同じ要素を対象にしていても、ボタンの上書きが適用されます。レイヤーなしのルールが勝つのは、**レイヤーなしのカスケード層が、どの名前付きレイヤーよりも常に上にある**からです。

<hr class="hr-text" data-content="サブレイヤー">

## サブレイヤー

Skeletonicの 6 つのサブレイヤーを使えば、フレームワークをピンポイントで狙えます。余白のトークンだけを上書きし、コンポーネントはそのままにするには：

```css
@layer skeletonic.tokens {
  :root {
    --gr-h1: 5rem;
    --cl-primary: hsl(280, 80%, 45%);
  }
}
```

または、Skeletonic のコンポーネントより*上*、ユーティリティより*下*のカスケードに入る独自のコンポーネントレイヤーを提供するには：

```css
@layer skeletonic, app-components, skeletonic.utilities;

@layer app-components {
  .my-card { /* … */ }
}
```

<hr class="hr-text" data-content="ブラウザ対応">

## ブラウザ対応

カスケードレイヤーは 2022 年の機能です。Baseline での対応：Chrome 99、Firefox 97、Safari 15.4。**すべてのエバーグリーンブラウザと、直近 2 年分の Safari がレイヤーに対応しています。**Skeletonic の `.browserslistrc` は `> 0.5%, last 2 versions, Firefox ESR, not dead` を対象としており、そのすべてが `@layer` に対応しています。

万一古いブラウザに対応する必要がある場合、非対応のブラウザでは Skeletonic のルールが本来の詳細度で適用されます。ルールは有効なまま、レイヤーなしの CSS で上書きできないだけです。壊れるのではなく、穏やかに機能が落ちるだけです。

[MDN で @layer の仕様を読む ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) · [デザイントークン →](/ja/tokens/) · [コンポーネントを見る →](/ja/konponentsu/)
