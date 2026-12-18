---
title: "ライブ HTML サンプル付き CSS コンポーネント | Skeletonic"
description: "Skeletonic CSS のボタン、フォーム、カード、アラート、ダイアログ、レスポンシブグリッドを試せます。ライブプレビューを見て、オプションの UI バンドル用の HTML をコピーできます。"
layout: page
permalink: https://skeletonic.com/ja/konponentsu/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic コンポーネント、ボタン、カード、フォーム、アラート、バッジ、ヘッダー、ナビゲーションバー、css のみのハンバーガーメニュー"
language: ja
translation_key: "/components/"
name: "Skeletonic"
logo: "/images/logo.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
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
nav_4_label: "テンプレート"
nav_4_url: "/templates/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "概要"
foot_a_1_label: "このプロジェクトについて"
foot_a_1_url: "/ja/gaiyo/"
foot_a_2_label: "SSG で作成"
foot_a_2_url: "/made-with-ssg/index.html"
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
headline: "CSS コンポーネント"
lead: "各コンポーネントを試して、HTML をコピーしてください。"
---

<div class="component-guide">

<div class="component-rail"><nav aria-label="コンポーネントの例">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">ボタンとバッジ</a>
<ul>
<li><a href="#buttons">ボタン</a></li>
<li><a href="#button-shapes">ボタンの形</a></li>
<li><a href="#button-groups">ボタングループ</a></li>
<li><a href="#badges">バッジ</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">フォーム</a>
<ul>
<li><a href="#form-fields">フォームフィールド</a></li>
<li><a href="#status-inputs">検証状態</a></li>
<li><a href="#fieldsets">フィールドセット</a></li>
<li><a href="#toggles">スイッチ</a></li>
<li><a href="#checkboxes">チェックボックス</a></li>
<li><a href="#radios">ラジオボタン</a></li>
<li><a href="#range">範囲入力</a></li>
<li><a href="#file-upload">ファイル入力</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">フィードバック</a>
<ul>
<li><a href="#alerts">アラート</a></li>
<li><a href="#loaders">ローダー</a></li>
<li><a href="#progress">進捗</a></li>
<li><a href="#meter">メーター</a></li>
<li><a href="#skeleton">読み込み中のプレースホルダー</a></li>
<li><a href="#empty">空の状態</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">カードとテーブル</a>
<ul>
<li><a href="#cards">カード</a></li>
<li><a href="#tables">テーブル</a></li>
<li><a href="#summary-list">サマリーリスト</a></li>
<li><a href="#avatar">アバター</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">コンテンツ</a>
<ul>
<li><a href="#code-blocks">コードとキーボードショートカット</a></li>
<li><a href="#lists">リスト</a></li>
<li><a href="#dividers">区切り線</a></li>
<li><a href="#link-effects">リンクエフェクト</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">レイアウトとメディア</a>
<ul>
<li><a href="#grid">グリッド</a></li>
<li><a href="#header">レスポンシブヘッダー</a></li>
<li><a href="#avatars">メディアフレーム</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">ナビゲーション</a>
<ul>
<li><a href="#breadcrumb">パンくずリスト</a></li>
<li><a href="#steps">ステップ</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">オーバーレイと開閉</a>
<ul>
<li><a href="#accordions">アコーディオン</a></li>
<li><a href="#dropdowns">ドロップダウン</a></li>
<li><a href="#modals">ダイアログ</a></li>
<li><a href="#tooltips">ツールチップ</a></li>
</ul>
</div>
</nav></div>

<div class="component-toolbar">
<details class="component-index">
<summary>コンポーネント一覧</summary>
<nav aria-label="コンポーネントの例">
<div class="component-nav-group">
<a class="component-nav-category" href="#inputs">ボタンとバッジ</a>
<ul>
<li><a href="#buttons">ボタン</a></li>
<li><a href="#button-shapes">ボタンの形</a></li>
<li><a href="#button-groups">ボタングループ</a></li>
<li><a href="#badges">バッジ</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#forms">フォーム</a>
<ul>
<li><a href="#form-fields">フォームフィールド</a></li>
<li><a href="#status-inputs">検証状態</a></li>
<li><a href="#fieldsets">フィールドセット</a></li>
<li><a href="#toggles">スイッチ</a></li>
<li><a href="#checkboxes">チェックボックス</a></li>
<li><a href="#radios">ラジオボタン</a></li>
<li><a href="#range">範囲入力</a></li>
<li><a href="#file-upload">ファイル入力</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#feedback">フィードバック</a>
<ul>
<li><a href="#alerts">アラート</a></li>
<li><a href="#loaders">ローダー</a></li>
<li><a href="#progress">進捗</a></li>
<li><a href="#meter">メーター</a></li>
<li><a href="#skeleton">読み込み中のプレースホルダー</a></li>
<li><a href="#empty">空の状態</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#surface">カードとテーブル</a>
<ul>
<li><a href="#cards">カード</a></li>
<li><a href="#tables">テーブル</a></li>
<li><a href="#summary-list">サマリーリスト</a></li>
<li><a href="#avatar">アバター</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#typography">コンテンツ</a>
<ul>
<li><a href="#code-blocks">コードとキーボードショートカット</a></li>
<li><a href="#lists">リスト</a></li>
<li><a href="#dividers">区切り線</a></li>
<li><a href="#link-effects">リンクエフェクト</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#layout">レイアウトとメディア</a>
<ul>
<li><a href="#grid">グリッド</a></li>
<li><a href="#header">レスポンシブヘッダー</a></li>
<li><a href="#avatars">メディアフレーム</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#navigation">ナビゲーション</a>
<ul>
<li><a href="#breadcrumb">パンくずリスト</a></li>
<li><a href="#steps">ステップ</a></li>
</ul>
</div>
<div class="component-nav-group">
<a class="component-nav-category" href="#overlays">オーバーレイと開閉</a>
<ul>
<li><a href="#accordions">アコーディオン</a></li>
<li><a href="#dropdowns">ドロップダウン</a></li>
<li><a href="#modals">ダイアログ</a></li>
<li><a href="#tooltips">ツールチップ</a></li>
</ul>
</div>
</nav>
</details>
<a href="https://docs.skeletonic.com/components/">完全なリファレンス</a>
</div>

<div class="component-content">

<section class="component-category" aria-labelledby="inputs">

<header class="component-category-header">
<h2 id="inputs">ボタンとバッジ</h2>
<p>アクションとステータスのラベル。</p>
</header>

<article class="component-entry" aria-labelledby="buttons">

<h3 id="buttons">ボタン</h3>
<p class="component-description">主要なアクションには塗りつぶしのボタンを使い、控えめなアクションにはアウトラインを使います。</p>

