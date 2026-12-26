import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from builder.content import load_module, load_page
from builder.errors import ContentError
from builder.render import render
from builder.safe_html import locate_images
from builder.site import build_site, pdf_name

META = "---\ntitle: Test\ngrade: 7\nsemester: 1\nnumber: 1\nstatus: core\nstrand: Test\n---\n"
TEXT = load_module(ROOT / "ict")[1][1].text
BODY = "## Chapter Goals\n\n## Adab: Test\n\n## Summary\n"


class RenderTest(unittest.TestCase):
    def test_nested_blocks(self):
        out = render("::: split\n::: note A\nsatu\n:::\n+++\n::: warning B\ndua\n:::\n:::")
        self.assertEqual(out, '<div class="two"><div><div class="box"><div class="t">A</div>satu</div></div>'
                              '<div><div class="box warn"><div class="t">B</div>dua</div></div></div>')

    def test_code_fence_keeps_block_markers(self):
        self.assertEqual(render("```\n::: note\n+++\n<b>\n```"), '<pre class="code">::: note\n+++\n&lt;b&gt;</pre>\n')

    def test_code_fence_inside_split_block(self):
        out = render("::: split\n```\n+++\n:::\n```\n+++\nkanan\n:::")
        self.assertIn('<pre class="code">+++\n:::</pre>', out)

    def test_column_widths(self):
        out = render("::: columns 40% -\n+++ A\n- x\n+++ B\ny\n:::")
        self.assertIn('<th style="width:40%">A</th><th>B</th>', out)

    def test_code_fence_variants(self):
        self.assertIn('class="box"', render("```ls``` perintah\n\n::: note A\nx\n:::"))
        self.assertIn('class="box"', render("```\nx\n  ```\n\n::: note A\nx\n:::"))

    def test_aligned_table_and_label_escaping(self):
        self.assertIn('<th style="width:40%;text-align:center">', render("::: table 40% -\n| a | b |\n|:-:|---|\n:::"))
        self.assertIn('data-label="A &amp; B"', render("::: columns\n+++ A & B\nx\n:::"))

    def test_errors_name_the_line(self):
        for text, message in (("a\n\n::: note A\nb", "line 3"), ("a\n:::", "line 2"), ("::: unknown\n:::", "unknown"),
                              ("::: split\nx\n:::", r"\+\+\+"), ("::: verse\nx\n:::", "reference"), (":::!", "line 1"),
                              ("::: split\nx\n+++\ny\n  ::: note\n:::", "line 5"), ("a\n```\nb", "line 2"),
                              ("::: steps\n* a\n:::", "steps"), ("::: columns\nhilang\n+++ A\nx\n:::", "columns"),
                              ("teks\n+++", "line 2"), ("::: table 40%\n| a | b |\n|---|---|\n:::", "widths given")):
            with self.subTest(text), self.assertRaisesRegex(ContentError, message):
                render(text)


