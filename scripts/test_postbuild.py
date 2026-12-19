# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for the post-build HTML steps: the language selector and the navigation."""

import contextlib
import importlib.util
import io
import json
import re
import runpy
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
CONTENT = SCRIPTS.parent / "content"


def load(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


switcher = load("locale-switcher")
nav = load("sync-primary-nav")
prune = load("prune-output")
enrich = load("enrich-jsonld")
indexnow = load("indexnow")
linker = load("link-components")
images = load("check-images")
hints = load("cdn-hints")
EVERY = frozenset(switcher.LANGUAGES)

PAGE = (
    '<html><head><title>T</title><link rel="alternate" href="https://skeletonic.com{path}" '
    'hreflang="{lang}" /></head><body><header><button class="theme-toggle" id="mode-toggle">'
    "</button></header></body></html>"
)


def page(content: Path, name: str, permalink: str, language: str, key: str = "") -> None:
    extra = f'translation_key: "{key}"\n' if key else ""
    path = content / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\ntitle: T\npermalink: https://skeletonic.com{permalink}\nlanguage: {language}\n{extra}---\nbody\n",
        encoding="utf-8",
    )


def render(site: Path, path: str, lang: str) -> Path:
    out = site / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(path=path, lang=lang), encoding="utf-8")
    return out


class LocaleSwitcherTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.site, self.content = root / "public", root / "content"
        page(self.content, "components", "/components/", "en-GB", "/components/")
        page(self.content, "fr/composants", "/fr/composants/", "fr", "/components/")
        page(self.content, "ja/404", "/ja/404/", "ja", "/404/")
        page(self.content, "examples", "/examples/", "en-GB")
        (self.content / "draft.md").write_text("---\ntitle: Draft\n---\nbody\n", encoding="utf-8")
        render(self.site, "/feed/", "en-GB")
        self.en = render(self.site, "/components/", "en-GB")
        self.fr = render(self.site, "/fr/composants/", "fr")
        self.examples = render(self.site, "/examples/", "en-GB")
        self.error = self.site / "404.html"
        self.error.write_text(PAGE.format(path="/404/", lang="en-GB"), encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_links_each_language_to_the_same_page(self) -> None:
        self.assertEqual(switcher.sync(self.site, self.content, EVERY), 4)
        html = self.fr.read_text(encoding="utf-8")
        self.assertIn('<a href="/components/" lang="en-GB">', html)
        self.assertIn('<a href="/fr/composants/" lang="fr" aria-current="true">', html)
        self.assertIn('<a href="/ja/" lang="ja">', html)
        self.assertIn('<summary aria-label="FR, Changer de langue">', html)
        self.assertLess(html.index('class="lang-switcher"'), html.index('class="theme-toggle"'))
        self.assertNotIn("<script", html)

    def test_lists_every_translation_in_the_head(self) -> None:
        switcher.sync(self.site, self.content, EVERY)
        html = self.en.read_text(encoding="utf-8")
        self.assertIn('href="https://skeletonic.com/fr/composants/" hreflang="fr"', html)
        self.assertIn('href="https://skeletonic.com/components/" hreflang="x-default"', html)
        self.assertEqual(html.count('hreflang="en-GB" />'), 1)

    def test_no_default_without_english(self) -> None:
        page(self.content, "de/nur", "/de/nur/", "de", "/nur/")
        german = render(self.site, "/de/nur/", "de")
        switcher.sync(self.site, self.content, EVERY)
        html = german.read_text(encoding="utf-8")
        self.assertIn('href="https://skeletonic.com/de/nur/" hreflang="de" />', html)
        self.assertNotIn("x-default", html)

    def test_untranslated_page_links_to_homepages(self) -> None:
        switcher.sync(self.site, self.content, EVERY)
        html = self.examples.read_text(encoding="utf-8")
        self.assertIn('<a href="/fr/" lang="fr">', html)
        self.assertNotIn('hreflang="fr" />', html)

    def test_error_page_keeps_its_head(self) -> None:
        switcher.sync(self.site, self.content, EVERY)
        html = self.error.read_text(encoding="utf-8")
        self.assertIn('class="lang-switcher"', html)
        self.assertIn('href="https://skeletonic.com/404/" hreflang="en-GB" />', html)
        self.assertNotIn("x-default", html)

    def test_unrendered_translation_is_not_linked(self) -> None:
        by_path, _ = switcher.translations(self.site, self.content)
        self.assertNotIn("/ja/404/", by_path)

    def test_running_twice_changes_nothing(self) -> None:
        switcher.sync(self.site, self.content, EVERY)
        first = self.fr.read_text(encoding="utf-8")
        switcher.sync(self.site, self.content, EVERY)
        self.assertEqual(self.fr.read_text(encoding="utf-8"), first)

    def test_page_without_theme_toggle_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            switcher.rewrite("<html></html>", "en", {}, EVERY)

    def test_main_reports_and_refuses_an_empty_site(self) -> None:
        with self.assertRaises(SystemExit):
            switcher.main(["locale-switcher.py", str(self.site / "missing")])

    def test_unknown_language_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            switcher.language_of("it")

    def test_unindexed_locales_leave_the_cluster(self) -> None:
        switcher.sync(self.site, self.content, frozenset({"en"}))
        english = self.en.read_text(encoding="utf-8")
        self.assertNotIn('hreflang="fr"', english)
        self.assertIn('hreflang="x-default"', english)
        french = self.fr.read_text(encoding="utf-8")
        self.assertNotIn("hreflang=", french)
        self.assertIn('<a href="/components/" lang="en-GB">', french)

    def test_policy_indexes_every_locale(self) -> None:
        self.assertEqual(switcher.indexed_locales(), frozenset({"en", "fr", "de", "es", "ja"}))


ROBOTS = '<meta name="robots" content="index, follow">'


class LocaleIndexingTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.site, self.policy = root / "public", root / "policy.json"
        self.policy.write_text('{"indexed": ["en", "fr"]}', encoding="utf-8")
        for path in ("", "fr", "de", "de/komponenten", "js"):
            (self.site / path).mkdir(parents=True, exist_ok=True)
        for path in ("index.html", "fr/index.html", "de/index.html", "de/komponenten/index.html"):
            (self.site / path).write_text(f"<head>{ROBOTS}</head>", encoding="utf-8")
        (self.site / "js" / "app.js").write_text("", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_only_unindexed_locale_directories_are_listed(self) -> None:
        self.assertEqual(prune.unindexed_locales(self.site, self.policy), ["de"])

    def test_unindexed_pages_become_noindex(self) -> None:
        self.assertEqual(prune.mark_locales_noindex(self.site, self.policy), 2)
        german = (self.site / "de/komponenten/index.html").read_text(encoding="utf-8")
        self.assertEqual(german, f"<head>{prune.NOINDEX}</head>")
        french = (self.site / "fr/index.html").read_text(encoding="utf-8")
        self.assertIn(ROBOTS, french)

    def test_policy_must_index_english(self) -> None:
        self.policy.write_text('{"indexed": ["fr"]}', encoding="utf-8")
        with self.assertRaises(SystemExit):
            prune.unindexed_locales(self.site, self.policy)


class PrimaryNavTest(unittest.TestCase):
    def test_sync_labels_localised_pages(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            for path in ("/getting-started/", "/components/", "/examples/", "/templates/",
                         "/fr/premiers-pas/", "/fr/composants/"):
                render(site, path, "en-GB")
            for out in (site / "components/index.html", site / "fr/composants/index.html"):
                out.write_text('<nav class="site-nav" id="navMenu"><a href="/">x</a></nav>', encoding="utf-8")
            self.assertEqual(nav.sync(site, CONTENT), 2)
            html = (site / "fr/composants/index.html").read_text(encoding="utf-8")
            self.assertIn('<a href="/fr/composants/" aria-current="page">Composants</a>', html)
            self.assertIn('<a href="/examples/" hreflang="en">Exemples</a>', html)
            english = (site / "components/index.html").read_text(encoding="utf-8")
            self.assertIn('<a href="/getting-started/">Get started</a>', english)
            error = site / "404.html"
            error.write_text('<nav id="navMenu"></nav>', encoding="utf-8")
            self.assertEqual(nav.sync(site, CONTENT), 3)
            self.assertEqual((site / "fr/composants/index.html").read_text(encoding="utf-8"), html)
            self.assertIn("Get started", error.read_text(encoding="utf-8"))

    def test_localised_labels_come_from_the_navigation_not_the_title(self) -> None:
        links = nav.localized_links(CONTENT)
        self.assertEqual(
            links["fr"],
            (
                ("/fr/premiers-pas/", "Premiers pas"),
                ("/fr/composants/", "Composants"),
                ("/examples/", "Exemples"),
                ("/templates/", "Modèles"),
            ),
        )
        for locale, entries in links.items():
            for _, label in entries:
                self.assertNotIn("|", label, locale)


class PrimaryNavErrorsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.content = Path(self.tmp.name)
        self.home = self.content / "xx" / "index.md"
        self.home.parent.mkdir()
        self.home.write_text('---\nnav_1_url: "/xx/"\nnav_1_label: "Start"\n---\n', encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def guide(self, name: str) -> None:
        (self.content / "xx" / name).write_text('---\n---\n<h3 id="buttons">', encoding="utf-8")

    def test_locale_without_guide_links_to_english_pages(self) -> None:
        links = nav.localized_links(self.content)["xx"]
        self.assertEqual(links, (("/xx/", "Start"), *nav.ENGLISH[1:]))

    def test_two_guides_are_an_error(self) -> None:
        self.guide("a.md")
        self.guide("b.md")
        with self.assertRaises(ValueError):
            nav.localized_links(self.content)

    def test_missing_label_is_an_error(self) -> None:
        self.guide("a.md")
        with self.assertRaises(ValueError):
            nav.localized_links(self.content)

    def test_missing_destination_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            (site / "index.html").write_text('<nav id="navMenu"></nav>', encoding="utf-8")
            with self.assertRaises(ValueError):
                nav.sync(site, CONTENT)


LD_PAGE = (
    '<html><head><meta name="robots" content="{robots}">'
    '<script type="application/ld+json">{{"@context":"https://schema.org","@graph":'
    '[{{"@type":"WebPage","@id":"{url}#webpage"}}]}}</script></head><body>{body}</body></html>'
)
CARDS = (
    '<a class="template-image" href="https://demo.test/a/"><img alt=""></a><h3>Apex &amp; Co</h3>'
    '<a class="template-image" href="https://demo.test/b/"><img alt=""></a><h3>Brio</h3>'
    '<a class="template-image" href="https://demo.test/a/"><img alt=""></a><h3>Apex again</h3>'
)


def source(content: Path, name: str, fields: str) -> Path:
    path = content / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{fields}---\nbody\n", encoding="utf-8")
    return path


class EnrichJsonLdTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.site, self.content = root / "public", root / "content"
        self.pages = {}
        for path, robots, body in (
            ("", "index, follow", ""),
            ("tokens", "index, follow", ""),
            ("templates", "index, follow", CARDS),
            ("de/tokens", "noindex, follow", ""),
            ("plain", "index, follow", ""),
        ):
            url = f"{enrich.ORIGIN}/{path + '/' if path else ''}"
            out = self.site / path / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(LD_PAGE.format(robots=robots, url=url, body=body), encoding="utf-8")
            self.pages[path] = out
        source(self.content, "index", f"layout: index\npermalink: {enrich.ORIGIN}/\n")
        source(self.content, "tokens", (
            f'title: "Tokens | Skeletonic"\ndescription: "D"\nlanguage: en-GB\n'
            f'schema_type: "TechArticle"\ndate: 2026-04-30\npermalink: {enrich.ORIGIN}/tokens/\n'
        ))
        source(self.content, "templates", f'title: "Templates | Skeletonic"\npermalink: {enrich.ORIGIN}/templates/\n')
        source(self.content, "de/tokens", f'schema_type: "TechArticle"\npermalink: {enrich.ORIGIN}/de/tokens/\n')
        source(self.content, "plain", f"permalink: {enrich.ORIGIN}/plain/\n")
        source(self.content, "elsewhere", "permalink: https://example.test/x/\n")
        source(self.content, "unbuilt", f"permalink: {enrich.ORIGIN}/unbuilt/\n")
        (self.content / "bare.md").write_text("no front matter\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def graph(self, path: str) -> list[dict]:
        html = self.pages[path].read_text(encoding="utf-8")
        return json.loads(enrich.JSON_LD.search(html).group(2))["@graph"]

    def test_completes_homepage_guides_and_listings(self) -> None:
        self.assertEqual(enrich.enrich(self.site, self.content), 3)
        self.assertEqual([n["@type"] for n in self.graph("")], ["WebPage", "Organization"])
        article = self.graph("tokens")[-1]
        self.assertEqual(article["@type"], "Article")
        self.assertEqual(article["headline"], "Tokens")
        self.assertEqual(article["image"], enrich.BANNER)
        self.assertEqual(article["datePublished"], "2026-04-30")
        self.assertGreaterEqual(article["dateModified"], "2026-04-30")
        listing = self.graph("templates")[-1]
        self.assertEqual(
            [(i["position"], i["name"], i["url"]) for i in listing["itemListElement"]],
            [(1, "Apex & Co", "https://demo.test/a/"), (2, "Brio", "https://demo.test/b/")],
        )

    def test_leaves_noindex_and_plain_pages_alone(self) -> None:
        before = {k: v.read_text(encoding="utf-8") for k, v in self.pages.items()}
        enrich.enrich(self.site, self.content)
        self.assertEqual(self.pages["de/tokens"].read_text(encoding="utf-8"), before["de/tokens"])
        self.assertEqual(self.pages["plain"].read_text(encoding="utf-8"), before["plain"])

    def test_running_twice_changes_nothing(self) -> None:
        enrich.enrich(self.site, self.content)
        first = self.pages["tokens"].read_text(encoding="utf-8")
        enrich.enrich(self.site, self.content)
        self.assertEqual(self.pages["tokens"].read_text(encoding="utf-8"), first)

    def test_replaces_a_techarticle_from_an_earlier_build(self) -> None:
        page = self.pages["tokens"]
        old = {"@type": "TechArticle", "@id": f"{enrich.ORIGIN}/tokens/#article"}
        page.write_text(enrich.rewrite(page.read_text(encoding="utf-8"), [old]), encoding="utf-8")
        enrich.enrich(self.site, self.content)
        types = [n["@type"] for n in self.graph("tokens")]
        self.assertNotIn("TechArticle", types)
        self.assertEqual(types.count("Article"), 1)

    def test_last_modified_falls_back_outside_git(self) -> None:
        self.assertEqual(enrich.last_modified(Path(self.tmp.name) / "none.md", "2020-01-01"), "2020-01-01")

    def test_page_without_json_ld_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            enrich.rewrite("<html></html>", [])

    def test_main_checks_arguments_and_reports(self) -> None:
        with self.assertRaises(SystemExit):
            enrich.main(["enrich-jsonld.py"])
        with self.assertRaises(SystemExit):
            enrich.main(["enrich-jsonld.py", str(self.site / "missing")])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            enrich.main(["enrich-jsonld.py", str(self.site)])
        self.assertIn("structured data on", out.getvalue())


class FakeResponse:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *exc) -> None:
        return None


class IndexNowTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.site = Path(self.tmp.name)
        tokens = indexnow.ORIGIN + "/tokens/"
        (self.site / "sitemap.xml").write_text(
            f"<urlset><url><loc>{indexnow.ORIGIN}/</loc></url><url><loc>{tokens}</loc></url></urlset>",
            encoding="utf-8",
        )
        self.sent = []

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def opener(self, request, timeout):
        self.sent.append(json.loads(request.data))
        return FakeResponse()

    def test_content_change_submits_its_page_only(self) -> None:
        self.assertEqual(
            indexnow.urls_to_submit(
                self.site, ["content/tokens.md", "content/gone.md", "content/content.schema.toml", "README.md"]
            ),
            [indexnow.ORIGIN + "/tokens/"],
        )
        source(self.site / "content", "draft", "title: Draft\n")
        self.assertEqual(indexnow.urls_to_submit(self.site, ["content/draft.md"], self.site), [])

    def test_site_wide_change_or_no_base_submits_everything(self) -> None:
        self.assertEqual(len(indexnow.urls_to_submit(self.site, ["_layouts/base.html"])), 2)
        self.assertEqual(len(indexnow.urls_to_submit(self.site, None)), 2)
        self.assertIsNone(indexnow.changed_files("0000000", "HEAD"))
        self.assertIsNone(indexnow.changed_files("not-a-commit", "HEAD"))
        self.assertIsInstance(indexnow.changed_files("HEAD~1", "HEAD"), list)

    def test_key_file_is_published_and_unique(self) -> None:
        token = indexnow.key()
        self.assertRegex(token, "^[0-9a-f]{32}$")
        self.assertEqual((SCRIPTS.parent / "static" / f"{token}.txt").read_text(encoding="utf-8"), token)
        with self.assertRaises(SystemExit):
            indexnow.key(self.site)

    def test_main_submits_and_reports(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            indexnow.main(["indexnow.py", str(self.site), "0", "HEAD"], self.opener)
            indexnow.main(["indexnow.py", str(self.site), "0", "HEAD", "--dry-run"], self.opener)
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0]["host"], "skeletonic.com")
        self.assertTrue(self.sent[0]["keyLocation"].endswith(self.sent[0]["key"] + ".txt"))
        self.assertIn("HTTP 200", out.getvalue())
        self.assertIn("would submit 2", out.getvalue())

    def test_main_with_nothing_to_submit(self) -> None:
        (self.site / "sitemap.xml").write_text("<urlset></urlset>", encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            indexnow.main(["indexnow.py", str(self.site), "0", "HEAD"], self.opener)
        self.assertIn("no indexable page", out.getvalue())

    def test_main_checks_arguments(self) -> None:
        for argv in (["indexnow.py"], ["indexnow.py", "a", "b", "c", "--wet"]):
            with self.assertRaises(SystemExit):
                indexnow.main(argv)


class LinkComponentsTest(unittest.TestCase):
    BASE = '<link rel="stylesheet" href="/css/skeletonic-ui-base.min.css">'

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.css = self.root / "css"
        self.site = self.root / "site"
        self.css.mkdir()
        self.site.mkdir()
        policy = self.root / "skeletonic-ui.json"
        policy.write_text(json.dumps({"components": ["card", "modal", "table"]}), encoding="utf-8")
        self.policy, linker.POLICY = linker.POLICY, policy
        (self.css / "card.min.css").write_text(".card{padding:1rem}.card>.card-title{margin:0}", encoding="utf-8")
        (self.css / "modal.min.css").write_text(
            "@layer skeletonic{@layer skeletonic.components{.modal.is-open{display:block}}}"
            "@keyframes pop{from{opacity:0}to{opacity:1}}body:has(dialog[open]){overflow:hidden}",
            encoding="utf-8",
        )
        (self.css / "table.min.css").write_text("table tbody tr:nth-child(2n){color:red}", encoding="utf-8")
        (self.root / "skeletonic-ui-base.min.css").write_text(".row{display:flex}", encoding="utf-8")

    def tearDown(self) -> None:
        linker.POLICY = self.policy
        self.tmp.cleanup()

    def page(self, name: str, body: str, head: str = "") -> Path:
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"<html><head>{self.BASE}{head}</head><body>{body}</body></html>", encoding="utf-8")
        return path

    def test_split_top_ignores_commas_in_parentheses_and_brackets(self) -> None:
        self.assertEqual(linker.split_top(' a, :is(b, c) ,[d="e,f"] ,'), ["a", ":is(b, c)", '[d="e,f"]'])

    def test_selectors_walks_nested_rules_and_skips_keyframes_comments_and_strings(self) -> None:
        css = (
            '@charset "UTF-8";@layer a,b;/* .x{} */@media (min-width:1px){.a,.b>.c{content:"}{"}}'
            "@-webkit-keyframes k{0%{top:0}}@layer a{.d:hover{color:red}}}"
        )
        self.assertEqual(linker.selectors(css), [".a", ".b>.c", ".d:hover"])

    def test_reduce_drops_state_and_keeps_compounds(self) -> None:
        self.assertEqual(linker.reduce(".nav > li:not(.x) a.is-active::after"), [".nav", "li", "a"])
        self.assertEqual(linker.reduce('.btn[aria-pressed="true"]+.btn'), [".btn", ".btn"])
        self.assertIsNone(linker.reduce("html:has(.modal) body"))
        self.assertIsNone(linker.reduce(":root"))

    def test_requirement_reads_tag_classes_and_ids(self) -> None:
        self.assertEqual(linker.requirement("DIV.a.b#c"), ("div", frozenset({"a", "b"}), frozenset({"c"})))
        self.assertEqual(linker.requirement("*.a"), (None, frozenset({"a"}), frozenset()))
        self.assertEqual(linker.requirement(".a"), (None, frozenset({"a"}), frozenset()))
        with self.assertRaises(ValueError):
            linker.requirement("a\\:b")

    def test_facts_reads_markup_inline_and_local_scripts(self) -> None:
        (self.site / "js").mkdir()
        (self.site / "js/app.js").write_text("el.classList.add('modal')", encoding="utf-8")
        text = (
            '<table id="t"><tr><td class="x  y">1</td></tr></table><p class="">'
            "<script>make('Card')</script><script src=\"/js/app.js?v=1\"></script>"
            '<script src="/js/missing.js"></script><script src="https://cdn.test/x.js"></script>'
        )
        page = linker.facts(text, self.site)
        self.assertTrue({"html", "body", "table", "tbody", "td", "card", "modal"} <= page.tags)
        self.assertTrue({"x", "y", "Card", "modal"} <= page.classes)
        self.assertIn("t", page.ids)
        self.assertEqual(page.sources, ["/js/app.js?v=1", "/js/missing.js"])

    def linked(self, path: Path) -> str:
        """The UI stylesheet a page links, which replaces the base link."""
        text = path.read_text()
        self.assertNotIn(self.BASE, text)
        found = re.findall(r'<link rel="stylesheet" href="/css/ui/([0-9a-f]{16})\.min\.css">', text)
        self.assertEqual(len(found), 1)
        return (self.site / "css/ui" / f"{found[0]}.min.css").read_text()

    def test_link_joins_the_base_and_the_page_components_in_bundle_order(self) -> None:
        cards = self.page("cards/index.html", '<table><tr><td></td></tr></table><div class="card"></div>')
        again = self.page("again/index.html", '<div class="card"></div><table><tr></tr></table>')
        plain = self.page("index.html", '<p class="card-title">no card</p>')
        modal = self.page("m/index.html", "", '<script>open("modal")</script>')
        other = self.site / "other.html"
        other.write_text("<html><head></head></html>", encoding="utf-8")
        self.assertEqual(linker.link(self.site, self.css), (4, 5))
        base, card, table, dialog = (
            path.read_text()
            for path in (self.root / "skeletonic-ui-base.min.css", *(self.css / f"{n}.min.css" for n in ("card", "table", "modal")))
        )
        self.assertEqual(self.linked(cards), base + card + table)
        self.assertEqual(self.linked(modal), base + dialog)
        self.assertEqual(self.linked(plain), base)
        self.assertEqual(other.read_text(), "<html><head></head></html>")
        self.assertEqual(len(list((self.site / "css/ui").iterdir())), 3)
        href = re.compile(r'href="(/css/ui/[0-9a-f]+\.min\.css)"')
        self.assertEqual(href.findall(again.read_text()), href.findall(cards.read_text()))
        before = cards.read_text()
        self.assertEqual(linker.link(self.site, self.css), (4, 5))
        self.assertEqual(cards.read_text(), before)

    def test_main_reports_and_refuses(self) -> None:
        self.page("index.html", '<div class="card"></div>')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(linker.main(["link-components.py", str(self.site), str(self.css)]), 0)
        self.assertIn("1 pages, 1.0 components each", out.getvalue())
        with self.assertRaises(SystemExit):
            linker.main(["link-components.py", str(self.css), str(self.css)])
        with self.assertRaises(SystemExit):
            linker.main(["link-components.py"])

    def test_entry_point_with_the_vendored_stylesheets(self) -> None:
        self.page("index.html", '<div class="card"><button class="btn">x</button></div>')
        argv = sys.argv
        sys.argv = ["link-components.py", str(self.site), str(SCRIPTS.parent / "static/css/components")]
        try:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as done:
                runpy.run_path(str(SCRIPTS / "link-components.py"), run_name="__main__")
        finally:
            sys.argv = argv
        self.assertEqual(done.exception.code, 0)
        self.assertIn("/css/ui/", (self.site / "index.html").read_text())


class CheckImagesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.site = Path(self.tmp.name)
        (self.site / "css").mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> None:
        (self.site / name).write_text(text, encoding="utf-8")

    def test_accepts_cloudcdn_images_and_inline_data(self) -> None:
        self.write("index.html", '<img src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg">')
        self.write("css/site.css", "a{background:url(\"data:image/svg+xml,%3Csvg%3E\")}")
        self.assertEqual(images.findings(self.site), [])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(images.main(["check-images.py", str(self.site)]), 0)
        self.assertIn("images: 0 served", out.getvalue())

    def test_refuses_an_image_file(self) -> None:
        (self.site / "favicon.ICO").write_bytes(b"\0")
        self.assertEqual(images.findings(self.site), ["FILE favicon.ICO"])

    def test_refuses_images_at_other_addresses(self) -> None:
        self.write(
            "index.html",
            '<meta content="https://skeletonic.com/og.png"><img srcset="/a.avif 1x, b.webp 2x">'
            '<img src="https://cloudcdn.pro.evil.test/x.jpg">',
        )
        self.write("site.webmanifest", '{"icons":[{"src":"/icon.svg"}]}')
        self.write("css/site.css", "b{background:url(../hero.JPEG)}")
        self.assertEqual(
            images.findings(self.site),
            [
                "LINK css/site.css -> ../hero.JPEG",
                "LINK index.html -> https://skeletonic.com/og.png",
                "LINK index.html -> /a.avif",
                "LINK index.html -> b.webp",
                "LINK index.html -> https://cloudcdn.pro.evil.test/x.jpg",
                "LINK site.webmanifest -> /icon.svg",
            ],
        )

    def test_main_reports_and_fails(self) -> None:
        for n in range(12):
            (self.site / f"{n:02}.png").write_bytes(b"\0")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(images.main(["check-images.py", str(self.site)]), 1)
        self.assertIn("FILE 09.png", out.getvalue())
        self.assertNotIn("FILE 10.png", out.getvalue())
        self.assertIn("images: 12 served outside cloudcdn.pro", out.getvalue())

    def test_main_checks_arguments(self) -> None:
        for argv in (["check-images.py"], ["check-images.py", str(self.site / "missing")]):
            with self.assertRaises(SystemExit):
                images.main(argv)

    def test_entry_point(self) -> None:
        argv = sys.argv
        sys.argv = ["check-images.py", str(self.site)]
        try:
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as done:
                runpy.run_path(str(SCRIPTS / "check-images.py"), run_name="__main__")
        finally:
            sys.argv = argv
        self.assertEqual(done.exception.code, 0)


class CdnHintsTest(unittest.TestCase):
    CDN_IMG = '<img src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="Logo">'
    LOGO = '<img src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg" alt="" width="32">'

    def test_preconnects_a_page_with_cdn_images_once(self) -> None:
        page = f'<html><head><meta charset="utf-8" /><title>T</title></head><body>{self.CDN_IMG}</body></html>'
        hinted = hints.hinted(page)
        self.assertIn('<meta charset="utf-8" />' + hints.HINT + "<title>", hinted)
        self.assertIsNone(hints.hinted(hinted))

    def test_leaves_pages_without_cdn_images_or_charset(self) -> None:
        self.assertIsNone(hints.hinted('<meta charset="utf-8"><a href="https://cloudcdn.pro/x.svg">'))
        self.assertIsNone(hints.hinted(self.CDN_IMG))
        icon = '<meta charset="utf-8"><link rel="icon" href="https://cloudcdn.pro/f.ico">'
        self.assertIsNotNone(hints.hinted(icon))

    def test_lowers_the_priority_of_decorative_cdn_images_only(self) -> None:
        page = f'<meta charset="utf-8">{self.LOGO}{self.CDN_IMG}<img src="/local.svg" alt="">'
        hinted = hints.hinted(page)
        self.assertEqual(hinted.count('fetchpriority="low"'), 1)
        self.assertIn('alt="" fetchpriority="low" width="32">', hinted)
        self.assertIsNone(hints.hinted(hinted))
        self.assertIn('fetchpriority="low"', hints.hinted(self.LOGO))

    def test_main_and_entry_point(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            (site / "a").mkdir()
            (site / "a/index.html").write_text(f'<meta charset="utf-8">{self.CDN_IMG}', encoding="utf-8")
            (site / "index.html").write_text('<meta charset="utf-8">', encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(hints.main(["cdn-hints.py", str(site)]), 0)
            self.assertIn("hinted 1 pages", out.getvalue())
            self.assertIn(hints.HINT, (site / "a/index.html").read_text())
            argv = sys.argv
            sys.argv = ["cdn-hints.py", str(site)]
            try:
                with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as done:
                    runpy.run_path(str(SCRIPTS / "cdn-hints.py"), run_name="__main__")
            finally:
                sys.argv = argv
            self.assertEqual(done.exception.code, 0)
            self.assertIn("hinted 0 pages", out.getvalue())
            for argv in (["cdn-hints.py"], ["cdn-hints.py", str(site / "missing")]):
                with self.assertRaises(SystemExit):
                    hints.main(argv)

class EntryPointTest(unittest.TestCase):
    def run_script(self, name: str, site: Path) -> str:
        argv, out = sys.argv, io.StringIO()
        sys.argv = [name, str(site)]
        try:
            with contextlib.redirect_stdout(out):
                runpy.run_path(str(SCRIPTS / name), run_name="__main__")
        finally:
            sys.argv = argv
        return out.getvalue()

    def test_scripts_report_their_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            for path in ("/getting-started/", "/components/", "/examples/", "/templates/"):
                render(site, path, "en-GB")
            (site / "components/index.html").write_text(
                PAGE.format(path="/components/", lang="en-GB").replace(
                    "<header>", '<header><nav id="navMenu"></nav>'
                ),
                encoding="utf-8",
            )
            self.assertIn("verified on 1 pages", self.run_script("sync-primary-nav.py", site))
            self.assertIn("added to 4 pages", self.run_script("locale-switcher.py", site))

    def test_scripts_refuse_an_empty_site(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("sync-primary-nav.py", "locale-switcher.py", "enrich-jsonld.py", "indexnow.py"):
                with self.assertRaises(SystemExit):
                    self.run_script(name, Path(tmp))


if __name__ == "__main__":
    unittest.main()