<div class="component-preview">
<section aria-labelledby="buttons">
<p>
  <button type="button" class="button primary">プライマリ</button>
  <button type="button" class="button secondary">セカンダリ</button>
  <button type="button" class="button tertiary">ターシャリ</button>
</p>
</section>
<p class="button-variants">
  <button type="button" class="button primary-outline">プライマリ（アウトライン）</button>
  <button type="button" class="button secondary-outline">セカンダリ（アウトライン）</button>
</p>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;button type="button" class="button primary"&gt;Primary&lt;/button&gt;&#10;&lt;button type="button" class="button secondary"&gt;Secondary&lt;/button&gt;&#10;&lt;button type="button" class="button tertiary"&gt;Tertiary&lt;/button&gt;&#10;&#10;&lt;button type="button" class="button primary-outline"&gt;Primary outline&lt;/button&gt;&#10;&lt;button type="button" class="button secondary-outline"&gt;Secondary outline&lt;/button&gt;</code></pre>
</details>

<p class="component-note">アクションには <code>&lt;button&gt;</code>、移動先には <code>&lt;a href&gt;</code> を使います。</p>

</article>

<article class="component-entry" aria-labelledby="button-shapes">

<h3 id="button-shapes">ボタンの形</h3>
<p class="component-description">ラベルやアイコンに合う形を選びます。アイコンだけのボタンにはアクセシブルな名前を付けてください。</p>

<div class="component-preview">
<section aria-labelledby="button-shapes">
<p>
  <button type="button" class="btn">四角</button>
  <button type="button" class="btn btn-round" aria-label="丸いボタン">●</button>
  <button type="button" class="btn btn-oval">楕円</button>
  <button type="button" class="btn btn-outline">アウトライン</button>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;button type="button" class="btn"&gt;Square&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-round" aria-label="Round button"&gt;●&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-oval"&gt;Oval&lt;/button&gt;&#10;&lt;button type="button" class="btn btn-outline"&gt;Outline&lt;/button&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="button-groups">

<h3 id="button-groups">ボタングループ</h3>
<p class="component-description">関連するアクションはまとめて配置します。アクションで行全体を埋めたいときは block クラスを追加します。</p>

<div class="component-preview">
<section aria-labelledby="button-groups">
<div class="button-group">
  <a href="#button-groups" class="button primary">保存</a>
  <a href="#button-groups" class="button secondary">下書きとして保存</a>
  <a href="#button-groups" class="button warning">破棄</a>
</div>
<p class="demo-spaced">
  <a href="#button-groups" class="button primary block">全幅のコールトゥアクション</a>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="button-group"&gt;&#10;  &lt;a href="#button-groups" class="button primary"&gt;Save&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button secondary"&gt;Save as draft&lt;/a&gt;&#10;  &lt;a href="#button-groups" class="button warning"&gt;Discard&lt;/a&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;a href="#button-groups" class="button primary block"&gt;Full-width call to action&lt;/a&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="badges">

<h3 id="badges">バッジ</h3>
<p class="component-description">短いラベルでステータスやカテゴリを示します。</p>

<div class="component-preview">
<section aria-labelledby="badges">
<p>
  <span class="badge">デフォルト</span>
  <span class="badge primary">プライマリ</span>
  <span class="badge success">成功</span>
  <span class="badge warning">警告</span>
  <span class="badge danger">危険</span>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;span class="badge"&gt;Default&lt;/span&gt;&#10;&lt;span class="badge primary"&gt;Primary&lt;/span&gt;&#10;&lt;span class="badge success"&gt;Success&lt;/span&gt;&#10;&lt;span class="badge warning"&gt;Warning&lt;/span&gt;&#10;&lt;span class="badge danger"&gt;Danger&lt;/span&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="forms">

<header class="component-category-header">
<h2 id="forms">フォーム</h2>
<p>フィールド、ラベル、入力の状態。</p>
</header>

<article class="component-entry" aria-labelledby="form-fields">

<h3 id="form-fields">フォームフィールド</h3>
<p class="component-description">各フィールドの上に見えるラベルを置き、コントロールの端をそろえます。</p>

<div class="component-preview">
<div class="form-preview">
  <div class="form-preview-fields">
    <div>
      <label for="demo-name">名前</label>
      <input id="demo-name" type="text" placeholder="Alex Morgan" autocomplete="name">
    </div>
    <div>
      <label for="demo-email">メールアドレス</label>
      <input id="demo-email" type="email" placeholder="alex@example.com" autocomplete="email">
    </div>
    <div>
      <label for="demo-msg">メッセージ</label>
      <textarea id="demo-msg" rows="3" placeholder="どのようなご用件ですか？"></textarea>
    </div>
    <button type="button" class="form-preview-send" popovertarget="form-preview-note">プレビューを送信</button>
  </div>
  <div id="form-preview-note" class="form-preview-note" popover>
    <p>これはデモです。メッセージは送信されていません。</p>
    <button type="button" popovertarget="form-preview-note" popovertargetaction="hide">閉じる</button>
  </div>
</div>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;form&gt;&#10;  &lt;p&gt;* Required&lt;/p&gt;&#10;  &lt;label&gt;Name *&#10;    &lt;input name="name"&#10;      required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Email *&#10;    &lt;input type="email"&#10;      name="email" required&gt;&#10;  &lt;/label&gt;&#10;  &lt;label&gt;Message&#10;    &lt;textarea name="message"&#10;      rows="3"&gt;&lt;/textarea&gt;&#10;  &lt;/label&gt;&#10;  &lt;button&gt;Send&lt;/button&gt;&#10;&lt;/form&gt;</code></pre>
</details>

<p class="component-note">必須項目のマークの意味を説明し、検証エラーはテキストで伝えてください。</p>

</article>

<article class="component-entry" aria-labelledby="status-inputs">

<h3 id="status-inputs">検証状態</h3>
<p class="component-description">フィールドの色と、その状態を説明するメッセージを組み合わせます。</p>

<div class="component-preview">
<section aria-labelledby="status-inputs">
<div class="status-examples" role="group" aria-label="状態付き入力のデモ">
  <div><label for="status-primary">プライマリ</label><input id="status-primary" type="text" class="input-primary" placeholder="注文番号"></div>
  <div><label for="status-success">保存済み</label><input id="status-success" type="text" class="input-success" value="Alex Morgan"></div>
  <div><label for="status-warning">確認してください</label><input id="status-warning" type="text" class="input-warning" placeholder="郵便番号"></div>
  <div><label for="status-error">無効なメールアドレス</label><input id="status-error" type="email" class="input-error" aria-invalid="true" value="not-an-email"></div>
  <div><label for="status-info">任意</label><input id="status-info" type="text" class="input-info" placeholder="会社名"></div>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;input type="text"  class="input-primary"   placeholder="Primary"&gt;&#10;&lt;input type="text"  class="input-success"   placeholder="Saved"&gt;&#10;&lt;input type="text"  class="input-warning"   placeholder="Check this"&gt;&#10;&lt;input type="email" class="input-error"     value="not-an-email"&gt;&#10;&lt;input type="text"  class="input-info"      placeholder="FYI"&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="fieldsets">

