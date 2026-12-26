import re
import shutil
import subprocess
from html import escape

from . import seo
from .safe_html import locate_images


def pdf_name(language, grade=None):
    return f"ict-module-{language}-{'complete' if grade is None else f'grade-{grade:02d}'}.pdf"


def _html(language, title, root, header, body, footer, meta):
    return f'''<!DOCTYPE html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><link rel="icon" href="{root}assets/icon.svg" type="image/svg+xml">
{meta}
<link rel="stylesheet" href="{root}assets/font.css"><link rel="stylesheet" href="{root}assets/web.css"></head>
<body><header class="topbar"><nav>{header}</nav></header><main>{body}</main><footer>{footer}</footer></body></html>
'''


def _button(text, href, extra="", download=False):
    return f'<a class="button{extra}" href="{href}"{" download" if download else ""}>{text}</a>'


def _downloads(editions, root):
    out = ""
    for edition in editions:
        text = edition.text
        links = _button(text["all_grades"], f"{root}pdf/{pdf_name(edition.language)}", " wide", True)
        links += "".join(_button(f"{text['grade']} {grade}", f"{root}pdf/{pdf_name(edition.language, grade)}", " outline", True)
                         for grade, _ in edition.groups)
        out += (f'<section class="downloads" lang="{edition.language}"><h2>{text["download"]} · {text["name"]}</h2>'
                f'<div class="choices">{links}</div></section>')
    return out


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


class _EditionSite:
    def __init__(self, config, edition, editions, out, with_pdf):
        self.config, self.edition, self.text = config, edition, edition.text
        self.out, self.with_pdf = out, with_pdf
        self.editions = [edition, *(e for e in editions if e is not edition)]
        self.site, self.pages = config["site"], []
        self.image = f"assets/cover-{edition.language}.png"
        self.others = [(e, self._paths(e)) for e in editions if e is not edition]

    @staticmethod
    def _paths(edition):
        pages = {f"front/{p.slug}/" for p in edition.front}
        for grade, chapters in edition.groups:
            pages.add(f"grade-{grade:02d}/")
            pages |= {f"grade-{grade:02d}/{c.slug}/" for c in chapters}
        return pages

    def page(self, path, title, description, body, crumb=None, data=None):
        text, home = self.text, "../" * path.count("/")
        root = home + "../"
        language = self.edition.language
        url = f"{language}/{path}"
        links = f'<a href="{home or "./"}">{text["title"]}</a>'
        translated = [(other.language, f"{other.language}/{path}") for other, paths in self.others if path in paths or not path]
        alternates = [(language, url), *translated] if translated else []
        if alternates:
            alternates.append(("x-default", ""))
        self.pages.append((url, alternates))
        trail = [(text["title"], f"{self.site}{language}/")]
        if crumb:
            trail.append((crumb[0], f"{self.site}{language}/{path.split('/')[0]}/"))
        if path:
            trail.append((seo.plain(title), self.site + url))
        description = seo.shorten(description)
        graph = [seo.resource(self.config, language, seo.plain(title), description, self.site + url,
                              self.site + self.image, **(data or {}))]
        if len(trail) > 1:
            graph.append(seo.breadcrumbs(trail))
        meta = seo.head(self.site, language, seo.plain(title), description, url, alternates, self.image, graph,
                        "article" if path else "book")
        if crumb:
            links += f'<a href="{crumb[1]}">{crumb[0]}</a>'
        for other, paths in self.others:
            target = path if path in paths else ""
            links += (f'<a class="language" lang="{other.language}" '
                      f'href="{root}{other.language}/{target}">{other.text["name"]}</a>')
        footer = (f'{text["edition"]} · {text["compiled_by"]} <a href="{self.config["author_url"]}">{self.config["author"]}</a>'
                  ' · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>')
        _write(self.out / language / path / "index.html", _html(language, seo.plain(title), root, links, body, footer, meta))

    def school(self, grade):
        return self.text["grades"][grade]["level"].rsplit(" ", 1)[0]

    def collection(self):
        return {"isPartOf": {"@type": "Book", "@id": f"{self.site}{self.edition.language}/", "name": self.text["title"]}}

    def download(self, text, root, grade=None):
        return _button(text, f"{root}pdf/{pdf_name(self.edition.language, grade)}", download=True) if self.with_pdf else ""

    def article(self, path, page, title, description, body, siblings, crumb=None, extra="", data=None):
        source = f"ict/{self.edition.language}/{path.split('/')[0]}/{page.path.name}"
        index = siblings.index(page)
        pager = ""
        if index:
            pager += _button("← " + self.text["previous"], f"../{siblings[index - 1].slug}/", " outline")
        if index + 1 < len(siblings):
            pager += _button(self.text["next"] + " →", f"../{siblings[index + 1].slug}/", " outline next")
        body = re.sub(r"(<table[^>]*>)", r'<div class="scroll">\1', body).replace("</table>", "</table></div>")
        body = locate_images(body, "../../../images")
        body += ('<div class="actions">' + _button(self.text["edit"], f"{self.config['repo']}/edit/{self.config['branch']}/{source}", " outline")
                 + extra + "</div>" + (f'<div class="pager">{pager}</div>' if pager else ""))
        self.page(path, title, description, body, crumb, {**self.collection(), **(data or {})})

    def build(self):
        text, items = self.text, []
        for page in self.edition.front:
            self.article(f"front/{page.slug}/", page, f"{page.title} - {text['title']}", seo.summary(page.body), f"<h1>{page.title}</h1>{page.body}", self.edition.front)
        for grade, chapters in self.edition.groups:
            info, name, folder = text["grades"][grade], f"{text['grade']} {grade}", f"grade-{grade:02d}"
            label = f"{text['download']} {name}"
            items.append(f'<li><a href="{folder}/">{name} ({info["level"]}) · {info["theme"]}</a></li>')
            lists = ""
            for number, semester in text["semesters"].items():
                rows = "".join(f'<li><a href="{c.slug}/">{c.listing}</a></li>' for c in chapters if c.semester == number)
                lists += f'<h2>{semester}</h2><ul class="list">{rows}</ul>' if rows else ""
            level = {"educationalLevel": f"{name}, {self.school(grade)}"}
            values = {"module": text["short_title"], "grade": grade, "school": self.school(grade), "theme": info["theme"],
                      "count": len(chapters), "topics": ", ".join(seo.plain(c.title) for c in chapters)}
            self.page(f"{folder}/", text["grade_title"].format(**values), text["grade_description"].format(**values),
                      f'<div class="kicker">{info["level"]}</div><h1>{name} · {info["theme"]}</h1>'
                      f'<div class="actions">{self.download(label, "../../", grade)}</div>{lists}',
                      data={**self.collection(), **level})
            for chapter in chapters:
                self.article(f"{folder}/{chapter.slug}/", chapter,
                             f"{chapter.title} - {text['short_title']} {name} {self.school(grade)}",
                             f"{text['short_title']} {name}, {chapter.label}. {seo.summary(chapter.body)}",
                             chapter.header() + chapter.body, chapters, (name, "../"),
                             self.download(label, "../../../", grade), {**level, "teaches": seo.plain(chapter.title)})
        front = "".join(f'<li><a href="front/{p.slug}/">{p.title}</a></li>' for p in self.edition.front)
        intro = f'<h2>{text["introduction"]}</h2><ul class="list">{front}</ul>' if front else ""
        self.page("", text["page_title"], text["description"],
                  f'<div class="hero"><h1>{text["title"]}</h1><p>{text["tagline"]}</p></div>'
                  f'<p>{text["description"]}</p>'
                  f'<div class="actions">{self.download(text["download_all"], "../")}</div>{intro}'
                  f'<h2>{text["choose_grade"]}</h2><ul class="list">{"".join(items)}</ul>'
                  + (_downloads(self.editions, "../") if self.with_pdf else ""), data={"@type": "Book"})


