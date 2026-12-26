import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from .errors import ContentError
from .render import render
from .safe_html import clean

STATUS = ("core", "enrichment", "deepening")
TEXT = ("title", "status", "strand")
NUMBERS = ("grade", "semester", "number")
OPTIONAL = ("combine_with", "prerequisite", "theory", "practicum")
LINK = re.compile(r"https://[\w./-]+")
IGNORED = ("desktop.ini", ".DS_Store", "Thumbs.db")
IMAGE = re.compile(r"[\w-]+\.(?:png|jpe?g|webp)", re.I)
TEACHER_ONLY = re.compile(
    r"khusus guru|kunci dan rubrik|kunci jawaban|lembar santri|jangan dibagikan ke santri"
    r"|teacher only|answer keys? and rubrics?|student sheets?\b|do not distribute to santri"
    r"|(?:^|\n) *#+ *(?:bank soal|kuis|rubrik|kunci|soal\b|question bank|quick quiz|quiz|rubric|answer key)"
    r"|(?:^|\n) *(?:bank soal dan kunci|question bank and answer key) *(?:\n|$)", re.I)


@dataclass
class Page:
    path: Path
    title: str
    body: str
    images: list

    @property
    def slug(self):
        return self.path.stem


@dataclass
class Chapter(Page):
    meta: dict
    text: dict

    @property
    def grade(self):
        return self.meta["grade"]

    @property
    def semester(self):
        return self.meta["semester"]

    @property
    def order(self):
        return self.semester, self.meta["number"]

    @property
    def marker(self):
        return f"M-K{self.grade}S{self.semester}B{self.meta['number']:02d}"

    @property
    def label(self):
        return f"{self.text['deepening' if self.semester == 3 else 'chapter']} {self.meta['number']}"

    @property
    def listing(self):
        return f"{self.text['status'][self.meta['status']][0]} {self.label}. {self.title}"

    def header(self):
        meta, text = self.meta, self.text
        semester = "" if self.semester == 3 else f"{text['semesters'][self.semester]} · "
        badges = [text["status"][meta["status"]]]
        if meta.get("combine_with"):
            badges.append(f"{text['combine_with']} {meta['combine_with']}")
        badges.append(f"{text['strand']}: {meta['strand']}")
        rows = [(text[key], meta.get(key, text[f"{key}_plan"])) for key in ("theory", "practicum")]
        if meta.get("prerequisite"):
            rows.append((text["prerequisite"], meta["prerequisite"]))
        spans = "".join(f"<span>{badge}</span>" for badge in badges)
        table = "".join(f"<tr><td><b>{name}</b></td><td>{value}</td></tr>" for name, value in rows)
        return (f'<div class="head"><div class="kicker">{text["book"]} · {text["grade"]} {self.grade} · {semester}{self.label}</div>'
                f'<h1>{self.title}</h1><div class="badges">{spans}</div><table class="alok">{table}</table></div>')


@dataclass
class Edition:
    language: str
    text: dict
    front: list
    chapters: list

    @property
    def groups(self):
        grades = sorted({c.grade for c in self.chapters})
        return [(g, [c for c in self.chapters if c.grade == g]) for g in grades]


def _read_yaml(text, path):
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        where = f" near line {mark.line + 2}" if mark else ""
        raise ContentError(f"{path}: invalid metadata{where}. Put quotes around text that contains a colon") from error
    if not isinstance(data, dict):
        raise ContentError(f"{path}: metadata must be 'name: value' pairs")
    return data


def _check_meta(meta, path, front):
    text, numbers, optional = (("title",), (), ()) if front else (TEXT, NUMBERS, OPTIONAL)
    unknown = set(meta) - {*text, *numbers, *optional}
    if unknown:
        raise ContentError(f"{path}: unknown metadata: {', '.join(sorted(map(str, unknown)))}")
    for key in text:
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise ContentError(f"{path}: metadata '{key}' must be text")
    for key in numbers:
        if type(meta.get(key)) is not int or not 1 <= meta[key] <= 99:
            raise ContentError(f"{path}: metadata '{key}' must be a number")
    if not front and (meta["status"] not in STATUS or meta["semester"] not in (1, 2, 3)):
        raise ContentError(f"{path}: unknown status or semester")
    return {key: value if key in numbers else clean(str(value))[0] for key, value in meta.items()}