<h3 id="fieldsets">フィールドセット</h3>
<p class="component-description">関連するコントロールを fieldset で囲み、グループに legend を付けます。</p>

<div class="component-preview">
<section aria-labelledby="fieldsets">
<fieldset>
  <legend>通知設定</legend>
  <p>
    <input id="demo-email-pref" type="checkbox" checked>
    <label for="demo-email-pref">メールダイジェスト</label>
  </p>
  <p>
    <input id="demo-sms-pref" type="checkbox">
    <label for="demo-sms-pref">SMS 通知</label>
  </p>
</fieldset>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Notification preferences&lt;/legend&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="email-pref" type="checkbox" checked&gt;&#10;    &lt;label for="email-pref"&gt;Email digest&lt;/label&gt;&#10;  &lt;/p&gt;&#10;  &lt;p&gt;&#10;    &lt;input id="sms-pref" type="checkbox"&gt;&#10;    &lt;label for="sms-pref"&gt;SMS alerts&lt;/label&gt;&#10;  &lt;/p&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="toggles">

<h3 id="toggles">スイッチ</h3>
<p class="component-description">設定がオンかオフのどちらかになる場合はスイッチを使います。</p>

<div class="component-preview">
<section aria-labelledby="toggles">
<p>
  <label class="demo-toggle-label" for="updates-demo">
    <input id="updates-demo" type="checkbox" role="switch" class="toggle" checked>
    <span>自動アップデートを有効にする</span>
  </label>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;label class="demo-toggle-label" for="updates-demo"&gt;&#10;  &lt;input id="updates-demo" type="checkbox" role="switch" class="toggle" checked&gt;&#10;  &lt;span&gt;Enable Automatic Updates&lt;/span&gt;&#10;&lt;/label&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="checkboxes">

<h3 id="checkboxes">チェックボックス</h3>
<p class="component-description">必要なだけ選択肢を選べるようにします。関連する選択肢は 1 つの legend の下にまとめます。</p>

<div class="component-preview">
<fieldset>
  <legend>リリースのお知らせ</legend>
  <label><input type="checkbox" name="updates" value="features" checked> 新機能</label>
  <label><input type="checkbox" name="updates" value="maintenance"> メンテナンスのお知らせ</label>
</fieldset>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Release updates&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="features" checked&gt; New features&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="checkbox" name="updates" value="maintenance"&gt; Maintenance notices&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="radios">

<h3 id="radios">ラジオボタン</h3>
<p class="component-description">短いリストから 1 つを選ぶときはラジオボタンを使います。</p>

<div class="component-preview">
<fieldset>
  <legend>配信方法</legend>
  <label><input type="radio" name="delivery" value="email" checked> メール</label>
  <label><input type="radio" name="delivery" value="workspace"> ワークスペースの受信トレイ</label>
</fieldset>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;fieldset&gt;&#10;  &lt;legend&gt;Delivery method&lt;/legend&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="email" checked&gt; Email&lt;/label&gt;&#10;  &lt;label&gt;&lt;input type="radio" name="delivery" value="workspace"&gt; Workspace inbox&lt;/label&gt;&#10;&lt;/fieldset&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="range">

<h3 id="range">範囲入力</h3>
<p class="component-description">見える範囲の中からおおよその値を選べるようにします。</p>

<div class="component-preview">
<label for="preview-range">プレビューのズーム</label>
<input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100">
<p>50%〜150%</p>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;label for="preview-range"&gt;Preview zoom&lt;/label&gt;&#10;&lt;input class="slider" id="preview-range" type="range" min="50" max="150" step="10" value="100"&gt;&#10;&lt;p&gt;50% to 150%&lt;/p&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="file-upload">

<h3 id="file-upload">ファイル入力</h3>
<p class="component-description">ネイティブのファイル選択の横に、受け付ける形式を表示します。</p>

<div class="component-preview">
<label for="document-file">プロジェクト概要</label>
<p id="document-formats">PDF ファイルのみ。</p>
<input class="file-upload" type="file" id="document-file"
  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats">
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;label for="document-file"&gt;Project brief&lt;/label&gt;&#10;&lt;p id="document-formats"&gt;PDF files only.&lt;/p&gt;&#10;&lt;input class="file-upload" type="file" id="document-file"&#10;  name="brief" accept=".pdf,application/pdf" aria-describedby="document-formats"&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="feedback">

<header class="component-category-header">
<h2 id="feedback">フィードバック</h2>
<p>メッセージと読み込み状態。</p>
</header>

<article class="component-entry" aria-labelledby="alerts">

<h3 id="alerts">アラート</h3>
<p class="component-description">結果を確認し、問題を知らせ、注意すべき点を説明します。</p>

<div class="component-preview">
<section aria-labelledby="alerts">
<div class="alert alert-primary" role="alert">
<strong>お知らせ。</strong> これはプライマリのアラートです。
</div>

<div class="alert alert-success" role="status">
<strong>保存しました。</strong> 変更は保持されています。
</div>

<div class="alert alert-warning" role="alert">
<strong>注意。</strong> この操作は共有の状態に影響します。
</div>

<div class="alert alert-error" role="alert">
<strong>エラー。</strong> フォームを保存できませんでした。
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="alert alert-primary" role="alert"&gt;&#10;  &lt;strong&gt;Heads up.&lt;/strong&gt; This is a primary alert.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-success" role="status"&gt;&#10;  &lt;strong&gt;Saved.&lt;/strong&gt; Your changes are persisted.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-warning" role="alert"&gt;&#10;  &lt;strong&gt;Careful.&lt;/strong&gt; This action affects shared state.&#10;&lt;/div&gt;&#10;&lt;div class="alert alert-error" role="alert"&gt;&#10;  &lt;strong&gt;Error.&lt;/strong&gt; Could not save the form.&#10;&lt;/div&gt;</code></pre>
</details>

<p class="component-note">通常のお知らせには <code>role=status</code> を使い、<code>role=alert</code> はすぐに対応が必要な問題のために取っておきます。</p>

</article>

<article class="component-entry" aria-labelledby="loaders">

<h3 id="loaders">ローダー</h3>
<p class="component-description">処理中は読み込みインジケーターを表示し、支援技術が識別できるようラベルを付けます。</p>

