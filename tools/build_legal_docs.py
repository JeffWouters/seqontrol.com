#!/usr/bin/env python3
"""Build /legal/: the service agreement, DPA, sub-processor list and privacy statement, EN and NL.

THE WORDING IS NOT WRITTEN HERE. The eight Markdown files in tools/legal_src/ are verbatim copies of
the documents the owner and a Dutch lawyer approved (kept with the platform under docs/legal/). This
script only converts them to HTML: it never adds, drops or rewords a sentence of the legal text. A
change to a document is a new version of that document, approved the same way, copied over the file
in tools/legal_src/, and this script re-run. Never edit the generated pages under legal/: like every
other generated page here, they are rewritten whole on the next run.

Set SEQONTROL_LEGAL_SRC to the approved source folder to make the run fail when a copy here differs
from the approved file, byte for byte after line endings are normalised.

The Markdown is the small subset those documents use: # and ## headings, numbered clause paragraphs
("1.1 ..."), "-" and "1." lists with indented continuation lines, pipe tables, ---, **bold**,
*italic*, and bare URLs and e-mail addresses. Anything else fails the build rather than shipping as
literal Markdown.

Every section heading gets id="section-N" (annexes id="annex-N") and every clause paragraph
id="clause-N-M", the same in both languages because the clause numbers are, so
legal/dpa.html#clause-8-3 and legal/nl/dpa.html#clause-8-3 are the same clause.

Run: python tools/build_legal_docs.py   (after build_guides.py, before build_nav.py)
"""
from __future__ import annotations

import html
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _chrome import chrome  # noqa: E402
from build_seo import META  # noqa: E402
from build_legal import SIGNUP  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "legal_src")

# page slug -> source file stem. The page names are the site's; the file names are the documents'.
DOCS = [
    ("service-agreement", "service-agreement"),
    ("dpa", "dpa"),
    ("subprocessors", "subprocessors"),
    ("privacy", "privacy-statement"),
]

LANGS = {
    "en": dict(dir="legal", suffix=".md", lang="en", eyebrow="Legal", index_label="Legal",
               other="nl", other_label="Nederlandse versie", other_lang="nl"),
    "nl": dict(dir="legal/nl", suffix=".nl.md", lang="nl", eyebrow="Juridisch", index_label="Juridisch",
               other="en", other_label="English version", other_lang="en"),
}

INDEX_TEXT = {
    "en": dict(
        h1="Legal documents",
        lede="The documents that govern the SeQontrol service, and how JeffOps handles personal data.",
        website='The <a href="../terms.html">website terms</a> cover this website only. Earlier versions are available on request.'),
    "nl": dict(
        h1="Juridische documenten",
        lede="De documenten voor de dienst SeQontrol, en hoe JeffOps met persoonsgegevens omgaat.",
        website='De <a href="../../terms.html" hreflang="en">websitevoorwaarden</a> (Engels) gelden alleen voor deze website. Eerdere versies zijn op verzoek beschikbaar.'),
}


# ------------------------------------------------------------------ Markdown

CLAUSE_RE = re.compile(r"^(\d+(?:\.\d+)+) ")
UL_RE = re.compile(r"^- ")
OL_RE = re.compile(r"^(\d+)\. ")
URL_RE = re.compile(r"https?://[^\s<]+[^\s<.,;:)]")
MAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")


def internal_href(url: str, depth: int) -> str:
    """Links to this site's own pages stay relative, as every internal link here is."""
    up = "../" * depth
    if url.rstrip("/") == SIGNUP.rstrip("/"):
        return SIGNUP
    if url == "https://seqontrol.com/terms":
        return up + "terms.html"
    return url


def inline(text: str, depth: int) -> str:
    """Escape, then apply the inline syntax the documents use."""
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)

    def url(m):
        u = m.group(0)
        # u is already HTML-escaped by inline(): unescape it first so the href is escaped exactly once.
        return f'<a href="{html.escape(internal_href(html.unescape(u), depth))}">{u}</a>'
    out = URL_RE.sub(url, out)
    out = MAIL_RE.sub(lambda m: f'<a href="mailto:{m.group(0)}">{m.group(0)}</a>', out)
    return out


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def heading_id(text: str) -> str:
    m = re.match(r"^(\d+)\. ", text)
    if m:
        return f"section-{m.group(1)}"
    m = re.match(r"^(?:Annex|Bijlage) (\d+)\b", text)
    if m:
        return f"annex-{m.group(1)}"
    return slug(text)


def clause_id(num: str) -> str:
    return "clause-" + num.replace(".", "-")


