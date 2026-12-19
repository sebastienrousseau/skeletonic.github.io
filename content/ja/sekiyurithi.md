---
title: "Skeletonic CSS のセキュリティとソフトウェアサプライチェーン"
description: "Skeletonic プロジェクトがビルドとリリースのプロセスをどう守り、ソフトウェア部品表を公開し、セキュリティ問題の報告にどう対応するかを説明します。リリースの検証と npm の provenance の確認方法も紹介します。"
layout: page
permalink: https://skeletonic.com/ja/sekiyurithi/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css セキュリティ、sbom、cyclonedx、npm provenance、openssf scorecard、サプライチェーン"
language: ja
schema_type: "TechArticle"
translation_key: "/security/"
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
headline: "Skeletonic セキュリティとリリースの運用"
---

Skeletonic リリースにはソースへのリンク、アセットのチェックサム、パッケージの provenance が含まれるため、インストールした CSS をそのビルドまでたどれます。

## リリースを検証する

[GitHub のリリースアーカイブ](https://github.com/sebastienrousseau/skeletonic-stylus/releases)には、アップロードしたパッケージの SHA-256 チェックサムが記載されています。npm の tarball には、`sbom.json` に CycloneDX のソフトウェア部品表（SBOM）も含まれています。

SBOM に記録されたパッケージのバージョンを確認するには、パッケージをインストールし、プロジェクトで次を実行します：

```sh
jq -r '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/sbom.json
```

## npm の provenance を確認する

npm パッケージは、[npm の provenance](https://docs.npmjs.com/generating-provenance-statements) によってソースとビルドに結び付けられています。

## 脆弱性を報告する

脆弱性は [GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new) で非公開で報告してください。影響を受けるパッケージのバージョンと、メンテナーが問題を再現して評価するための詳細を記載してください。報告方法、サポート対象のバージョン、対応時間は[ライブラリのセキュリティポリシー](https://github.com/sebastienrousseau/skeletonic-stylus/security/policy)に記載しています。
