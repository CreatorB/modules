import json
import re
from html import escape, unescape

LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"


def plain(text):
    spaced = re.sub(r"</?(?:p|li|br|div|ul|ol|td|tr|h\d)\b[^>]*>", " ", text)
    return " ".join(unescape(re.sub("<[^>]+>", "", spaced)).split())


def shorten(text, limit=158):
    if len(text) <= limit:
        return text
    return text[:limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:.") + "…"


def summary(body):
    goals = re.search(r"<ol>(.*?)</ol>", body, re.S)
    first = re.search(r"<p>(.*?)</p>", body, re.S)
    if goals:
        return " ".join(plain(item) for item in re.findall(r"<li>(.*?)</li>", goals.group(1), re.S))
    return plain(first.group(1)) if first else ""


def head(site, language, title, description, path, alternates, image, data, kind="article"):
    url = site + path
    tags = [f'<meta name="description" content="{escape(description)}">',
            '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">',
            f'<link rel="canonical" href="{url}">']
    tags += [f'<link rel="alternate" hreflang="{code}" href="{site}{target}">' for code, target in alternates]
    values = {"og:type": kind, "og:title": title, "og:description": description, "og:url": url, "og:image": site + image,
              "og:image:width": "1200", "og:image:height": "630", "og:locale": {"id": "id_ID", "en": "en_US"}.get(language, language)}
    tags += [f'<meta property="{name}" content="{escape(value)}">' for name, value in values.items()]
    tags.append('<meta name="twitter:card" content="summary_large_image">')
    graph = json.dumps({"@context": "https://schema.org", "@graph": data}, ensure_ascii=False).replace("<", "\\u003c")
    tags.append(f'<script type="application/ld+json">{graph}</script>')
    return "\n".join(tags)


def resource(config, language, name, description, url, image, **extra):
    return {"@type": extra.pop("@type", "LearningResource"), "@id": url, "url": url, "name": name, "description": description, "inLanguage": language,
            "image": image, "isAccessibleForFree": True, "license": LICENSE, "learningResourceType": "Textbook",
            "author": {"@type": "Person", "name": config["author"], "url": config["author_url"]}, **extra}


def breadcrumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": number, "name": name, "item": url} for number, (name, url) in enumerate(items, 1)]}


def sitemap(site, pages, files, modified=None):
    modified = modified or {}
    rows = []
    for path, alternates in pages:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{site}{target}"/>' for code, target in alternates)
        stamp = modified.get(path, "")
        lastmod = f"<lastmod>{stamp}</lastmod>" if stamp else ""
        rows.append(f"<url><loc>{site}{path}</loc>{lastmod}{links}</url>")
    rows += [f"<url><loc>{site}{path}</loc></url>" for path in files]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