def table(rows: list[str], depth: int) -> str:
    def cells(line: str) -> list[str]:
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|")):
            raise SystemExit(f"build_legal_docs: malformed table row: {line!r}")
        return [c.strip() for c in line[1:-1].split("|")]

    head = cells(rows[0])
    if not re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", rows[1].strip()):
        raise SystemExit(f"build_legal_docs: table without a separator row: {rows[1]!r}")
    body = [cells(r) for r in rows[2:]]
    out = ['      <div class="table-wrap table-scroll" tabindex="0">', "        <table>",
           "          <thead><tr>" + "".join(f'<th scope="col">{inline(c, depth)}</th>' for c in head)
           + "</tr></thead>", "          <tbody>"]
    for r in body:
        if len(r) != len(head):
            raise SystemExit(f"build_legal_docs: table row has {len(r)} cells, header has {len(head)}: {r!r}")
        rid = f' id="{clause_id(r[0])}"' if re.fullmatch(r"\d+(?:\.\d+)+", r[0]) else ""
        out.append(f"            <tr{rid}>" + "".join(f"<td>{inline(c, depth)}</td>" for c in r) + "</tr>")
    out += ["          </tbody>", "        </table>", "      </div>"]
    return "\n".join(out)


def convert(md: str, depth: int) -> tuple[str, str, str]:
    """Markdown -> (title, version line, body HTML)."""
    lines = md.splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines or not lines[0].startswith("# "):
        raise SystemExit("build_legal_docs: a document must open with its # title")
    title = lines[0][2:].strip()
    i = 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    version = lines[i].strip()
    if not re.match(r"^(Version|Versie) \d", version):
        raise SystemExit(f"build_legal_docs: expected the version line under the title, got {version!r}")
    i += 1

    out: list[str] = []
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("# "):
            raise SystemExit("build_legal_docs: a second # title")
        if line.startswith("### "):
            text = line[4:].strip()
            out.append(f'      <h3 id="{heading_id(text)}">{inline(text, depth)}</h3>')
            i += 1
            continue
        if line.startswith("## "):
            text = line[3:].strip()
            out.append(f'      <h2 id="{heading_id(text)}">{inline(text, depth)}</h2>')
            i += 1
            continue
        if line.strip() == "---":
            out.append("      <hr>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(table(rows, depth))
            continue
        if UL_RE.match(line) or OL_RE.match(line):
            ordered = bool(OL_RE.match(line))
            marker = OL_RE if ordered else UL_RE
            items: list[list[str]] = []
            first_no = int(OL_RE.match(line).group(1)) if ordered else 1
            while i < len(lines) and lines[i].strip():
                cur = lines[i]
                if marker.match(cur):
                    items.append([marker.sub("", cur, count=1)])
                elif cur.startswith(" "):
                    items[-1].append(cur.strip())
                else:
                    raise SystemExit(f"build_legal_docs: unindented line inside a list: {cur!r}")
                i += 1
            tag = "ol" if ordered else "ul"
            start = f' start="{first_no}"' if ordered and first_no != 1 else ""
            out.append(f"      <{tag}{start}>")
            for it in items:
                out.append(f"        <li>{inline(' '.join(it), depth)}</li>")
            out.append(f"      </{tag}>")
            continue
        # A paragraph: every line up to the next blank line.
        para = []
        while i < len(lines) and lines[i].strip():
            if lines[i].startswith(("#", "|")):
                raise SystemExit(f"build_legal_docs: block starts without a blank line before it: {lines[i]!r}")
            para.append(lines[i].strip())
            i += 1
        text = " ".join(para)
        m = CLAUSE_RE.match(text)
        pid = f' id="{clause_id(m.group(1))}"' if m else ""
        out.append(f"      <p{pid}>{inline(text, depth)}</p>")
    return title, version, "\n".join(out) + "\n"


# --------------------------------------------------------------------- pages

def relink(src: str, depth: int) -> str:
    """The chrome is lifted from a root page. Make every relative URL in it right at this depth."""
    up = "../" * depth

    def one(m):
        url = m.group(2)
        if url.startswith(("http://", "https://", "//", "#", "mailto:", "tel:", "data:", "/", "../")):
            return m.group(0)
        return f'{m.group(1)}{up}{url}"'
    return re.sub(r'(\b(?:href|src)=")([^"]+)"', one, src)


def page(rel: str, lang: str, crumb: tuple[str, str] | None, eyebrow: str, h1: str, lede: str,
         body: str, alternate: tuple[str, str, str, str]) -> str:
    """alternate = (lang, relative href, absolute URL, label) of the other-language version."""
    if rel not in META:
        raise SystemExit(f"build_legal_docs: {rel} is not in build_seo.META, so it would ship untitled")
    depth = rel.count("/")
    head_open, after_head, footer = chrome()
    if lang != "en":
        if '<html lang="en"' not in head_open:
            raise SystemExit("build_legal_docs: the donor's <html lang> changed; cannot set the page language")
        head_open = head_open.replace('<html lang="en"', f'<html lang="{lang}"', 1)
        # The header and footer stay in English on a Dutch page; say so to assistive technology.
        after_head = after_head.replace('<header class="site-header">', '<header class="site-header" lang="en">', 1)
        footer = footer.replace('<footer class="site-footer">', '<footer class="site-footer" lang="en">', 1)
    alt_lang, alt_href, alt_abs, alt_label = alternate
    title, desc = META[rel][0], META[rel][1]
    crumb_html = (f'      <p class="breadcrumb"><a href="{crumb[0]}">{crumb[1]}</a></p>\n' if crumb else "")
    shell = relink(head_open + f"<title>{title}</title>\n"
                   + f'<meta name="description" content="{desc}">\n'
                   + f'<link rel="alternate" hreflang="{alt_lang}" href="{alt_abs}">\n'
                   + '<link rel="stylesheet" href="css/styles.css">\n'
                   + after_head, depth)
    return (
        shell
        + '<main id="main">\n\n'
        + '  <section class="hero">\n    <div class="wrap wrap-narrow">\n'
        + crumb_html
        + f'      <span class="eyebrow">{eyebrow}</span>\n'
        + f"      <h1>{h1}</h1>\n"
        + f'      <p class="lede">{lede}</p>\n'
        + f'      <p class="mb0"><a href="{alt_href}" hreflang="{alt_lang}" lang="{alt_lang}">{alt_label}</a></p>\n'
        + "    </div>\n  </section>\n\n"
        + '  <section>\n    <div class="wrap wrap-narrow">\n'
        + body
        + "    </div>\n  </section>\n\n"
        + "</main>\n\n"
        + relink(footer, depth)
        + f'<script src="{"../" * depth}js/site.js"></script>\n</body>\n</html>\n'
    )


# SHA-256 of each approved source (UTF-8, LF line endings): service agreement version 1.5 and privacy statement version 1.5 (both of 23 December 2026), DPA version 1.3 and
# sub-processor list version 1.3, all of 22 December 2026. A changed file fails the build:
# a new version is approved first, then copied here and its hash updated in the same commit.
APPROVED_SHA256 = {
    "dpa.md": "bb896d29a94f718ee19d1ab8840173677a498af5d130768603075f84aa9f2b1f",
    "dpa.nl.md": "44613b77fff4cfb58533f9bac40fd7220ad2481a99b3ebdb4a3c4ca7970071c0",
    "privacy-statement.md": "83c501ee494422af36daffed252a8f4aab3f9084ae61c643e3f62ac41b7efe5b",
    "privacy-statement.nl.md": "331e68c7d0c81afba65380b4fb7ec070cf8d71b0a6802989549008e30bb6243d",
    "service-agreement.md": "5b3e1025f4423d14efc553ed139c68c1a0c07c9a56958c50c409801b0a461eba",
    "service-agreement.nl.md": "fc71455dc45d1ec8c7c25bb65c52c421a95f3033ba3a81ef329670d6a0410835",
    "subprocessors.md": "40f4ddfe46d12090b73493b0c0603a693d60a744d6a392424a4ae1cd43250d0b",
    "subprocessors.nl.md": "3bd5fb4f12b66cb2b6ac8af151672562aed86c689ae9c2d3a8df5587666837c9",
}


def check_sources() -> None:
    import hashlib
    for name, want in APPROVED_SHA256.items():
        text = io.open(os.path.join(SRC, name), encoding="utf-8", newline="").read().replace("\r\n", "\n")
        if hashlib.sha256(text.encode("utf-8")).hexdigest() != want:
            raise SystemExit(f"build_legal_docs: tools/legal_src/{name} is not the approved version (hash differs)")
    approved = os.environ.get("SEQONTROL_LEGAL_SRC")
    if not approved:
        return
    for _slug, stem in DOCS:
        for code in LANGS:
            name = stem + LANGS[code]["suffix"]
            a = io.open(os.path.join(approved, name), encoding="utf-8").read()
            b = io.open(os.path.join(SRC, name), encoding="utf-8").read()
            if a != b:
                raise SystemExit(f"build_legal_docs: tools/legal_src/{name} differs from the approved {name}")
    print("legal sources match", approved)


def build() -> None:
    check_sources()
    for code, L in LANGS.items():
        depth = L["dir"].count("/") + 1
        other = LANGS[L["other"]]
        other_dir_from_here = ("nl/" if code == "en" else "../")
        cards = []
        for page_slug, stem in DOCS:
            md = io.open(os.path.join(SRC, stem + L["suffix"]), encoding="utf-8").read()
            title, version, body = convert(md, depth)
            rel = f'{L["dir"]}/{page_slug}.html'
            alt_abs = f'https://seqontrol.com/{other["dir"]}/{page_slug}.html'
            html_out = page(rel, code, ("index.html", L["index_label"]), L["eyebrow"],
                            inline(title, depth), html.escape(version), body,
                            (other["lang"], other_dir_from_here + page_slug + ".html", alt_abs,
                             L["other_label"]))
            os.makedirs(os.path.join(ROOT, L["dir"]), exist_ok=True)
            io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(html_out)
            print("wrote", rel)
            cards.append(f'        <li><a href="{page_slug}.html">{html.escape(title)}</a> '
                         f'&mdash; {html.escape(version)}</li>')
        t = INDEX_TEXT[code]
        body = ("      <ul>\n" + "\n".join(cards) + "\n      </ul>\n"
                f"      <p>{t['website']}</p>\n")
        rel = f'{L["dir"]}/index.html'
        html_out = page(rel, code, None, L["eyebrow"], t["h1"], t["lede"], body,
                        (other["lang"], other_dir_from_here + "index.html",
                         f'https://seqontrol.com/{other["dir"]}/', L["other_label"]))
        io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(html_out)
        print("wrote", rel)


if __name__ == "__main__":
    build()