def _check_teacher_text(text, path):
    plain = re.sub(r"<[^>]*>|[*_`~\\]", "", text)
    plain = re.sub(r"[^\S\n]+", " ", plain)
    if TEACHER_ONLY.search(plain) or TEACHER_ONLY.search(re.sub(r"\s+", " ", plain)):
        raise ContentError(f"{path}: contains quiz or teacher-only text, which must stay out of this public repo")


def load_page(path, text, front=False):
    try:
        source = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as error:
        raise ContentError(f"{path}: save the file as UTF-8") from error
    found = re.match(r"\A---\n(.*?)\n---\n", source, re.S)
    if not found:
        raise ContentError(f"{path}: the '---' metadata block at the top is missing")
    _check_teacher_text(source, path)
    try:
        meta = _check_meta(_read_yaml(found.group(1), path), path, front)
        body, images = clean(render(source[found.end():], source[:found.end()].count("\n")))
    except ContentError as error:
        message = str(error)
        raise ContentError(message if message.startswith(str(path)) else f"{path}: {message}") from error
    if front:
        return Page(path, meta["title"], body, images)
    absent = [name for name in text["sections"]
              if (f"<h2>{name}" if name.endswith(" ") else f"<h2>{name}</h2>") not in body]
    if absent:
        raise ContentError(f"{path}: missing required heading: {', '.join('## ' + name.strip() for name in absent)}")
    return Chapter(path, meta["title"], body, images, meta, text)


def _check_files(root, languages):
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ContentError(f"{path}: symbolic links are not allowed")
        if path.is_dir() or path.name in IGNORED:
            continue
        parts = path.relative_to(root).parts
        page = (len(parts) == 3 and parts[0] in languages and re.fullmatch(r"grade-\d\d|front", parts[1])
                and re.fullmatch(r"[a-z0-9-]+\.md", parts[2]))
        image = len(parts) == 2 and parts[0] == "images" and IMAGE.fullmatch(parts[1])
        if not (page or image or parts == ("module.yml",)):
            raise ContentError(f"{path}: unexpected file, ict/ only holds chapters, front pages, images, and module.yml")


def _clean_config(value):
    if isinstance(value, dict):
        return {key: _clean_config(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_clean_config(item) for item in value]
    return clean(value)[0] if isinstance(value, str) else value


def _load_config(path):
    config = _read_yaml(path.read_text(encoding="utf-8-sig"), path)
    try:
        config = _clean_config(config)
    except ContentError as error:
        raise ContentError(f"{path}: {error}") from error
    for key in ("author_url", "repo", "site"):
        if not LINK.fullmatch(str(config.get(key))):
            raise ContentError(f"{path}: '{key}' must be an https link")
    return config


def load_module(root):
    config = _load_config(root / "module.yml")
    _check_files(root, config["languages"])
    editions = []
    for language, text in config["languages"].items():
        front = [load_page(p, text, True) for p in sorted((root / language / "front").glob("*.md"))]
        chapters = sorted((load_page(p, text) for p in (root / language).glob("grade-*/*.md")), key=lambda c: (c.grade, c.order))
        seen = {}
        for chapter in chapters:
            if chapter.grade not in text["grades"] or chapter.path.parent.name != f"grade-{chapter.grade:02d}":
                raise ContentError(f"{chapter.path}: grade does not match its folder")
            if chapter.marker in seen:
                raise ContentError(f"{chapter.path}: same chapter number as {seen[chapter.marker]}")
            seen[chapter.marker] = chapter.path
        for page in front + chapters:
            for image in page.images:
                if not (root / image).is_file():
                    raise ContentError(f"{page.path}: image ict/{image} not found")
        if not chapters:
            raise ContentError(f"{root / language}: no chapters yet")
        editions.append(Edition(language, text, front, chapters))
    return config, editions
