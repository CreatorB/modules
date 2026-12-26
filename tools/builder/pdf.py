import os
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .safe_html import locate_images
from .site import pdf_name

PATTERN = '''<svg class="pat" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%"><defs>
<pattern id="p" width="60" height="60" patternUnits="userSpaceOnUse"><g fill="none" stroke="rgba(255,255,255,0.13)" stroke-width="1.2">
<rect x="15" y="15" width="30" height="30"/><rect x="15" y="15" width="30" height="30" transform="rotate(45 30 30)"/>
<circle cx="30" cy="30" r="6"/><path d="M0 0 L15 15 M60 0 L45 15 M0 60 L15 45 M60 60 L45 45"/></g></pattern></defs>
<rect width="100%" height="100%" fill="url(#p)"/></svg>'''


def find_browser():
    names = ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge")
    fixed = (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    found = os.environ.get("CHROME") or next((p for p in map(shutil.which, names) if p), None)
    found = found or next((p for p in fixed if os.path.exists(p)), None)
    if not found or not shutil.which(found):
        raise RuntimeError("Chrome, Chromium, or Edge not found. Set the CHROME variable to its path.")
    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext not found. Install Poppler first.")
    return found


def _cover(config, text, label, span):
    link = config["author_url"]
    return f'''<section class="cover"><div class="ctop">{PATTERN}<div class="cin">
<div class="ckick">{text["subject"]}</div><div class="ctitle">{text["cover_title"]}</div>
<div class="csub">{span}</div><div class="ctag">{text["tagline"]}</div></div></div>
<div class="cbot"><div class="cjenis">{text["book"].upper()}</div><div class="cjsub">{text["audience"]}</div>
<div class="cauthor">{text["compiled_by"]}<br><b>{config["author"]}</b><br><a href="{link}">{link.removeprefix("https://")}</a></div>
<div class="cfoot"><span>{text["edition"]}</span><span>{label}</span></div></div></section>'''


def _toc(text, groups, pages):
    rows = []
    for grade, chapters in groups:
        info = text["grades"][grade]
        rows.append(f'<div class="tk">{text["grade"]} {grade} ({info["level"]}) · {info["theme"]}</div>')
        for number, name in text["semesters"].items():
            items = "".join(
                f'<div class="ti"><span class="tn">{c.listing}</span><span class="dots"></span>'
                f'<span class="tp">{pages.get(c.marker, "–")}</span></div>'
                for c in chapters if c.semester == number)
            if items:
                rows.append(f'<div class="ts">{name}</div>{items}')
    return (f'<section class="pb toc"><h1>{text["contents"]}</h1><p class="small">{text["contents_note"]}</p>'
            f'{"".join(rows)}</section>')


def _document(config, edition, groups, pages, root, theme):
    text = edition.text
    if len(groups) == 1:
        grade = groups[0][0]
        info, name = text["grades"][grade], f"{text['grade']} {grade}"
        label, span = f"{name} ({info['level']}) · {info['theme']}", f"{name} · {info['level']}"
    else:
        label, span = text["complete"], text["complete_range"]
    body = _cover(config, text, label, span)
    body += "".join(f'<section class="pb front"><h1>{page.title}</h1>{page.body}</section>' for page in edition.front)
    body += _toc(text, groups, pages)
    for grade, chapters in groups:
        info = text["grades"][grade]
        extra = sum(c.semester == 3 for c in chapters)
        count = f"{len(chapters) - extra} {text['chapters']}" + (f" + {extra} {text['deepenings']}" if extra else "")
        body += (f'<section class="pb divider"><div class="dv"><div class="dk">{info["level"]} · {info["theme"]} · {count}</div>'
                 f'<div class="dt">{text["grade"]} {grade}</div></div></section>')
        for chapter in chapters:
            head = chapter.header().replace('<div class="head">', f'<div class="head"><span class="mk">[[{chapter.marker}]]</span>', 1)
            body += f'<section class="bab pb">{head}{chapter.body}</section>'
    body = locate_images(body, (root / "images").resolve().as_uri())
    base = theme.resolve().as_uri()
    foot = f"{text['title']} · {text['book']} · {config['author']} ({config['author_url']})"
    return (f'<!DOCTYPE html><html lang="{edition.language}"><head><meta charset="utf-8">'
            f'<title>{text["title"]} - {text["book"]} - {label}</title>'
            f'<link rel="stylesheet" href="{base}/font.css"><link rel="stylesheet" href="{base}/print.css">'
            f'<style>:root {{ --foot: "{foot}"; --page: "{text["page"]} "; }}</style></head><body>{body}</body></html>')


def _print(browser, html, target, work):
    source = work / "book.html"
    source.write_text(html, encoding="utf-8")
    target.unlink(missing_ok=True)
    done = subprocess.run(
        [browser, "--headless=new", *(["--no-sandbox"] if os.environ.get("CI") else []), "--disable-gpu", "--no-first-run", f"--user-data-dir={work / 'profile'}",
         "--no-pdf-header-footer", f"--print-to-pdf={target}", source.as_uri()],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if not target.exists() or not target.stat().st_size:
        raise RuntimeError(f"could not print {target.name}: {done.stderr[-500:]}")


def _find_pages(target):
    text = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(target), "-"], capture_output=True,
                          encoding="utf-8", check=True).stdout
    pages = {}
    for number, page in enumerate(text.split("\f"), 1):
        for marker in re.findall(r"\[\[(M-K\d+S\dB\d\d)\]\]", page):
            pages.setdefault(marker, number)
    return pages


def _make(config, edition, groups, root, theme, target, browser):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        work, pages = Path(folder), {}
        for _ in range(4):
            _print(browser, _document(config, edition, groups, pages, root, theme), target, work)
            found = _find_pages(target)
            if found == pages:
                break
            pages = found
        else:
            raise RuntimeError(f"page numbers in {target.name} did not settle")
    missing = [c.marker for _, chapters in groups for c in chapters if c.marker not in pages]
    if missing:
        raise RuntimeError(f"chapters missing from {target.name}: {', '.join(missing)}")
    return target


def build_pdfs(config, editions, root, theme, out):
    folder = (out / "pdf").resolve()
    folder.mkdir(parents=True, exist_ok=True)
    browser, jobs = find_browser(), []
    for edition in editions:
        jobs.append((edition, edition.groups, folder / pdf_name(edition.language)))
        jobs += [(edition, [group], folder / pdf_name(edition.language, group[0])) for group in edition.groups]
    with ThreadPoolExecutor(max_workers=2) as pool:
        return list(pool.map(lambda job: _make(config, job[0], job[1], root, theme, job[2], browser), jobs))