<div class="component-preview">
<section aria-labelledby="loaders">
<p class="demo-controls-row">
  <span class="loader loader-sm" role="status" aria-label="読み込み中（小）"></span>
  <span class="loader" role="status" aria-label="読み込み中（標準）"></span>
  <span class="loader loader-lg" role="status" aria-label="読み込み中（大）"></span>
</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;span class="loader loader-sm" role="status" aria-label="Loading small"&gt;&lt;/span&gt;&#10;&lt;span class="loader" role="status" aria-label="Loading default"&gt;&lt;/span&gt;&#10;&lt;span class="loader loader-lg" role="status" aria-label="Loading large"&gt;&lt;/span&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="progress">

<h3 id="progress">進捗</h3>
<p class="component-description">作業がどこまで完了したかを示し、値をテキストでも示します。</p>

<div class="component-preview">
<label for="import-progress">連絡先をインポート中：10 件中 7 件</label>
<progress class="progress" id="import-progress" value="7" max="10">70%</progress>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;label for="import-progress"&gt;Importing contacts: 7 of 10&lt;/label&gt;&#10;&lt;progress class="progress" id="import-progress" value="7" max="10"&gt;70%&lt;/progress&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="meter">

<h3 id="meter">メーター</h3>
<p class="component-description">既知の容量のうち、どれだけ使用しているかを示します。</p>

<div class="component-preview">
<label for="storage-meter">使用中のストレージ：100 GB 中 42 GB</label>
<meter class="meter" id="storage-meter" min="0" max="100"
  low="70" high="90" optimum="0" value="42">42 GB</meter>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;label for="storage-meter"&gt;Storage used: 42 of 100 GB&lt;/label&gt;&#10;&lt;meter class="meter" id="storage-meter" min="0" max="100"&#10;  low="70" high="90" optimum="0" value="42"&gt;42 GB&lt;/meter&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="skeleton">

<h3 id="skeleton">読み込み中のプレースホルダー</h3>
<p class="component-description">結果が占める場所をあらかじめ確保し、読み込み中もページが揺れないようにします。</p>

<div class="component-preview">
<div role="status">
  <p>プロジェクトの詳細を読み込み中</p>
  <div class="skeleton skeleton-title" aria-hidden="true"></div>
  <div class="skeleton skeleton-text" aria-hidden="true"></div>
</div>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div role="status"&gt;&#10;  &lt;p&gt;Loading project details&lt;/p&gt;&#10;  &lt;div class="skeleton skeleton-title" aria-hidden="true"&gt;&lt;/div&gt;&#10;  &lt;div class="skeleton skeleton-text" aria-hidden="true"&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="empty">

<h3 id="empty">空の状態</h3>
<p class="component-description">結果が空であることを説明し、次に取るべき行動をはっきり示します。</p>

<div class="component-preview">
<div class="empty empty-state">
  <p class="empty-title">保存したプロジェクトはありません</p>
  <p class="empty-description">プロジェクトを保存すると、あとでここから見つけられます。</p>
  <div class="empty-actions"><a class="button secondary" href="/examples/">サンプルを見る</a></div>
</div>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="empty empty-state"&gt;&#10;  &lt;p class="empty-title"&gt;No saved projects&lt;/p&gt;&#10;  &lt;p class="empty-description"&gt;Save a project to find it here later.&lt;/p&gt;&#10;  &lt;div class="empty-actions"&gt;&lt;a class="button secondary" href="/examples/"&gt;Browse examples&lt;/a&gt;&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="surface">

<header class="component-category-header">
<h2 id="surface">カードとテーブル</h2>
<p>コンテンツをまとめ、値を比較します。</p>
</header>

<article class="component-entry" aria-labelledby="cards">

<h3 id="cards">カード</h3>
<p class="component-description">見出し、その補足文、関連するアクションをカードでまとめます。</p>

<div class="component-preview">
<section class="row" aria-labelledby="cards">
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">軽量</h3>
      <p>Skeletonic Starter は gzip で 1 kB 未満です。</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">アクセシブル</h3>
      <p>見えるフォーカスと動きの軽減に対応。</p>
    </div>
  </article>
  <article class="card flex-1">
    <div class="card-content">
      <h3 class="card-title">モジュール式</h3>
      <p>カスケードレイヤーで構成され、上書きが簡単。</p>
    </div>
  </article>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;section class="row"&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Lightweight&lt;/h3&gt;&#10;      &lt;p&gt;Skeletonic Starter is under 1 kB gzipped.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Accessible&lt;/h3&gt;&#10;      &lt;p&gt;Visible focus and reduced-motion support.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;  &lt;article class="card flex-1"&gt;&#10;    &lt;div class="card-content"&gt;&#10;      &lt;h3 class="card-title"&gt;Modular&lt;/h3&gt;&#10;      &lt;p&gt;Cascade-layered for easy overrides.&lt;/p&gt;&#10;    &lt;/div&gt;&#10;  &lt;/article&gt;&#10;&lt;/section&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="tables">

<h3 id="tables">テーブル</h3>
<p class="component-description">列見出しを付けて、行をまたいで同じ値を比較できるようにします。</p>

<div class="component-preview">
<section aria-labelledby="tables">
<table>
  <caption>担当者別のプロジェクト状況</caption>
  <thead><tr><th scope="col">プロジェクト</th><th scope="col">状況</th><th scope="col">担当者</th></tr></thead>
  <tbody>
    <tr><th scope="row">実践ガイド</th><td>完了</td><td>Marin</td></tr>
    <tr><th scope="row">リリースノート</th><td>レビュー中</td><td>Sam</td></tr>
    <tr><th scope="row">API リファレンス</th><td>下書き</td><td>Ari</td></tr>
  </tbody>
</table>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;table&gt;&#10;  &lt;caption&gt;Project status by owner&lt;/caption&gt;&#10;  &lt;thead&gt;&lt;tr&gt;&lt;th scope="col"&gt;Project&lt;/th&gt;&lt;th scope="col"&gt;Status&lt;/th&gt;&lt;th scope="col"&gt;Owner&lt;/th&gt;&lt;/tr&gt;&lt;/thead&gt;&#10;  &lt;tbody&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Field guide&lt;/th&gt;&lt;td&gt;Ready&lt;/td&gt;&lt;td&gt;Marin&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;Release notes&lt;/th&gt;&lt;td&gt;In review&lt;/td&gt;&lt;td&gt;Sam&lt;/td&gt;&lt;/tr&gt;&#10;    &lt;tr&gt;&lt;th scope="row"&gt;API reference&lt;/th&gt;&lt;td&gt;Draft&lt;/td&gt;&lt;td&gt;Ari&lt;/td&gt;&lt;/tr&gt;&#10;  &lt;/tbody&gt;&#10;&lt;/table&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="summary-list">