class ContentTest(unittest.TestCase):
    def load(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "s1-ch-01.md"
            path.write_text(text, encoding="utf-8")
            return load_page(path, TEXT)

    def test_valid_chapter(self):
        self.assertEqual(self.load(META + BODY).marker, "M-K7S1B01")

    def test_rejects_incomplete_or_teacher_only(self):
        cases = ((BODY, "metadata"), (META.replace("strand: Test\n", "") + BODY, "strand"), (META, "Chapter Goals"),
                 (META.replace("title: Test", "title: Test: two") + BODY, "colon"), (META + "```\n" + BODY + "```\n", "Chapter Goals"),
                 (META.replace("number: 1", 'number: "1"') + BODY, "number"), (META.replace("title: Test", "title:") + BODY, "title"))
        for text, message in cases:
            with self.subTest(message), self.assertRaisesRegex(ContentError, message):
                self.load(text)

    def test_rejects_teacher_text(self):
        for text in ("KUNCI · KHUSUS GURU", "KHUSUS **GURU**", "Khusus\nGuru", "khusus  guru", "## Kunci Jawaban", "## Bank Soal",
                     "## Kuis Kilat", "TEACHER ONLY", "## Quick Quiz", "QUESTION BANK AND ANSWER KEY", "### Rubrik", "BANK SOAL DAN KUNCI"):
            with self.subTest(text), self.assertRaisesRegex(ContentError, "teacher-only"):
                self.load(META + BODY + "\n" + text + "\n")
        with self.assertRaisesRegex(ContentError, "teacher-only"):
            self.load(META.replace("strand: Test", "strand: Test\nprerequisite: TEACHER ONLY") + BODY)

    def test_rejects_unsafe_html(self):
        for text in ("<script>alert(1)</script>", '<img src="images/a.png" alt="a" onerror="x()">', '<iframe src="file:///c:/"></iframe>',
                     '<a href="java&#115;cript:x">y</a>', "![a](https://x.id/a.png)",
                     '<div style="background:url(https://x.id)">a</div>', "<!-- x -->", '<p style="margin:-500px">x</p>', '<p style="font-size:900px">x</p>',
                     '<p style="' + "width:1                    " * 40 + '!">x</p>', "<div>", "</div>"):
            with self.subTest(text), self.assertRaises(ContentError):
                self.load(META + BODY + "\n" + text + "\n")
        with self.assertRaises(ContentError):
            self.load(META.replace("title: Test", "title: <script>x</script>") + BODY)

    def test_unsafe_markdown_stays_plain_text(self):
        for text in ("[x](javascript:alert(1))", "![a](file:///c:/a.png)", "<svg/onload=x()>"):
            with self.subTest(text):
                self.assertNotRegex(self.load(META + BODY + "\n" + text + "\n").body, "<(a|img|svg)")

    def test_image_paths_leave_code_samples_alone(self):
        page = self.load(META + BODY + '\n![CPU](images/cpu.png)\n\n```\n<img src="images/cpu.png">\n```\n')
        body = locate_images(page.body, "../x")
        self.assertIn('src="../x/cpu.png"', body)
        self.assertIn('&lt;img src="images/cpu.png"&gt;', body)

    def test_accepts_image_and_bom(self):
        self.assertEqual(self.load("\ufeff" + META + BODY + "\n![CPU](images/cpu.png)\n").images, ["images/cpu.png"])


class SiteTest(unittest.TestCase):
    def test_chapter_in_one_language_links_to_the_other_home(self):
        config, editions = load_module(ROOT / "ict")
        removed = editions[1].chapters.pop(0)
        with tempfile.TemporaryDirectory() as folder:
            build_site(config, editions, ROOT / "ict", ROOT / "theme", Path(folder))
            page = Path(folder) / "id" / removed.path.parent.name / removed.slug / "index.html"
            self.assertIn('href="../../../en/"', page.read_text(encoding="utf-8"))

    def test_search_metadata(self):
        config, editions = load_module(ROOT / "ict")
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            build_site(config, editions, ROOT / "ict", ROOT / "theme", out)
            listed = {}
            names = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
            for url in ElementTree.parse(out / "sitemap.xml").getroot().findall("s:url", names):
                listed[url.find("s:loc", names).text] = {(x.get("hreflang"), x.get("href")) for x in url.findall("x:link", names)}
            titles, descriptions = set(), set()
            for page in out.rglob("*.html"):
                source = page.read_text(encoding="utf-8")
                url = config["site"] + page.parent.relative_to(out).as_posix().removeprefix(".")
                url = url if url.endswith("/") else url + "/"
                with self.subTest(url):
                    self.assertEqual(re.findall('rel="canonical" href="([^"]+)"', source), [url])
                    links = set(re.findall('rel="alternate" hreflang="([^"]+)" href="([^"]+)"', source))
                    self.assertEqual(links, listed[url])
                    for language, target in links - {("x-default", config["site"])}:
                        self.assertIn(url, {config["site"]} | {href for _, href in listed[target]}, language)
                    self.assertEqual(source.count("<h1"), 1)
                    graph = json.loads(re.search(r'ld\+json">(.*?)</script>', source, re.S).group(1))["@graph"]
                    self.assertEqual(graph[0]["url"], url)
                    description = re.search('name="description" content="([^"]+)"', source).group(1)
                    self.assertGreater(len(description), 50)
                    titles.add(re.search("<title>(.*?)</title>", source).group(1))
                    descriptions.add(description)
            stamps = [u.find("s:lastmod", names) for u in ElementTree.parse(out / "sitemap.xml").getroot().findall("s:url", names)]
            self.assertTrue(any(s is not None for s in stamps), "sitemap has no lastmod")
            count = len(list(out.rglob("*.html")))
            self.assertEqual((len(titles), len(descriptions)), (count, count))
            self.assertEqual(len(listed), count + sum(1 + len(e.groups) for e in editions))

    def test_config_rejects_scripts(self):
        with tempfile.TemporaryDirectory() as folder:
            source = (ROOT / "ict" / "module.yml").read_text(encoding="utf-8")
            (Path(folder) / "module.yml").write_text(source.replace("Hasan B", "<script>x</script>"), encoding="utf-8")
            with self.assertRaisesRegex(ContentError, "script"):
                load_module(Path(folder))

    def test_page_count_and_links(self):
        config, editions = load_module(ROOT / "ict")
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            build_site(config, editions, ROOT / "ict", ROOT / "theme", out)
            pages = list(out.rglob("*.html"))
            self.assertEqual(len(pages), 1 + sum(1 + len(e.groups) + len(e.front) + len(e.chapters) for e in editions))
            for home in ("index.html", "id/index.html", "en/index.html"):
                links = set(re.findall(r'href="[^"]*pdf/([^"]+)" download', (out / home).read_text(encoding="utf-8")))
                self.assertEqual(len(links), sum(1 + len(e.groups) for e in editions), home)
            names = {pdf_name(e.language, g) for e in editions for g in [None, *(g for g, _ in e.groups)]}
            for page in pages:
                for link in re.findall(r'<[^<>]*(?:href|src)="([^"]+)"', page.read_text(encoding="utf-8")):
                    if re.match(r"https?:|data:|mailto:|#", link):
                        continue
                    if link.endswith(".pdf"):
                        self.assertIn(link.rsplit("/", 1)[1], names)
                        self.assertEqual((page.parent / link).resolve().parent, (out / "pdf").resolve())
                        continue
                    target = page.parent / link
                    self.assertTrue((target / "index.html" if link.endswith("/") else target).exists(), f"{page}: {link}")


if __name__ == "__main__":
    unittest.main()
