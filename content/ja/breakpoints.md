---
title: "レスポンシブ CSS のブレークポイント | Skeletonic"
description: "Skeletonic CSS のコンテナがビューポートのサイズにどう適応するかと、別のレイアウトが必要なときに使うブレークポイントを解説します。ブレークポイントが多い理由と、普段は意識しなくてよい理由も詳しく説明します。"
layout: page
permalink: https://skeletonic.com/ja/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css ブレークポイント、レスポンシブデザイン、モバイルファースト、コンテナクエリ、em ブレークポイント"
language: "ja"
schema_type: "TechArticle"
translation_key: "/breakpoints/"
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
headline: "レスポンシブ CSS のブレークポイント"
---

読みやすいページ幅にするには `.container` から始めます。Skeletonic は、スマートフォンから大画面まで、ビューポートの拡大に合わせてコンテナを調整します。レイアウトに独自のブレークポイントが必要なときは、下のリファレンスを使ってください。

<hr class="hr-text" data-content="理由">

## なぜこんなに多いのか

理由は 2 つあります：

1. すべてのプロジェクトに当てはまる**唯一の「正しい」ブレークポイントはありません**。最新のコンテナクエリでコンポーネント単位ではようやく解決しましたが、ページ全体のコンテナはやはり幅を選ぶ必要があります。4 つの大きな段階より 38 の小さな段階の方が、選択を誤ったときの影響が小さくなります。
2. **`em` ベースのクエリはユーザーの設定に適応します。**各クエリは `em` 基準のため、ルートのフォントサイズを 24 px にしているユーザーには自動的に大きなしきい値が適用され、デザイナーの想定ではなく*そのユーザーの*テキストに余裕が必要になったときにレイアウトが組み変わります。

<hr class="hr-text" data-content="用途">

## 意識する必要はありません

38 の段階は `.container` が内部で使うデフォルトです。自分でコンポーネントの CSS を書くなら、コンポーネント単位のレスポンシブ対応には**コンテナクエリ**をおすすめします。現在は Baseline です（Chrome 105+、Safari 16+、Firefox 110+）：

```css
.card {
  container-type: inline-size;
}

@container (min-width: 30em) {
  .card { padding: 2rem; }
}
```

ページ単位のレスポンシブ対応で多くのチームが使う標準のブレークポイントは、`48em`（約 768 px、タブレット縦向き）、`64em`（約 1024 px、ノート PC）、`80em`（約 1280 px、デスクトップ）です。Skeletonic の 38 段階は、これらすべてとその間の隙間もカバーします。

<hr class="hr-text" data-content="範囲">

## 全範囲

最小のしきい値は `13.75em`（220 px：フィーチャーフォン、スマートウォッチの詳細表示）、最大は `480em`（7680 px：8K プロジェクションや大型看板ディスプレイ）です。その間のどんな現実的なビューポートサイズにも、対応する段階が少なくとも 1 つあります。

正確な段階を確認したい場合、それは [`src/stylus/layout/media-queries.styl`](https://github.com/sebastienrousseau/skeletonic-stylus/blob/main/src/stylus/layout/media-queries.styl) の 1 つの `for` ループから生成されています。

[コンテナクエリ入門（MDN）↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) · [カスケードレイヤー →](/ja/cascade-layers/) · [コンポーネントを見る →](/ja/konponentsu/)
