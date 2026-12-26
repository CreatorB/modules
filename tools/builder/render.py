import html
import re

from markdown_it import MarkdownIt

from .errors import ContentError


OPEN = re.compile(r"^:::[ \t]*([a-z-]+)(?:[ \t]+(.*))?$")
CLOSE = re.compile(r"^:::[ \t]*$")
FENCE = re.compile(r"^ {0,3}(`{3,}(?=[^`]*$)|~{3,})")
SPLIT = re.compile(r"^\+\+\+(?:[ \t]+(.*))?$")
SINGLE_P = re.compile(r"\A<p>((?:(?!</?p[ >]).)*)</p>\s*\Z", re.S)
BOX_CLASS = {"note": "box", "warning": "box warn", "adab": "box adab"}


def _fence(self, tokens, idx, options, env):
    return f'<pre class="code">{html.escape(tokens[idx].content.rstrip(chr(10)))}</pre>\n'


def _tag(name):
    return lambda self, tokens, idx, options, env: name


def _parser():
    md = MarkdownIt("commonmark", {"html": True}).enable("table")
    rules = {
        "strong_open": "<b>", "strong_close": "</b>", "em_open": "<i>", "em_close": "</i>",
        "thead_open": "", "thead_close": "", "tbody_open": "", "tbody_close": "",
    }
    for name, value in rules.items():
        md.add_render_rule(name, _tag(value))
    md.add_render_rule("fence", _fence)
    return md


MD = _parser()


def inline(text):
    return MD.renderInline(text.strip())


def _parts(lines, offset):
    parts, current, title, start, depth, fence = [], [], None, offset, 0, None
    for number, line in enumerate(lines, offset + 1):
        previous, fence = fence, _next_fence(line, fence)
        literal = previous or fence
        split = SPLIT.match(line) if not literal and depth == 0 else None
        if split:
            parts.append((title, current, start))
            title, current, start = split.group(1) or "", [], number
            continue
        if not literal:
            depth += 1 if OPEN.match(line) else -1 if CLOSE.match(line) else 0
        current.append(line)
    parts.append((title, current, start))
    return parts


def _halves(name, lines, line_no):
    parts = _parts(lines, line_no)
    if len(parts) != 2 or parts[1][0]:
        raise ContentError(f"line {line_no}: '::: {name}' needs exactly one '+++' separator line")
    return [(body, start) for _, body, start in parts]


def _next_fence(line, fence):
    found = FENCE.match(line)
    if not found:
        return fence
    if fence is None:
        return found.group(1)
    closes = found.group(1).startswith(fence) and line.strip() == found.group(1).strip()
    return None if closes else fence


def _unwrap(body):
    found = SINGLE_P.match(body)
    return found.group(1) if found else body


def _widths(table, widths, line_no):
    count = len(re.findall(r"<th[ >]", table))
    if len(widths) != count:
        raise ContentError(f"line {line_no}: {len(widths)} widths given for {count} columns")
    cells = iter(widths)

    def style(found):
        width, align = next(cells), found.group(1)
        rules = ([] if width == "-" else [f"width:{width}"]) + ([align] if align else [])
        return f'<th style="{";".join(rules)}">' if rules else "<th>"

    return re.sub(r'<th(?: style="([^"]*)")?>', style, table)


def _directive(name, arg, lines, line_no):
    arg = (arg or "").strip()
    if name in BOX_CLASS:
        body = _unwrap(_blocks(lines, line_no))
        return f'<div class="{BOX_CLASS[name]}"><div class="t">{inline(arg)}</div>{body}</div>'
    if name == "split":
        halves = _halves(name, lines, line_no)
        return '<div class="two">' + "".join(f"<div>{_blocks(body, start)}</div>" for body, start in halves) + "</div>"
    if name == "columns":
        (_, before, _), *parts = _parts(lines, line_no)
        if not parts or any(line.strip() for line in before) or not all(title for title, _, _ in parts):
            raise ContentError(f"line {line_no}: every column in '::: columns' must start with '+++ Title'")
        widths = arg.split() or ["-"] * len(parts)
        head = _widths("".join(f"<th>{inline(title)}</th>" for title, _, _ in parts), widths, line_no)
        cells = "".join(
            f'<td data-label="{html.escape(html.unescape(re.sub("<[^>]+>", "", inline(title))))}">'
            f"{_unwrap(_blocks(body, start))}</td>" for title, body, start in parts)
        return f'<table class="columns"><tr>{head}</tr><tr>{cells}</tr></table>'
    if name == "table":
        return _widths(_blocks(lines, line_no), arg.split(), line_no)
    if name == "steps":
        if any(line.strip() and not line.startswith("- ") for line in lines):
            raise ContentError(f"line {line_no}: '::: steps' may only contain '- ' lines")
        steps = [inline(line[2:]) for line in lines if line.startswith("- ")]
        arrow = '<div class="farrow">→</div>'
        return '<div class="flow">' + arrow.join(f'<div class="fbox">{s}</div>' for s in steps) + "</div>"
    if name == "figure":
        return f'<div class="shot">[Screenshot: {inline(" ".join(lines))}]</div>'
    if name == "small":
        return f'<p class="small">{inline(" ".join(lines))}</p>'
    if name == "answers":
        return f'<div class="lmk">{inline(" ".join(lines))}</div>'
    if name == "verse":
        if not arg:
            raise ContentError(f"line {line_no}: '::: verse' needs a reference")
        arabic, meaning = (inline(" ".join(body)) for body, _ in _halves(name, lines, line_no))
        return (f'<div class="arab">{arabic}</div><p class="small" style="text-align:center">'
                f'<i>"{meaning}"</i> ({inline(arg)})</p>')
    raise ContentError(f"line {line_no}: unknown block '::: {name}'")


def _blocks(lines, offset=0):
    out, plain, inner = [], [], []
    depth, fence, fence_line, opened = 0, None, 0, None

    def flush():
        if any(line.strip() for line in plain):
            out.append(MD.render("\n".join(plain)))
        plain.clear()

    for number, line in enumerate(lines, offset + 1):
        previous = fence
        fence = _next_fence(line, fence)
        literal = previous or fence
        start = None if literal else OPEN.match(line)
        end = None if literal else CLOSE.match(line)
        if line.lstrip().startswith(":::") and not literal and not start and not end:
            raise ContentError(f"line {number}: malformed ':::' block, it must start at the beginning of the line")
        if SPLIT.match(line) and not literal and not depth:
            raise ContentError(f"line {number}: '+++' only works inside split, columns, and verse blocks")
        if fence and not previous:
            fence_line = number
        if start:
            depth += 1
            if depth == 1:
                flush()
                opened, inner = (start.group(1), start.group(2), number), []
                continue
        elif end:
            depth -= 1
            if depth < 0:
                raise ContentError(f"line {number}: closing ':::' without an opening block")
            if depth == 0:
                name, arg, start_line = opened
                out.append(_directive(name, arg, inner, start_line))
                continue
        (inner if depth else plain).append(line)
    if fence:
        raise ContentError(f"line {fence_line}: code block is not closed")
    if depth:
        raise ContentError(f"line {opened[2]}: block '::: {opened[0]}' is not closed")
    flush()
    return "".join(out)


def render(text, offset=0):
    return _blocks(text.splitlines(), offset)
