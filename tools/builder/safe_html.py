import re
from html import escape
from html.parser import HTMLParser

from .errors import ContentError

VOID = {"br", "hr", "img"}
TAGS = VOID | {"a", "b", "blockquote", "code", "div", "h2", "h3", "h4", "i", "li", "ol", "p", "pre", "span", "sub", "sup",
               "table", "td", "th", "tr", "u", "ul"}
SIZE = r"\d{1,3}(?:\.\d+)?(?:px|pt|%)|0"
STYLE = {
    "width": re.compile(SIZE), "height": re.compile(SIZE), "margin": re.compile(rf"(?:{SIZE})(?: (?:{SIZE})){{0,3}}"),
    "left": re.compile(SIZE), "top": re.compile(SIZE), "right": re.compile(SIZE), "bottom": re.compile(SIZE),
    "font-size": re.compile(r"[12]?\d(?:\.\d+)?(?:px|pt)"), "text-align": re.compile(r"left|right|center"),
}
ATTRS = {
    "class": re.compile(r"[\w -]*"),
    "dir": re.compile(r"rtl|ltr"),
    "start": re.compile(r"\d+"),
    "colspan": re.compile(r"\d+"),
    "rowspan": re.compile(r"\d+"),
    "alt": re.compile(r".*", re.S),
    "title": re.compile(r".*", re.S),
    "data-label": re.compile(r".*", re.S),
    "href": re.compile(r"(?:https?://|#|mailto:).*", re.I),
    "src": re.compile(r"images/[\w-]+\.(?:png|jpe?g|webp)", re.I),
}


def _allowed(name, value):
    if name != "style":
        return name in ATTRS and ATTRS[name].fullmatch(value)
    rules = [rule.partition(":") for rule in value.strip().rstrip(";").split(";")]
    return all(key.strip() in STYLE and STYLE[key.strip()].fullmatch(size.strip()) for key, _, size in rules)


class _Cleaner(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack, self.images = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS:
            raise ContentError(f"HTML tag <{tag}> is not allowed")
        for name, value in attrs:
            if not _allowed(name, value or ""):
                raise ContentError(f'attribute {name}="{value}" on <{tag}> is not allowed')
        if tag == "img":
            values = dict(attrs)
            if not values.get("src") or not values.get("alt"):
                raise ContentError("an image needs a description and a path, for example: ![Lab CPU](images/lab-cpu.png)")
            self.images.append(values["src"])
        self.out.append(f"<{tag}" + "".join(f' {n}="{escape(v or "")}"' for n, v in attrs) + ">")
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        if tag not in VOID:
            raise ContentError(f"<{tag}/> is not allowed")
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack.pop() != tag:
            raise ContentError(f"closing tag </{tag}> has no match")
        self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(escape(data, quote=False))

    def _reject(self, data):
        raise ContentError("HTML comments and declarations are not allowed")

    handle_comment = handle_decl = handle_pi = unknown_decl = _reject


def locate_images(body, base):
    return re.sub(r'(<img[^>]* src=")images/', lambda found: f"{found.group(1)}{base}/", body)


def clean(source):
    cleaner = _Cleaner()
    cleaner.feed(source)
    cleaner.close()
    if cleaner.stack:
        raise ContentError(f"tag <{cleaner.stack[-1]}> is not closed")
    return "".join(cleaner.out), cleaner.images