<h3 id="summary-list">サマリーリスト</h3>
<p class="component-description">確認画面、領収書、設定パネルでラベルと値を対にして表示します。</p>

<div class="component-preview">
<dl class="summary-list">
  <div><dt>受取人</dt><dd>Sam Taylor</dd></div>
  <div><dt>配送</dt><dd>木曜日 10 時〜12 時</dd></div>
  <div><dt>指示</dt><dd>受付に預ける</dd></div>
</dl>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;dl class="summary-list"&gt;&#10;  &lt;div&gt;&lt;dt&gt;Recipient&lt;/dt&gt;&lt;dd&gt;Sam Taylor&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Delivery&lt;/dt&gt;&lt;dd&gt;Thursday, 10 am to noon&lt;/dd&gt;&lt;/div&gt;&#10;  &lt;div&gt;&lt;dt&gt;Instructions&lt;/dt&gt;&lt;dd&gt;Leave at reception&lt;/dd&gt;&lt;/div&gt;&#10;&lt;/dl&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatar">

<h3 id="avatar">アバター</h3>
<p class="component-description">プロフィールに写真がないときはイニシャルを表示し、その人の名前を近くに表示しておきます。</p>

<div class="component-preview">
<div class="flex flex-middle gap-md">
  <span class="avatar rounded" aria-hidden="true"><span class="avatar-fallback">MT</span></span>
  <span><strong>Marin Taylor</strong><br>デザインリード</span>
</div>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="flex flex-middle gap-md"&gt;&#10;  &lt;span class="avatar rounded" aria-hidden="true"&gt;&lt;span class="avatar-fallback"&gt;MT&lt;/span&gt;&lt;/span&gt;&#10;  &lt;span&gt;&lt;strong&gt;Marin Taylor&lt;/strong&gt;&lt;br&gt;Design lead&lt;/span&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="typography">

<header class="component-category-header">
<h2 id="typography">コンテンツ</h2>
<p>コード、リスト、リンク、区切り線。</p>
</header>

<article class="component-entry" aria-labelledby="code-blocks">

<h3 id="code-blocks">コードとキーボードショートカット</h3>
<p class="component-description">技術的な出力は code、キーボードショートカットは kbd でスタイルを付けます。</p>

<div class="component-preview">
<section aria-labelledby="code-blocks">
<p><code class="primary">npm install @sebastienrousseau/skeletonic-stylus</code></p>
<p><code class="success">Build complete</code></p>
<p><code class="warning">This option will be removed in the next release</code></p>
<p><code class="error">Could not save the changes</code></p>
<p><code class="info">use --gr-h1 to override the heading scale</code></p>
</section>
<section>
<p><kbd>Ctrl</kbd>+<kbd>K</kbd> を押すと検索に移動します。</p>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;code class="primary"&gt;npm install @sebastienrousseau/skeletonic-stylus&lt;/code&gt;&#10;&lt;code class="success"&gt;Build complete&lt;/code&gt;&#10;&lt;code class="warning"&gt;This option will be removed in the next release&lt;/code&gt;&#10;&lt;code class="error"&gt;Could not save the changes&lt;/code&gt;&#10;&lt;code class="info"&gt;use `--gr-h1` to override the heading scale&lt;/code&gt;&#10;&#10;Press &lt;kbd&gt;Ctrl&lt;/kbd&gt;+&lt;kbd&gt;K&lt;/kbd&gt; to focus the search.</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="lists">

<h3 id="lists">リスト</h3>
<p class="component-description">関連する項目のマーカーを選びます。順序が重要なときは番号付きリストを使います。</p>

<div class="component-preview">
<section aria-labelledby="lists">
<ul class="square">
  <li>四角の行頭記号</li>
  <li>四角の行頭記号</li>
</ul>

<ul class="circle">
  <li>白丸の行頭記号</li>
  <li>白丸の行頭記号</li>
</ul>

<ul class="disc">
  <li>黒丸の行頭記号</li>
  <li>黒丸の行頭記号</li>
</ul>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;ul class="square"&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;  &lt;li&gt;Square bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="circle"&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;  &lt;li&gt;Circle bullets&lt;/li&gt;&#10;&lt;/ul&gt;&#10;&#10;&lt;ul class="disc"&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;  &lt;li&gt;Disc bullets&lt;/li&gt;&#10;&lt;/ul&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dividers">

<h3 id="dividers">区切り線</h3>
<p class="component-description">話題の切り替えを示したり、関連する項目を区切ったりします。境界に合った線を選びます。</p>

<div class="component-preview">
<section aria-labelledby="dividers">
<div class="divider-gallery">
  <figure><figcaption><strong>実線</strong><span>話題の切り替えを示します。</span></figcaption>
    <hr class="hr-solid"></figure>
  <figure><figcaption><strong>破線</strong><span>関連するグループを区切ります。</span></figcaption>
    <hr class="hr-dashed"></figure>
  <figure><figcaption><strong>点線</strong><span>密なリストに軽い区切りを入れます。</span></figcaption>
    <hr class="hr-dotted"></figure>
  <figure><figcaption><strong>二重線</strong><span>より強い境界を示します。</span></figcaption>
    <hr class="hr-doubled"></figure>
  <figure><figcaption><strong>角丸</strong><span>端が柔らかい太めの線です。</span></figcaption>
    <hr class="hr-rounded"></figure>
  <figure><figcaption><strong>ソフトフェード</strong><span>優先度の低いコンテンツを区切ります。</span></figcaption>
    <hr class="hr-blurred"></figure>
  <figure><figcaption><strong>短い線</strong><span>中央揃えのブロックの間に短い区切りを入れます。</span></figcaption>
    <hr class="hr-small"></figure>
  <figure><figcaption><strong>中央に円</strong><span>線の上に装飾の円を置きます。</span></figcaption>
    <hr class="hr-icon"></figure>
  <figure><figcaption><strong>ラベル付き</strong><span>次のセクションに名前を付けます。</span></figcaption>
    <hr class="hr-text" aria-label="詳細" data-content="詳細"></figure>
  <figure><figcaption><strong>縦線</strong><span>同じ行の項目を区切ります。</span></figcaption>
    <div class="divider-inline"><span>ラベル</span><hr class="hr-vertical" aria-orientation="vertical"><span>値</span></div></figure>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;hr class="hr-dashed"&gt;&#10;&lt;hr class="hr-text" aria-label="Details" data-content="Details"&gt;&#10;&lt;hr class="hr-vertical" aria-orientation="vertical"&gt;</code></pre>
</details>

<p class="component-note">読者がセクションへ移動する必要があるときは見出しを使います。ラベル付きの線は短い見出しを添えます。</p>

</article>

