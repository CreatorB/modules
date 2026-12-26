import re
import shutil
from html import escape, unescape

from .safe_html import locate_images


def pdf_name(language, grade=None):
    return f"ict-module-{language}-{'complete' if grade is None else f'grade-{grade:02d}'}.pdf"


def _html(language, title, root, header, body, footer):
    return f'''<!DOCTYPE html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><link rel="icon" href="data:,">
<link rel="stylesheet" href="{root}assets/font.css"><link rel="stylesheet" href="{root}assets/web.css"></head>
<body><header class="topbar"><nav>{header}</nav></header><main>{body}</main><footer>{footer}</footer></body></html>
'''


def _plain(text):
    return unescape(re.sub("<[^>]+>", "", text))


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
        self.others = [(e, self._paths(e)) for e in editions if e is not edition]

    @staticmethod
    def _paths(edition):
        pages = {f"front/{p.slug}/" for p in edition.front}
        for grade, chapters in edition.groups:
            pages.add(f"grade-{grade:02d}/")
            pages |= {f"grade-{grade:02d}/{c.slug}/" for c in chapters}
        return pages

    def page(self, path, title, body, crumb=None):
        text, home = self.text, "../" * path.count("/")
        root = home + "../"
        links = f'<a href="{home or "./"}">{text["title"]}</a>'
        if crumb:
            links += f'<a href="{crumb[1]}">{crumb[0]}</a>'
        for other, paths in self.others:
            target = path if path in paths else ""
            links += (f'<a class="language" lang="{other.language}" hreflang="{other.language}" '
                      f'href="{root}{other.language}/{target}">{other.text["name"]}</a>')
        footer = (f'{text["edition"]} · {text["compiled_by"]} <a href="{self.config["author_url"]}">{self.config["author"]}</a>'
                  ' · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>')
        name = f"{_plain(title)} - {text['title']}" if title != text["title"] else title
        _write(self.out / self.edition.language / path / "index.html",
               _html(self.edition.language, name, root, links, body, footer))

    def download(self, text, root, grade=None):
        return _button(text, f"{root}pdf/{pdf_name(self.edition.language, grade)}", download=True) if self.with_pdf else ""

    def article(self, path, page, body, siblings, crumb=None, extra=""):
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
        self.page(path, page.title, body, crumb)

    def build(self):
        text, items = self.text, []
        for page in self.edition.front:
            self.article(f"front/{page.slug}/", page, f"<h1>{page.title}</h1>{page.body}", self.edition.front)
        for grade, chapters in self.edition.groups:
            info, name, folder = text["grades"][grade], f"{text['grade']} {grade}", f"grade-{grade:02d}"
            label = f"{text['download']} {name}"
            items.append(f'<li><a href="{folder}/">{name} ({info["level"]}) · {info["theme"]}</a></li>')
            lists = ""
            for number, semester in text["semesters"].items():
                rows = "".join(f'<li><a href="{c.slug}/">{c.listing}</a></li>' for c in chapters if c.semester == number)
                lists += f'<h2>{semester}</h2><ul class="list">{rows}</ul>' if rows else ""
            self.page(f"{folder}/", f"{name} · {info['theme']}",
                      f'<div class="kicker">{info["level"]}</div><h1>{name} · {info["theme"]}</h1>'
                      f'<div class="actions">{self.download(label, "../../", grade)}</div>{lists}')
            for chapter in chapters:
                self.article(f"{folder}/{chapter.slug}/", chapter, chapter.header() + chapter.body, chapters,
                             (name, "../"), self.download(label, "../../../", grade))
        front = "".join(f'<li><a href="front/{p.slug}/">{p.title}</a></li>' for p in self.edition.front)
        intro = f'<h2>{text["introduction"]}</h2><ul class="list">{front}</ul>' if front else ""
        self.page("", text["title"],
                  f'<div class="hero"><h1>{text["title"]}</h1><p>{text["tagline"]}</p></div>'
                  f'<div class="actions">{self.download(text["download_all"], "../")}</div>{intro}'
                  f'<h2>{text["choose_grade"]}</h2><ul class="list">{"".join(items)}</ul>'
                  + (_downloads(self.editions, "../") if self.with_pdf else ""))


def build_site(config, editions, root, theme, out, with_pdf=True):
    if (root / "images").is_dir():
        shutil.copytree(root / "images", out / "images", dirs_exist_ok=True)
    shutil.copytree(theme / "font", out / "assets" / "font", dirs_exist_ok=True)
    for name in ("font.css", "web.css"):
        shutil.copy(theme / name, out / "assets" / name)
    for edition in editions:
        _EditionSite(config, edition, editions, out, with_pdf).build()
    cards = "".join(f'<div class="hero" lang="{e.language}"><h1>{e.text["title"]}</h1><p>{e.text["tagline"]}</p>'
                    f'<p><a class="button light" href="{e.language}/">{e.text["name"]}</a></p></div>' for e in editions)
    if with_pdf:
        cards += _downloads(editions, "./")
    footer = f'<a href="{config["repo"]}">GitHub</a>'
    title = editions[-1].text["title"]
    _write(out / "index.html", _html("en", title, "./", f'<a href="./">{title}</a>', cards, footer))