def _last_modified(root):
    dates = {}
    try:
        result = subprocess.run(["git", "log", "--name-only", "--format=%cI", "--", "ict"],
                                cwd=root.parent, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return dates
    stamp = ""
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        if line.startswith("ict/"):
            name = line.strip()
            if name not in dates:
                dates[name] = stamp
        else:
            stamp = line.strip()
    return dates


def build_site(config, editions, root, theme, out, with_pdf=True):
    home_links = [*((e.language, f"{e.language}/") for e in editions), ("x-default", "")]
    if (root / "images").is_dir():
        shutil.copytree(root / "images", out / "images", dirs_exist_ok=True)
    shutil.copytree(theme / "font", out / "assets" / "font", dirs_exist_ok=True)
    for name in ("font.css", "web.css", "icon.svg", *(f"cover-{e.language}.png" for e in editions)):
        shutil.copy(theme / name, out / "assets" / name)
    pages, files = [("", home_links)], []
    for edition in editions:
        site = _EditionSite(config, edition, editions, out, with_pdf)
        site.build()
        pages += site.pages
        if with_pdf:
            files += [f"pdf/{pdf_name(edition.language, grade)}" for grade in [None, *(g for g, _ in edition.groups)]]
    cards = f"<h1>{' / '.join(e.text['title'] for e in editions)}</h1>"
    cards += "".join(f'<div class="hero" lang="{e.language}"><h2>{e.text["title"]}</h2><p>{e.text["description"]}</p>'
                    f'<p><a class="button light" href="{e.language}/">{e.text["name"]}</a></p></div>' for e in editions)
    if with_pdf:
        cards += _downloads(editions, "./")
    footer = f'<a href="{config["repo"]}">GitHub</a>'
    title = editions[-1].text["title"]
    name, description = " / ".join(e.text["title"] for e in editions), seo.shorten(config["description"])
    meta = seo.head(config["site"], "en", name, description, "", home_links, "assets/cover-en.png",
                    [{"@type": "CollectionPage", "@id": config["site"], "url": config["site"], "name": name,
                      "description": description, "inLanguage": [e.language for e in editions],
                      "hasPart": [{"@type": "Book", "@id": f"{config['site']}{e.language}/", "name": e.text["title"]} for e in editions]}],
                    "website")
    modified = _last_modified(root)
    stamps = {}
    for path, _ in pages:
        name = f"ict/{path.rstrip('/')}.md" if path else "ict/module.yml"
        stamp = modified.get(name, "")
        if stamp:
            stamps[path] = stamp
    _write(out / "sitemap.xml", seo.sitemap(config["site"], pages, files, stamps))
    _write(out / "index.html", _html("en", f"{name} | Grades 7-12, PDF", "./", f'<a href="./">{title}</a>', cards, footer, meta))
