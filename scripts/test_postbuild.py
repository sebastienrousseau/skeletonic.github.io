# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Tests for the post-build HTML steps: the language selector and the navigation."""

import contextlib
import importlib.util
import io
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

    def test_policy_lists_english_and_french(self) -> None:
        self.assertEqual(switcher.indexed_locales(), frozenset({"en", "fr"}))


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
            for name in ("sync-primary-nav.py", "locale-switcher.py"):
                with self.assertRaises(SystemExit):
                    self.run_script(name, Path(tmp))


if __name__ == "__main__":
    unittest.main()
