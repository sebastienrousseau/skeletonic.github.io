---
title: "Skeletonic CSS へのコントリビュート | 開発者ガイド"
description: "Skeletonic CSS にプルリクエストを送る前に、バグの報告、変更の提案、ローカルでのパッケージのビルド、チェックの実行の方法を確認しましょう。コードの規約、プルリクエストの流れ、行動規範もあわせてまとめています。"
layout: page
permalink: https://skeletonic.com/ja/kouken/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "コントリビュート、オープンソース、プルリクエスト、issue、規約"
language: ja
schema_type: "TechArticle"
translation_key: "/contribute/"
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
headline: "Skeletonic CSS にコントリビュートする"
---

分かりやすい例、小さな修正、新しいコンポーネントが、Skeletonic をみんなにとってより良くします。再現できる issue から始めるか、下の手順でローカルで変更をビルドしてテストしてください。

<hr class="hr-text" data-content="クイックスタート">

## クイックスタート

```bash
# 1. Fork &amp; clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Install (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # full pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Conventions">

## 規約

- **ブランチ名：**`feat/short-thing`、`fix/short-thing`、`docs/short-thing`。
- **コミット：**[Conventional Commits](https://www.conventionalcommits.org)。すべてのコミットに署名します。
- **Stylus：**インデントは 4 スペース、セミコロンなし、マジックナンバーより `$variables` を優先し、すべての公開クラスはカスケードレイヤーに置きます。
- **アクセシビリティ：**新しいコンポーネントは WCAG 2.2 AA を満たすことを示せなければなりません。PR を作成する前に、ショーケースに対して `node scripts/a11y-test.mjs` を実行してください。
- **サイズの予算：**Skeletonic Starter は **gzip で 1 kB 未満**（1,000 バイト）、コアは **gzip で 3 KB 未満**を保つ必要があります。どちらかが予算を超えると CI がビルドを失敗させます。

<hr class="hr-text" data-content="Pull requests">

## プルリクエスト

1. 小さくない変更は、まず issue を作成してください。手戻りを防げます。
2. PR は焦点を絞り、1 つの PR につき 1 つの論理的な変更にしてください。
3. 「Unreleased」の下の `CHANGELOG.md` を更新してください。
4. レビューを依頼する前に CI がグリーンであることを確認してください。
5. デフォルトは squash マージで、コミットメッセージはマージ時に整えます。

<hr class="hr-text" data-content="行動規範">

## 行動規範

参加することで、[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/) を守ることに同意したものとします。親切に、辛抱強く、善意を前提にしましょう。

[issue を作成 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) · [PR を作成 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