<article class="component-entry" aria-labelledby="link-effects">

<h3 id="link-effects">リンクエフェクト</h3>
<p class="component-description">リンクを見つけやすくする下線や括弧の表現を選びます。</p>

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
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;a href="#" class="link-1"&gt;Underline left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-2"&gt;Underline right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-3"&gt;Underline grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-4"&gt;Underline shrink to centre&lt;/a&gt;&#10;&lt;a href="#" class="link-5"&gt;Top + bottom, left → right&lt;/a&gt;&#10;&lt;a href="#" class="link-6"&gt;Top + bottom, right → left&lt;/a&gt;&#10;&lt;a href="#" class="link-7"&gt;Top + bottom, grow from centre&lt;/a&gt;&#10;&lt;a href="#" class="link-8"&gt;Top + bottom, opposite start&lt;/a&gt;&#10;&lt;a href="#" class="link-9"&gt;Underline going up&lt;/a&gt;&#10;&lt;a href="#" class="link-10"&gt;Underline going down&lt;/a&gt;&#10;&lt;a href="#" class="link-11"&gt;Expanding brackets&lt;/a&gt;&#10;&lt;a href="#" class="link-12"&gt;Shrinking brackets&lt;/a&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="layout">

<header class="component-category-header">
<h2 id="layout">レイアウトとメディア</h2>
<p>グリッド、ナビゲーション、レスポンシブ画像。</p>
</header>

<article class="component-entry" aria-labelledby="grid">

<h3 id="grid">グリッド</h3>
<p class="component-description">関連する項目を列に並べ、狭い画面では折り返して並び替えます。</p>

<div class="component-preview">
<section aria-labelledby="grid">
<div class="grid grid-cols-2 demo-grid">
  <div class="demo-cell">1/2</div>
  <div class="demo-cell demo-cell-alt">1/2</div>
</div>

<div class="grid grid-cols-3 demo-grid">
  <div class="demo-cell">1/3</div>
  <div class="demo-cell demo-cell-alt">1/3</div>
  <div class="demo-cell">1/3</div>
</div>

<div class="grid grid-cols-3">
  <div class="col-span-2 demo-cell">
  2/3（col-span-2）
  </div>
  <div class="demo-cell demo-cell-alt">1/3</div>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="grid grid-cols-2"&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;  &lt;div&gt;Half&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;&#10;&#10;&lt;div class="grid grid-cols-3"&gt;&#10;  &lt;div class="col-span-2"&gt;Two thirds&lt;/div&gt;&#10;  &lt;div&gt;Third&lt;/div&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="header">

<h3 id="header">レスポンシブヘッダー</h3>
<p class="component-description">主要なリンクをまとめ、小さな画面ではメニューをコンパクトに配置します。</p>

<div class="component-preview">
<section aria-labelledby="header">
<header class="sk-header">
  <a class="sk-brand" href="#">ブランド</a>
  <input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="ナビゲーションの表示切り替え">
  <label class="sk-burger" for="sk-nav-toggle" aria-hidden="true">☰</label>
  <ul class="sk-menu">
    <li><a href="#">ホーム</a></li>
    <li><a href="#">ドキュメント</a></li>
    <li><a href="#">コンポーネント</a></li>
    <li><a href="#">概要</a></li>
  </ul>
</header>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&amp;lt;style&amp;gt;&#10;  /* Demo uses light-dark() so it adapts to colour-scheme. */&#10;  .sk-header{position:relative;display:flex;align-items:center;gap:1rem;padding:.75rem 1rem;border:1px solid var(--c-border);border-radius:.5rem;background:light-dark(#fff,#1a1a1a);color:light-dark(#1a1a1a,#f5f5f5);}&#10;  .sk-header .sk-brand{font-weight:600;color:light-dark(#0a0a0a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-toggle{position:absolute;left:-9999px;}&#10;  .sk-header .sk-burger{display:none;margin-left:auto;cursor:pointer;padding:.625rem .75rem;border:1px solid var(--c-border);border-radius:.375rem;font-size:1.125rem;line-height:1;min-width:2.75rem;min-height:2.75rem;color:inherit;background:transparent;}&#10;  .sk-header .sk-burger:focus-within,.sk-header .sk-toggle:focus-visible+.sk-burger{outline:2px solid hsl(210,100%,42%);outline-offset:2px;}&#10;  .sk-header .sk-menu{list-style:none;display:flex;gap:.25rem;margin:0 0 0 auto;padding:0;}&#10;  .sk-header .sk-menu a{display:inline-flex;align-items:center;min-height:2.75rem;padding:.5rem .875rem;border-radius:.375rem;color:light-dark(#1a1a1a,#f5f5f5) !important;text-decoration:none;}&#10;  .sk-header .sk-menu a:hover{background:light-dark(#f4f4f5,#262629);}&#10;  @media (max-width:640px){&#10;    .sk-header .sk-burger{display:inline-flex;align-items:center;justify-content:center;}&#10;    .sk-header .sk-menu{display:none;flex-direction:column;gap:0;position:absolute;top:calc(100% + .25rem);left:0;right:0;background:light-dark(#fff,#1a1a1a);border:1px solid var(--c-border);border-radius:.5rem;padding:.375rem;box-shadow:0 4px 24px rgba(0,0,0,.18);z-index:10;}&#10;    .sk-header .sk-menu a{padding:.75rem 1rem;border-bottom:1px solid var(--c-border);}&#10;    .sk-header .sk-menu li:last-child a{border-bottom:0;}&#10;    .sk-header .sk-toggle:checked ~ .sk-menu{display:flex;}&#10;  }&#10;&amp;lt;/style&amp;gt;&#10;&lt;header class="sk-header"&gt;&#10;  &lt;a class="sk-brand" href="#"&gt;Brand&lt;/a&gt;&#10;  &lt;input class="sk-toggle" id="sk-nav-toggle" type="checkbox" aria-label="Toggle navigation"&gt;&#10;  &lt;label class="sk-burger" for="sk-nav-toggle" aria-hidden="true"&gt;☰&lt;/label&gt;&#10;  &lt;ul class="sk-menu"&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Docs&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;Components&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="#"&gt;About&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/header&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="avatars">

<h3 id="avatars">メディアフレーム</h3>
<p class="component-description">画像の読み込み前に場所を確保します。黄金比のフレームは比率を保ち、画像全体を中央に配置します。</p>

<div class="component-preview">
<section aria-labelledby="avatars">
<div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain logo-frame">
  <img src="/images/logo.svg" alt="Skeletonic のロゴ" width="642" height="565" loading="lazy">
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;div class="aspect-ratio aspect-ratio-golden aspect-ratio-contain"&gt;&#10;  &lt;img src="/images/logo.svg" alt="Skeletonic logo" width="642" height="565" loading="lazy"&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="navigation">

<header class="component-category-header">
<h2 id="navigation">ナビゲーション</h2>
<p>現在地を把握し、次に何があるかを分かるようにします。</p>
</header>

<article class="component-entry" aria-labelledby="breadcrumb">

<h3 id="breadcrumb">パンくずリスト</h3>
<p class="component-description">親ページへ戻る道筋を示し、現在の位置を示します。</p>

<div class="component-preview">
<nav class="breadcrumb" aria-label="パンくずリストの例">
  <ol class="breadcrumb-list">
    <li class="breadcrumb-item"><a class="breadcrumb-link" href="/">ホーム</a></li>
    <li class="breadcrumb-separator" aria-hidden="true"></li>
    <li class="breadcrumb-item"><span class="breadcrumb-page" aria-current="page">コンポーネント</span></li>
  </ol>
</nav>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;nav class="breadcrumb" aria-label="Sample breadcrumb"&gt;&#10;  &lt;ol class="breadcrumb-list"&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;a class="breadcrumb-link" href="/"&gt;Home&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-separator" aria-hidden="true"&gt;&lt;/li&gt;&#10;    &lt;li class="breadcrumb-item"&gt;&lt;span class="breadcrumb-page" aria-current="page"&gt;Components&lt;/span&gt;&lt;/li&gt;&#10;  &lt;/ol&gt;&#10;&lt;/nav&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="steps">

<h3 id="steps">ステップ</h3>
<p class="component-description">複数の画面にまたがる手続きで、現在の段階を示します。</p>

<div class="component-preview">
<ol class="steps" role="list" aria-label="公開の手順">
  <li>下書き</li>
  <li aria-current="step">レビュー</li>
  <li>公開</li>
</ol>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;ol class="steps" role="list" aria-label="Publishing steps"&gt;&#10;  &lt;li&gt;Draft&lt;/li&gt;&#10;  &lt;li aria-current="step"&gt;Review&lt;/li&gt;&#10;  &lt;li&gt;Publish&lt;/li&gt;&#10;&lt;/ol&gt;</code></pre>
</details>

</article>

</section>

<section class="component-category" aria-labelledby="overlays">

<header class="component-category-header">
<h2 id="overlays">オーバーレイと開閉</h2>
<p>詳細を表示したり、コントロールのそばに置いたりします。</p>
</header>

<article class="component-entry" aria-labelledby="accordions">

<h3 id="accordions">アコーディオン</h3>
<p class="component-description">ページを離れずにセクションを開いて詳細を読めるようにします。</p>

<div class="component-preview">
<details class="accordion-disclosure">
  <summary>コアには何が含まれますか？</summary>
  <div class="content"><p>コアはタイポグラフィ、レイアウトユーティリティ、テーマトークンを提供します。</p></div>
</details>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;details class="accordion-disclosure"&gt;&#10;  &lt;summary&gt;What does the core include?&lt;/summary&gt;&#10;  &lt;div class="content"&gt;&lt;p&gt;The core provides type, layout utilities and theme tokens.&lt;/p&gt;&lt;/div&gt;&#10;&lt;/details&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="dropdowns">

<h3 id="dropdowns">ドロップダウン</h3>
<p class="component-description">1 つのボタンから関連する移動先を示します。Escape キーでメニューを閉じます。</p>

<div class="component-preview">
<section aria-labelledby="dropdowns">
<button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger">
  ドキュメントを見る
</button>
<div id="demoDropdown" popover class="dropdown">
  <ul>
    <li><a href="/ja/hajimeni/" class="dropdown-item">はじめに</a></li>
    <li><a href="/examples/" class="dropdown-item">サンプル</a></li>
    <li><a href="/ja/tokens/" class="dropdown-item">テーマトークン</a></li>
  </ul>
</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;button type="button" class="button primary" popovertarget="demoDropdown" id="demo-dropdown-trigger"&gt;&#10;  Browse documentation&#10;&lt;/button&gt;&#10;&lt;div id="demoDropdown" popover class="dropdown"&gt;&#10;  &lt;ul&gt;&#10;    &lt;li&gt;&lt;a href="/getting-started/" class="dropdown-item"&gt;Get started&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/examples/" class="dropdown-item"&gt;Examples&lt;/a&gt;&lt;/li&gt;&#10;    &lt;li&gt;&lt;a href="/tokens/" class="dropdown-item"&gt;Theme tokens&lt;/a&gt;&lt;/li&gt;&#10;  &lt;/ul&gt;&#10;&lt;/div&gt;</code></pre>
</details>

</article>

<article class="component-entry" aria-labelledby="modals">

<h3 id="modals">ダイアログ</h3>
<p class="component-description">読者が先に進む前に判断を求めます。ブラウザがフォーカスをモーダル内に保ちます。</p>

<div class="component-preview">
<section aria-labelledby="modals">
<dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle">
  <div class="modal-header">
    <h3 id="demoModalTitle">プレビューダイアログ</h3>
  </div>
  <p>「確認」または「キャンセル」を選ぶとこの例が閉じます。</p>
  <div class="modal-footer">
    <button type="button" class="button secondary" commandfor="demoModal" command="close">キャンセル</button>
    <button type="button" class="button primary" commandfor="demoModal" command="close">確認</button>
  </div>
</dialog>
<button type="button" class="button primary" commandfor="demoModal" command="show-modal">ダイアログを開く</button>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;dialog class="modal" id="demoModal" aria-labelledby="demoModalTitle"&gt;&#10;  &lt;div class="modal-header"&gt;&#10;    &lt;h3 id="demoModalTitle"&gt;Preview dialog&lt;/h3&gt;&#10;  &lt;/div&gt;&#10;  &lt;p&gt;Choose Confirm or Cancel to close this example.&lt;/p&gt;&#10;  &lt;div class="modal-footer"&gt;&#10;    &lt;button type="button" class="button secondary" commandfor="demoModal" command="close"&gt;Cancel&lt;/button&gt;&#10;    &lt;button type="button" class="button primary" commandfor="demoModal" command="close"&gt;Confirm&lt;/button&gt;&#10;  &lt;/div&gt;&#10;&lt;/dialog&gt;&#10;&#10;&lt;button type="button" class="button primary" commandfor="demoModal" command="show-modal"&gt;Open Dialog&lt;/button&gt;</code></pre>
</details>

<p class="component-note">ネイティブのダイアログは Escape キーで閉じ、開いた要素にフォーカスを戻します。</p>

</article>

<article class="component-entry" aria-labelledby="tooltips">

<h3 id="tooltips">ツールチップ</h3>
<p class="component-description">コントロールの横に短いヒントを表示します。この例はタップまたはキーボードで開きます。</p>

<div class="component-preview">
<section aria-labelledby="tooltips">
<button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger">
  キーボードのヒントを表示
</button>
<div id="demoTooltip" popover class="tooltip">Escape キーで閉じます。</div>
</section>
</div>

<details class="component-code">
<summary>HTML を表示</summary>
<div class="component-code-tools"><button type="button" class="component-copy" hidden>HTML をコピー</button><span role="status"></span></div>
<pre tabindex="0" role="region" aria-label="HTML の例"><code>&lt;button type="button" class="button secondary" popovertarget="demoTooltip" id="demo-tooltip-trigger"&gt;&#10;  Show keyboard hint&#10;&lt;/button&gt;&#10;&lt;div id="demoTooltip" popover class="tooltip"&gt;Press Escape to dismiss.&lt;/div&gt;</code></pre>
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
  "name": "Skeletonic CSS のコンポーネント",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "ボタン",
      "url": "https://skeletonic.com/ja/konponentsu/#buttons"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "ボタンの形",
      "url": "https://skeletonic.com/ja/konponentsu/#button-shapes"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "ボタングループ",
      "url": "https://skeletonic.com/ja/konponentsu/#button-groups"
    },
    {
      "@type": "ListItem",
      "position": 4,
      "name": "バッジ",
      "url": "https://skeletonic.com/ja/konponentsu/#badges"
    },
    {
      "@type": "ListItem",
      "position": 5,
      "name": "フォームフィールド",
      "url": "https://skeletonic.com/ja/konponentsu/#form-fields"
    },
    {
      "@type": "ListItem",
      "position": 6,
      "name": "検証状態",
      "url": "https://skeletonic.com/ja/konponentsu/#status-inputs"
    },
    {
      "@type": "ListItem",
      "position": 7,
      "name": "フィールドセット",
      "url": "https://skeletonic.com/ja/konponentsu/#fieldsets"
    },
    {
      "@type": "ListItem",
      "position": 8,
      "name": "スイッチ",
      "url": "https://skeletonic.com/ja/konponentsu/#toggles"
    },
    {
      "@type": "ListItem",
      "position": 9,
      "name": "チェックボックス",
      "url": "https://skeletonic.com/ja/konponentsu/#checkboxes"
    },
    {
      "@type": "ListItem",
      "position": 10,
      "name": "ラジオボタン",
      "url": "https://skeletonic.com/ja/konponentsu/#radios"
    },
    {
      "@type": "ListItem",
      "position": 11,
      "name": "範囲入力",
      "url": "https://skeletonic.com/ja/konponentsu/#range"
    },
    {
      "@type": "ListItem",
      "position": 12,
      "name": "ファイル入力",
      "url": "https://skeletonic.com/ja/konponentsu/#file-upload"
    },
    {
      "@type": "ListItem",
      "position": 13,
      "name": "アラート",
      "url": "https://skeletonic.com/ja/konponentsu/#alerts"
    },
    {
      "@type": "ListItem",
      "position": 14,
      "name": "ローダー",
      "url": "https://skeletonic.com/ja/konponentsu/#loaders"
    },
    {
      "@type": "ListItem",
      "position": 15,
      "name": "進捗",
      "url": "https://skeletonic.com/ja/konponentsu/#progress"
    },
    {
      "@type": "ListItem",
      "position": 16,
      "name": "メーター",
      "url": "https://skeletonic.com/ja/konponentsu/#meter"
    },
    {
      "@type": "ListItem",
      "position": 17,
      "name": "読み込み中のプレースホルダー",
      "url": "https://skeletonic.com/ja/konponentsu/#skeleton"
    },
    {
      "@type": "ListItem",
      "position": 18,
      "name": "空の状態",
      "url": "https://skeletonic.com/ja/konponentsu/#empty"
    },
    {
      "@type": "ListItem",
      "position": 19,
      "name": "カード",
      "url": "https://skeletonic.com/ja/konponentsu/#cards"
    },
    {
      "@type": "ListItem",
      "position": 20,
      "name": "テーブル",
      "url": "https://skeletonic.com/ja/konponentsu/#tables"
    },
    {
      "@type": "ListItem",
      "position": 21,
      "name": "サマリーリスト",
      "url": "https://skeletonic.com/ja/konponentsu/#summary-list"
    },
    {
      "@type": "ListItem",
      "position": 22,
      "name": "アバター",
      "url": "https://skeletonic.com/ja/konponentsu/#avatar"
    },
    {
      "@type": "ListItem",
      "position": 23,
      "name": "コードとキーボードショートカット",
      "url": "https://skeletonic.com/ja/konponentsu/#code-blocks"
    },
    {
      "@type": "ListItem",
      "position": 24,
      "name": "リスト",
      "url": "https://skeletonic.com/ja/konponentsu/#lists"
    },
    {
      "@type": "ListItem",
      "position": 25,
      "name": "区切り線",
      "url": "https://skeletonic.com/ja/konponentsu/#dividers"
    },
    {
      "@type": "ListItem",
      "position": 26,
      "name": "リンクエフェクト",
      "url": "https://skeletonic.com/ja/konponentsu/#link-effects"
    },
    {
      "@type": "ListItem",
      "position": 27,
      "name": "グリッド",
      "url": "https://skeletonic.com/ja/konponentsu/#grid"
    },
    {
      "@type": "ListItem",
      "position": 28,
      "name": "レスポンシブヘッダー",
      "url": "https://skeletonic.com/ja/konponentsu/#header"
    },
    {
      "@type": "ListItem",
      "position": 29,
      "name": "メディアフレーム",
      "url": "https://skeletonic.com/ja/konponentsu/#avatars"
    },
    {
      "@type": "ListItem",
      "position": 30,
      "name": "パンくずリスト",
      "url": "https://skeletonic.com/ja/konponentsu/#breadcrumb"
    },
    {
      "@type": "ListItem",
      "position": 31,
      "name": "ステップ",
      "url": "https://skeletonic.com/ja/konponentsu/#steps"
    },
    {
      "@type": "ListItem",
      "position": 32,
      "name": "アコーディオン",
      "url": "https://skeletonic.com/ja/konponentsu/#accordions"
    },
    {
      "@type": "ListItem",
      "position": 33,
      "name": "ドロップダウン",
      "url": "https://skeletonic.com/ja/konponentsu/#dropdowns"
    },
    {
      "@type": "ListItem",
      "position": 34,
      "name": "ダイアログ",
      "url": "https://skeletonic.com/ja/konponentsu/#modals"
    },
    {
      "@type": "ListItem",
      "position": 35,
      "name": "ツールチップ",
      "url": "https://skeletonic.com/ja/konponentsu/#tooltips"
    }
  ]
}
</script>
