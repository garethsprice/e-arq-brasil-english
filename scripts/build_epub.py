#!/usr/bin/env python3
"""Build EPUB 3 editions of the e-ARQ Brasil translation from the Antora site output.

Run `npm run build` first; this reads build/site/*.html in nav.adoc order.

Editions (written to dist/):
  e-arq-brasil-v2-en.epub     English only
  e-arq-brasil-v2-en-pt.epub  bilingual: each Portuguese block follows its English block

Every Mermaid diagram (pre.mermaid on any page) is rendered to PNG with headless Chrome,
using the site's own Mermaid set-up from partials/mermaid.adoc, and cached in
build/epub-diagrams/ keyed on the diagram source. A diagram too big to read on a phone
(the annex's entity-relationship model) is shown whole and then again in a grid of
enlarged, overlapping pieces. A Mermaid timeline becomes a plain list.

Usage: build_epub.py [--force-diagrams] [--bilingual] [--send DEVICE]
(English only by default; --bilingual also builds the EN | PT edition;
--send pushes the built files to a tailnet device with Taildrop.)
"""
import hashlib
import html
import math
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import zipfile
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'build/site'
NAV = ROOT / 'docs/modules/ROOT/nav.adoc'
MERMAID = ROOT / 'docs/modules/ROOT/partials/mermaid.adoc'
DIAGRAMS = ROOT / 'build/epub-diagrams'
DIST = ROOT / 'dist'
CHROME = shutil.which('google-chrome') or shutil.which('chromium')

TITLE = 'e-ARQ Brasil'
SUBTITLE = 'Requirements Model for Computerised Archival Records Management Systems'
FULL_TITLE = f'{TITLE}: {SUBTITLE} (version 2)'
CREATOR = 'CONARQ (Conselho Nacional de Arquivos)'
PT_TITLE = 'e-ARQ Brasil: Modelo de Requisitos para Sistemas Informatizados de Gestão Arquivística de Documentos'
BOOK_ID = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'e-arq-brasil-v2-english-translation'))
BODY_START = '00-prefacio'  # first page of the standard itself (EPUB landmark)
ADDED_PAGES = ['00-introducao-do-tradutor', '00-sobre-a-traducao', '00-mapas-conceituais']
VOID = {'br', 'img', 'hr', 'col', 'wbr', 'input', 'meta', 'link', 'source'}
KEEP_ATTRS = {'id', 'class', 'href', 'src', 'alt', 'title', 'lang', 'colspan', 'rowspan', 'start',
              'type', 'style', 'reversed'}
OBLIGATION = {'ob-o': 'mandatory', 'ob-ad': 'highly desirable', 'ob-f': 'optional'}
OBLIGATION_PT = {'ob-o': 'obrigatório', 'ob-ad': 'altamente desejável', 'ob-f': 'facultativo'}

# Diagrams are screenshotted at SCALE x their natural (CSS pixel) size. Ordinary ones are
# then scaled to at most MAX_W pixels wide. One wider than SPLIT_W CSS px would have
# unreadably small text on a phone, so it is also cut into a grid of overlapping pieces of
# about PIECE_W x PIECE_H CSS px, each shown at full resolution after the whole diagram.
SCALE = 2
MAX_W = 1600
SPLIT_W = 1400
PIECE_W, PIECE_H = 520, 950
MAX_PX = 4_000_000  # largest image some reading systems take (Apple Books guideline)


# ---------------------------------------------------------------- navigation

def read_nav():
    """nav.adoc -> list of (label, file-stem or None, children)."""
    tree, group = [], None
    for line in NAV.read_text(encoding='utf-8').splitlines():
        line = line.rstrip()
        if not line:
            continue
        if line.startswith('.'):
            group = (line[1:].strip(), None, [])
            tree.append(group)
            continue
        m = re.match(r'^(\*+)\s+(?:xref:([\w.-]+)\.adoc\[(.*)\]|(.*))$', line)
        if not m:
            continue
        depth, stem, label, plain = len(m.group(1)), m.group(2), m.group(3), m.group(4)
        item = (label or plain, stem, [])
        if stem == 'index':
            continue
        parent = group[2] if group else tree
        if depth == 2:
            parent[-1][2].append(item)
        else:
            parent.append(item)
    return tree


def flatten(items):
    for label, stem, kids in items:
        if stem:
            yield stem
        yield from flatten(kids)


def labels(items, out=None):
    out = {} if out is None else out
    for label, stem, kids in items:
        if stem:
            out[stem] = label
        labels(kids, out)
    return out


# ---------------------------------------------------------------- diagrams

def mermaid_script():
    """The site's Mermaid module script, with fit-to-container turned off so each diagram
    renders at its natural size, and reporting the rendered size in the page title."""
    src = MERMAID.read_text(encoding='utf-8')
    script = re.search(r'<script type="module">(.*?)</script>', src, re.S).group(1)
    script, n = re.subn(r'mermaid\.initialize\((\{.*?\n\s*\})\);', r'mermaid.initialize(fix(\1));', script,
                        count=1, flags=re.S)
    if not n:
        sys.exit(f'cannot find mermaid.initialize in {MERMAID}')
    fix = ("const fix = c => { for (const k of ['flowchart','mindmap','pie','xyChart','timeline','er',"
           "'sequence','class','state','gantt','journey']) "
           "c[k] = Object.assign({}, c[k], {useMaxWidth: false}); return c; };")
    script = script.replace("mermaid.esm.min.mjs';", "mermaid.esm.min.mjs';\n" + fix, 1)
    # some layouts (mindmap) draw outside the declared viewBox: grow it to fit the drawing
    script += '''
const svg = document.querySelector('pre.mermaid svg');
if (svg) {
  const b = svg.getBBox(), v = svg.viewBox.baseVal, p = 8;
  const x0 = Math.min(v.x, b.x - p), y0 = Math.min(v.y, b.y - p);
  const x1 = Math.max(v.x + v.width, b.x + b.width + p), y1 = Math.max(v.y + v.height, b.y + b.height + p);
  svg.setAttribute('viewBox', `${x0} ${y0} ${x1 - x0} ${y1 - y0}`);
  svg.setAttribute('width', x1 - x0); svg.setAttribute('height', y1 - y0);
  svg.style.maxWidth = 'none';
  document.title = 'size ' + Math.ceil(x1 - x0) + ' ' + Math.ceil(y1 - y0);
}
'''
    return script


def chrome(args, timeout=120):
    with tempfile.TemporaryDirectory(prefix='epub-chrome-') as prof:
        return subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                               '--no-first-run', '--no-default-browser-check', f'--user-data-dir={prof}',
                               '--virtual-time-budget=20000'] + args,
                              check=True, capture_output=True, text=True, timeout=timeout)


class Diagrams:
    """Render Mermaid sources to PNG on demand, cached by source hash."""

    def __init__(self, force=False):
        self.force, self.script = force, None
        self.done = {}

    def render(self, src):
        """Mermaid source -> list of PNG paths: the whole diagram, then any enlarged pieces
        (named mmd-KEY-rRcC.png for row R, column C)."""
        if src in self.done:
            return self.done[src]
        if self.script is None:
            if not CHROME:
                sys.exit('need google-chrome or chromium to render the diagrams')
            self.script = mermaid_script()
            DIAGRAMS.mkdir(parents=True, exist_ok=True)
        key = hashlib.sha1(f'{SPLIT_W}|{PIECE_W}|{PIECE_H}|{MAX_W}|{MAX_PX}|{src}|{self.script}'
                           .encode()).hexdigest()[:12]
        png = DIAGRAMS / f'mmd-{key}.png'
        pieces = sorted(DIAGRAMS.glob(f'mmd-{key}-r*c*.png'),
                        key=lambda p: tuple(map(int, re.search(r'-r(\d+)c(\d+)$', p.stem).groups())))
        if png.exists() and not self.force:
            self.done[src] = [png] + pieces
            return self.done[src]
        for p in pieces:
            p.unlink()
        page = DIAGRAMS / f'mmd-{key}.html'
        page.write_text(
            '<!doctype html><meta charset="utf-8"><title>-</title><style>body{margin:24px;background:#fff}'
            'pre{margin:0;font-family:inherit}</style>'
            f'<pre class="mermaid">\n{html.escape(src)}</pre><script type="module">{self.script}</script>',
            encoding='utf-8')
        for _ in range(3):  # Mermaid comes from a CDN, which now and then is slow to answer
            m = re.search(r'<title>size (\d+) (\d+)</title>', chrome(['--dump-dom', page.as_uri()]).stdout)
            if m:
                break
        else:
            sys.exit(f'diagram {key} did not render (Mermaid error?):\n{src[:300]}')
        w, h = int(m.group(1)), int(m.group(2))
        chrome([f'--force-device-scale-factor={SCALE}', f'--window-size={w + 120},{h + 120}',
                f'--screenshot={png}', page.as_uri()], timeout=240)
        im = Image.open(png).convert('RGB')
        box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
        if not box or box[2] >= im.width - 2 or box[3] >= im.height - 2:
            png.unlink()
            sys.exit(f'diagram {key} rendered blank or clipped by the window')
        pad = 24
        im = im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0),
                      min(box[2] + pad, im.width), min(box[3] + pad, im.height)))
        pieces = []
        if w > SPLIT_W:
            cols = math.ceil(w / PIECE_W)
            rows = 1 if h <= PIECE_H * 1.3 else round(h / PIECE_H)
            pieces = self.split(im, key, rows, cols)
            # the overview: sharper than usual, for readers that zoom images
            im = shrink(im.resize((min(im.width, 2 * MAX_W), round(im.height * min(im.width, 2 * MAX_W) / im.width)),
                                  Image.LANCZOS), MAX_PX)
        elif im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        im.save(png, optimize=True)
        print(f'  rendered diagram {key}: {w}x{h} CSS px -> {im.width}x{im.height}'
              + (f' + {len(pieces)} pieces' if pieces else ''))
        self.done[src] = [png] + pieces
        return self.done[src]

    @staticmethod
    def split(im, key, rows, cols):
        """Cut a big diagram into a grid of overlapping pieces, moving each cut to the
        emptiest nearby line so that boxes are sliced as little as possible. Pieces with
        next to nothing in them are left out."""
        ink = im.convert('L').point(lambda v: 255 if v < 235 else 0)
        col_ink = ink.resize((im.width, 1), Image.BOX).tobytes()
        row_ink = ink.resize((1, im.height), Image.BOX).tobytes()

        def cuts(n, size, profile):
            step = size / n
            out = [0]
            for i in range(1, n):
                t = round(i * step)
                lo, hi = max(t - round(step * .15), 1), min(t + round(step * .15), size - 1)
                out.append(min(range(lo, hi), key=lambda x: (profile[x], abs(x - t))))
            return out + [size], round(step * .08)
        xs, ox = cuts(cols, im.width, col_ink)
        ys, oy = cuts(rows, im.height, row_ink)
        out = []
        for r in range(rows):
            for c in range(cols):
                box = (max(xs[c] - ox, 0), max(ys[r] - oy, 0),
                       min(xs[c + 1] + ox, im.width), min(ys[r + 1] + oy, im.height))
                piece = im.crop(box)
                share = ink.crop(box).resize((1, 1), Image.BOX).tobytes()[0] / 255
                if share < .004:
                    continue
                p = DIAGRAMS / f'mmd-{key}-r{r + 1}c{c + 1}.png'
                shrink(piece, MAX_PX).save(p, optimize=True)
                out.append(p)
        return out


def shrink(im, max_px):
    if im.width * im.height <= max_px:
        return im
    f = (max_px / (im.width * im.height)) ** .5
    return im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)


def timeline_list(src):
    """A Mermaid timeline as a list: a wide timeline image is unreadable on a phone."""
    parts, when = [], ''
    for line in src.splitlines()[1:]:
        s = line.strip()
        if not s or s.startswith('%%'):
            continue
        if s.startswith('title '):
            parts.append(f'<p class="tl-title"><b>{html.escape(s[6:])}</b></p>')
            continue
        if s.startswith('section '):
            parts.append(f'<h4>{html.escape(s[8:])}</h4>')
            continue
        bits = [b.strip() for b in s.split(':')]
        if bits[0]:
            when = bits[0]
        for what in bits[1:]:
            what = html.escape(what).replace('&lt;br/&gt;', ' ').replace('&lt;br&gt;', ' ')
            parts.append(f'<p class="tl"><b>{html.escape(when)}</b> {what}</p>')
    return '<div class="timeline">' + ''.join(parts) + '</div>'


# ---------------------------------------------------------------- HTML -> XHTML

def classes(attrs):
    return set((dict(attrs).get('class') or '').split())


class Converter(HTMLParser):
    def __init__(self, stems, bilingual, diagrams):
        super().__init__(convert_charrefs=True)
        self.stems, self.bilingual, self.diagrams = stems, bilingual, diagrams
        self.out, self.stack, self.skip = [], [], 0
        self.mermaid = None  # source text being captured from a pre.mermaid
        self.head_text, self.in_head, self.noalt, self.pt = '', False, 0, 0

    def emit(self, s):
        if not self.skip:
            self.out.append(s)

    def handle_starttag(self, tag, attrs):
        cls = classes(attrs)
        a = dict(attrs)
        if self.skip:
            if tag not in VOID:
                self.skip += 1
            return
        drop = (
            (tag == 'a' and 'anchor' in cls)
            or (tag == 'nav' and 'pagination' in cls)
            or tag == 'script'
            or (not self.bilingual and ('pt' in cls and 'openblock' in cls or 'fn-pt' in cls))
        )
        if tag == 'pre' and 'mermaid' in cls:
            self.mermaid = []
            drop = True
        if drop:
            if tag not in VOID:
                self.skip = 1
            return
        if tag in ('h2', 'h3', 'h4'):
            self.in_head, self.head_text = True, ''
        if self.in_head and not self.noalt and (tag == 'sup' or 'h-pt' in cls):
            self.noalt = len(self.stack) + 1
        keep = []
        for k, v in attrs:
            if k not in KEEP_ATTRS or v is None:
                continue
            if k == 'href':
                v = self.fix_href(v)
                if v is None:
                    continue
            keep.append((k, v))
        if tag == 'a' and 'footnote' in cls:
            keep.append(('epub:type', 'noteref'))
        if tag == 'div' and 'footnote' in cls:
            tag = 'aside'
            keep.append(('epub:type', 'footnote'))
        if tag == 'span' and 'req-id' in cls:
            tag = 'strong'
        if tag == 'span' and 'ob' in cls:
            tag = 'abbr'
            meaning = next((v for k, v in (OBLIGATION_PT if self.pt else OBLIGATION).items() if k in cls), None)
            if meaning:
                keep.append(('title', meaning))
        if tag == 'div' and ('openblock' in cls and 'pt' in cls or 'fn-pt' in cls):
            self.pt = self.pt or len(self.stack) + 1
            if 'lang' not in a:
                keep.append(('lang', 'pt'))
        if any(k == 'lang' for k, _ in keep):
            keep.append(('xml:lang', dict(keep)['lang']))
        if tag == 'a' and not any(k == 'href' for k, _ in keep) and not a.get('id'):
            tag = 'span'
        text = '<' + tag + ''.join(f' {k}="{html.escape(v, quote=True)}"' for k, v in keep)
        if tag in VOID:
            self.emit(text + '/>')
        else:
            self.emit(text + '>')
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.skip:
            self.skip -= 1
            if not self.skip and self.mermaid is not None:
                self.emit(self.figure(''.join(self.mermaid).strip('\n')))
                self.mermaid = None
            return
        if not self.stack:
            return
        t = self.stack.pop()
        if len(self.stack) < self.noalt:
            self.noalt = 0
        if len(self.stack) < self.pt:
            self.pt = 0
        if t in ('h2', 'h3', 'h4'):
            self.in_head = False
        self.emit(f'</{t}>')

    def handle_data(self, data):
        if self.mermaid is not None:
            self.mermaid.append(data)
        if self.in_head and not self.noalt and not self.skip:
            self.head_text += data
        if self.skip:
            return
        self.emit(html.escape(data, quote=False))

    def figure(self, src):
        if src.lstrip().startswith('timeline'):
            return timeline_list(src)
        pngs = self.diagrams.render(src)
        what = ' '.join(self.head_text.split()) or 'figure'
        alt = 'Diagram: ' + what + (' (Portuguese version)' if self.pt else '')
        imgs = f'<img src="images/{pngs[0].name}" alt="{html.escape(alt, quote=True)}"/>'
        if len(pngs) == 1:
            return f'<figure class="diagram">{imgs}</figure>'
        grid = [tuple(map(int, re.search(r'-r(\d+)c(\d+)$', p.stem).groups())) for p in pngs[1:]]
        rows, cols = max(r for r, _ in grid), max(c for _, c in grid)
        order = 'from left to right' if rows == 1 else 'row by row from the top left'
        parts = [f'<figure class="diagram whole">{imgs}<figcaption>The whole diagram. It follows enlarged, '
                 f'in {len(grid)} overlapping pieces, {order}.</figcaption></figure>']
        for p, (r, c) in zip(pngs[1:], grid):
            where = f'part {c} of {cols}' if rows == 1 else f'row {r} of {rows}, column {c} of {cols}'
            a = html.escape(f'{alt}, {where}', quote=True)
            parts.append(f'<figure class="diagram piece"><img src="images/{p.name}" alt="{a}"/>'
                         f'<figcaption>{where[0].upper() + where[1:]}</figcaption></figure>')
        return ''.join(parts)

    def fix_href(self, v):
        if v.startswith(('http://', 'https://', 'mailto:')):
            return v
        m = re.match(r'^([\w.-]+)\.html(#.*)?$', v)
        if m:
            return f'{m.group(1)}.xhtml{m.group(2) or ""}' if m.group(1) in self.stems else None
        return v


HEADING = re.compile(r'<h([1-6])([^>]*)>(.*?)</h\1>', re.S)
H_PT = re.compile(r'<span class="h-pt"[^>]*>(.*)</span>\s*$', re.S)
PG = re.compile(r'<span class="pg">[^<]*</span>')
# a paragraph holding only a page tag at the top of a Portuguese block repeats the English one's
PT_PG = re.compile(r'(<div class="openblock pt">\s*<div class="content">\s*)'
                   r'<div class="paragraph">\s*<p><span class="pg">[^<]*</span></p>\s*</div>\s*')


def fix_headings(body, bilingual):
    """Headings carry both languages: <span class="h-en">EN</span><span class="h-pt">PT</span>.

    English edition: drop the Portuguese span (and its printed footnote marker), moving any page
    tag in it onto the English heading. Bilingual edition: keep it, tagged as Portuguese
    (CSS puts it on its own line)."""
    def fix(m):
        level, attrs, inner = m.groups()
        pt = H_PT.search(inner)
        if not pt:
            return m.group(0)
        en = inner[:pt.start()]
        if bilingual:
            inner = en + f'<span class="h-pt" lang="pt">{pt.group(1)}</span>'
        else:
            pgs = '' if PG.search(en) else ' '.join(PG.findall(pt.group(1)))
            inner = en.replace('<span class="h-en">', f'<span class="h-en">{pgs} ', 1) if pgs else en
        return f'<h{level}{attrs}>{inner}</h{level}>'
    return HEADING.sub(fix, body)


def heading_text(inner):
    """Plain English text of a heading: no Portuguese span, page tags or footnote markers."""
    en = re.search(r'<span class="h-en">(.*?)</span>(?=<span class="h-pt"|$)', inner, re.S)
    inner = en.group(1) if en else inner
    inner = re.sub(r'<sup class="footnote".*?</sup>|<span class="pg">[^<]*</span>', '', inner, flags=re.S)
    return ' '.join(html.unescape(re.sub('<[^>]+>', '', inner)).split())


def convert_page(stem, stems, bilingual, diagrams):
    src = (SITE / f'{stem}.html').read_text(encoding='utf-8')
    a = src.index('<article')
    body = src[src.index('>', a) + 1:src.index('</article>', a)]
    body = body.replace('<h2 class="footnotes-title">References</h2>', '<h2 class="footnotes-title">Notes</h2>')
    title = re.search(r'<h1 class="page">(.*?)</h1>', body, re.S)
    title = heading_text(title.group(1)) if title else stem
    body = fix_headings(body, bilingual)
    if bilingual:
        body = PT_PG.sub(r'\1', body)
    conv = Converter(stems, bilingual, diagrams)
    conv.feed(body)
    conv.close()
    return title, ''.join(conv.out)


# ---------------------------------------------------------------- packaging

CSS = """
body { margin: 0 4%; font-family: serif; line-height: 1.45; }
h1.page { font-size: 1.5em; margin: 1.5em 0 .2em; line-height: 1.2; }
h2 { font-size: 1.2em; margin: 1.6em 0 .5em; line-height: 1.25; }
h3 { font-size: 1.05em; margin: 1.3em 0 .4em; }
h4 { font-size: 1em; margin: 1.2em 0 .4em; font-style: italic; }
p { margin: 0 0 .8em; text-align: left; }
.h-pt { display: block; color: #6b6b6b; font-style: italic; font-weight: normal; font-size: .75em; margin-top: .2em; }
h1.page .h-pt { font-size: .7em; margin: .3em 0 1em; }
.openblock.pt { color: #555; font-size: .9em; border-left: 2px solid #ccc; padding-left: .8em; margin: -.2em 0 1.2em; }
.exampleblock.pair { margin: 0; }
.fn-pt p { font-size: .85em; color: #6b6b6b; }
.pg { font-family: sans-serif; font-size: .6em; color: #8a8a8a; vertical-align: super; white-space: nowrap; }
.lead p, p.lead { font-size: 1.05em; }
.exampleblock.reqp { margin: 0 0 .4em; }
.req p { margin-top: .9em; }
.req-id { font-family: sans-serif; font-size: .9em; margin-right: .25em; }
abbr.ob { font-family: sans-serif; font-size: .7em; font-weight: bold; text-decoration: none; border: 1px solid #555;
  border-radius: 2px; padding: 0 .25em; vertical-align: .15em; white-space: nowrap; }
abbr.ob-o { background: #1B3A5C; color: #fff; border-color: #1B3A5C; }
abbr.ob-ad { background: #e3e9f1; color: #1B3A5C; }
abbr.ob-f { background: #fff; color: #444; border-style: dashed; }
.quoteblock { margin: 1em 1.5em; font-style: normal; }
.quoteblock blockquote { margin: 0; }
.quoteblock .attribution { text-align: right; font-size: .9em; margin-top: .3em; }
.admonitionblock table { border: 0; border-left: 3px solid #1B3A5C; padding-left: .6em; margin: 1em 0; width: auto; }
.admonitionblock td { border: 0; }
.admonitionblock td.icon { display: none; }
.admonitionblock td.content { font-size: .92em; }
sup.footnote { font-size: .7em; line-height: 0; }
sup.footnote a { text-decoration: none; }
.footnotes-title { font-size: 1em; margin-top: 2.5em; border-top: 1px solid #ccc; padding-top: .8em; }
aside.footnote { font-size: .85em; margin: 0 0 .6em; }
figure.diagram { margin: 1em 0 1.8em; text-align: center; }
figure.diagram img { max-width: 100%; height: auto; }
figure.diagram figcaption { font-family: sans-serif; font-size: .75em; color: #6b6b6b; margin-top: .3em; }
figure.piece { margin: .6em 0 1em; page-break-inside: avoid; }
.timeline h4 { margin-bottom: .2em; }
.timeline p.tl { margin: 0 0 .25em; padding-left: 4.2em; text-indent: -4.2em; }
.timeline p.tl b { display: inline-block; width: 4em; text-indent: 0; }
ul, ol { margin: 0 0 .8em; padding-left: 1.4em; }
table.tableblock { border-collapse: collapse; width: 100%; margin: .6em 0 1.2em; font-size: .85em; line-height: 1.35; }
table.tableblock th, table.tableblock td { border: 1px solid #aaa; vertical-align: top; padding: .3em .4em; text-align: left;
  overflow-wrap: break-word; word-wrap: break-word; }
table.tableblock thead th { background: #e8ecf1; }
table.tableblock p.tableblock { margin: 0; }
table.tableblock p.tableblock + p.tableblock { margin-top: .4em; }
.tbl table.tableblock tbody th { background: #f2f3f5; font-family: sans-serif; font-size: .9em; font-weight: bold; }
code { font-family: monospace; font-size: .9em; overflow-wrap: break-word; word-wrap: break-word; }
dt { font-weight: bold; }
.titlepage { text-align: center; margin-top: 12%; }
.titlepage h1 { font-size: 2em; margin: 0 0 .3em; }
.titlepage .sub { font-style: italic; font-size: 1.1em; margin-bottom: .6em; }
.titlepage .ver { margin-bottom: 2em; }
.titlepage .author { font-size: 1.1em; margin-bottom: 2.5em; }
.titlepage .note { font-size: .85em; color: #444; text-align: left; margin-top: 2em; }
.cover { margin: 0; padding: 0; text-align: center; }
.cover img { max-width: 100%; max-height: 100%; }
"""


def xhtml(title, body, lang='en', body_class=''):
    cls = f' class="{body_class}"' if body_class else ''
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            f'lang="{lang}" xml:lang="{lang}">\n<head><meta charset="utf-8"/>'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"/></head>\n'
            f'<body{cls}>\n{body}\n</body>\n</html>\n')


def make_cover(path, bilingual):
    W, H = 1200, 1800
    im = Image.new('RGB', (W, H), '#1B3A5C')
    d = ImageDraw.Draw(im)
    fonts = '/usr/share/fonts/truetype/freefont/'
    big = ImageFont.truetype(fonts + 'FreeSerifBold.ttf', 150)
    mid = ImageFont.truetype(fonts + 'FreeSerifItalic.ttf', 60)
    sm = ImageFont.truetype(fonts + 'FreeSerif.ttf', 56)
    smb = ImageFont.truetype(fonts + 'FreeSerifBold.ttf', 64)
    tiny = ImageFont.truetype(fonts + 'FreeSans.ttf', 34)

    def centre(y, text, font, fill):
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)
    d.rectangle((80, 80, W - 80, H - 80), outline='#C98A2E', width=4)
    centre(360, 'e-ARQ Brasil', big, 'white')
    d.line((380, 580, W - 380, 580), fill='#C98A2E', width=3)
    for i, line in enumerate(['Requirements Model for', 'Computerised Archival Records',
                              'Management Systems']):
        centre(640 + i * 78, line, mid, '#E9D8B8')
    centre(910, 'Version 2 · 2022', sm, '#E9D8B8')
    centre(1150, 'CONARQ', smb, 'white')
    centre(1235, 'Conselho Nacional de Arquivos', sm, 'white')
    centre(1520, 'Unofficial translation · English | Português' if bilingual
           else 'Unofficial English translation', tiny, '#C9CED8')
    centre(1570, 'CC BY 4.0 · not endorsed by CONARQ', tiny, '#C9CED8')
    im.save(path, optimize=True)


def nav_xhtml(tree):
    def ol(items):
        lis = []
        for label, stem, kids in items:
            target = stem or next(flatten(kids), None)
            inner = f'<a href="{target}.xhtml">{html.escape(label)}</a>'
            if kids:
                inner += ol(kids)
            lis.append(f'<li>{inner}</li>')
        return '<ol>' + ''.join(lis) + '</ol>'
    stems = list(flatten(tree))
    start = BODY_START if BODY_START in stems else stems[0]
    body = ('<nav epub:type="toc" id="toc"><h1>Contents</h1>'
            '<ol><li><a href="title.xhtml">Title page</a></li></ol>' + ol(tree) + '</nav>'
            '<nav epub:type="landmarks" hidden="hidden"><ol>'
            '<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>'
            '<li><a epub:type="toc" href="nav.xhtml">Contents</a></li>'
            f'<li><a epub:type="bodymatter" href="{start}.xhtml">Start of text</a></li>'
            '</ol></nav>')
    return xhtml('Contents', body)


def ncx(tree):
    n = [0]

    def points(items):
        out = []
        for label, stem, kids in items:
            target = stem or next(flatten(kids), None)
            n[0] += 1
            out.append(f'<navPoint id="np{n[0]}" playOrder="{n[0]}"><navLabel><text>{html.escape(label)}</text>'
                       f'</navLabel><content src="{target}.xhtml"/>{points(kids)}</navPoint>')
        return ''.join(out)
    pts = points(tree)
    return ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
            f'<head><meta name="dtb:uid" content="{BOOK_ID}"/></head><docTitle><text>{html.escape(FULL_TITLE)}</text>'
            f'</docTitle><navMap>{pts}</navMap></ncx>')


def title_page(bilingual, tree):
    names = labels(tree)
    added = [names[s] for s in ADDED_PAGES if s in names]
    added = (', '.join(added[:-1]) + ' and ' + added[-1]) if len(added) > 1 else ''.join(added)
    how = ('Each Portuguese paragraph, table and diagram follows its English one, indented and in grey, and each '
           'Portuguese heading sits in grey italics under the English one. ' if bilingual else '')
    body = f'''<section class="titlepage" epub:type="titlepage">
<h1>{TITLE}</h1>
<p class="sub">{SUBTITLE}</p>
<p class="ver">Version 2 (2022)</p>
<p class="author">Conselho Nacional de Arquivos (CONARQ)<br/>Câmara Técnica de Documentos Eletrônicos</p>
<div class="note">
<p>An unofficial English translation of <i lang="pt" xml:lang="pt">{PT_TITLE}</i>, versão 2, &#169; 2022 Conselho Nacional de Arquivos (CONARQ), Câmara Técnica de Documentos Eletrônicos (Rio de Janeiro: Arquivo Nacional, 2022; ISBN 978-85-7009-007-2), licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0, <a href="https://creativecommons.org/licenses/by/4.0/">creativecommons.org/licenses/by/4.0</a>).</p>
<p>This translation is unofficial and is not made or endorsed by CONARQ or the Arquivo Nacional. Only the Portuguese text is authoritative. Changes from the source are the translation, its notes and the redrawn diagrams. The translation{', with the ' + added + ' pages,' if added else ''} is also licensed CC BY 4.0; when you reuse it, credit CONARQ for the original and this translation.</p>
<p>{how}Each requirement starts with its number in bold and its obligation in a small box: <abbr class="ob ob-o" title="mandatory">O</abbr> mandatory, <abbr class="ob ob-ad" title="highly desirable">AD</abbr> highly desirable, <abbr class="ob ob-f" title="optional">F</abbr> optional. Small grey tags such as <span class="pg">p.&#160;52</span> mark where each page of the 2022 PDF begins, so you can cite the original. Notes marked <i>Translator's note</i> are the translator's; all others are CONARQ's.{' The ' + added + ' pages are reading aids added to this edition and are not part of the standard.' if added else ''}</p>
</div>
</section>'''
    return xhtml(FULL_TITLE, body)


def build(bilingual, diagrams):
    tree = read_nav()
    stems = list(flatten(tree))
    missing = [s for s in stems if not (SITE / f'{s}.html').exists()]
    if missing:
        sys.exit(f'missing site pages (run npm run build): {missing}')
    stemset = set(stems)
    files = {}  # name -> str
    for s in stems:
        t, body = convert_page(s, stemset, bilingual, diagrams)
        files[f'{s}.xhtml'] = xhtml(t, body)
    files['title.xhtml'] = title_page(bilingual, tree)
    files['cover.xhtml'] = xhtml('Cover', '<div class="cover"><img src="images/cover.png" alt="Cover"/></div>', body_class='cover')
    files['nav.xhtml'] = nav_xhtml(tree)
    files['toc.ncx'] = ncx(tree)
    files['style.css'] = CSS

    with tempfile.TemporaryDirectory() as tmp:
        cover = Path(tmp) / 'cover.png'
        make_cover(cover, bilingual)
        images = {'images/cover.png': cover.read_bytes()}
    for pngs in diagrams.done.values():
        for p in pngs:
            images[f'images/{p.name}'] = p.read_bytes()

    used = {m for f in files.values() for m in re.findall(r'src="(images/[^"]+)"', f)}
    images = {k: v for k, v in images.items() if k in used}

    spine = ['cover.xhtml', 'title.xhtml', 'nav.xhtml'] + [f'{s}.xhtml' for s in stems]
    manifest = []
    for name in list(files) + list(images):
        mt = ('application/xhtml+xml' if name.endswith('.xhtml') else 'text/css' if name.endswith('.css')
              else 'application/x-dtbncx+xml' if name.endswith('.ncx') else 'image/png')
        props = []
        if name == 'nav.xhtml':
            props.append('nav')
        if name == 'images/cover.png':
            props.append('cover-image')
        pr = f' properties="{" ".join(props)}"' if props else ''
        manifest.append(f'<item id="{idref(name)}" href="{name}" media-type="{mt}"{pr}/>')
    modified = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    rights = ('Original: © 2022 Conselho Nacional de Arquivos (CONARQ), licensed CC BY 4.0 '
              '(https://creativecommons.org/licenses/by/4.0/). English translation also licensed CC BY 4.0. '
              'Unofficial translation, not made or endorsed by CONARQ or the Arquivo Nacional; '
              'only the Portuguese text is authoritative.')
    opf = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">{BOOK_ID}{'-enpt' if bilingual else ''}</dc:identifier>
<dc:title>{html.escape(FULL_TITLE)}{' (EN | PT)' if bilingual else ''}</dc:title>
<dc:creator>{html.escape(CREATOR)}</dc:creator>
<dc:language>en</dc:language>{'<dc:language>pt</dc:language>' if bilingual else ''}
<dc:source>urn:isbn:9788570090072</dc:source>
<dc:description>Unofficial English translation{', with the Portuguese original,' if bilingual else ''} of {html.escape(PT_TITLE)}, version 2 (2022), the Brazilian National Archives Council's requirements model for records management systems.</dc:description>
<dc:rights>{html.escape(rights)}</dc:rights>
<meta property="dcterms:modified">{modified}</meta>
<meta name="cover" content="{idref('images/cover.png')}"/>
</metadata>
<manifest>
{chr(10).join(manifest)}
</manifest>
<spine toc="{idref('toc.ncx')}">
{chr(10).join(f'<itemref idref="{idref(n)}"{" linear=\"no\"" if n == "nav.xhtml" else ""}/>' for n in spine)}
</spine>
</package>'''
    DIST.mkdir(exist_ok=True)
    out = DIST / ('e-arq-brasil-v2-en-pt.epub' if bilingual else 'e-arq-brasil-v2-en.epub')
    with zipfile.ZipFile(out, 'w') as z:
        z.writestr(zipfile.ZipInfo('mimetype'), 'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml',
                   '<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                   '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                   '</rootfiles></container>', compress_type=zipfile.ZIP_DEFLATED)
        z.writestr('OEBPS/content.opf', opf, compress_type=zipfile.ZIP_DEFLATED)
        for name, data in {**files, **images}.items():
            z.writestr(f'OEBPS/{name}', data, compress_type=zipfile.ZIP_DEFLATED)
    return out


def idref(name):
    return 'x-' + re.sub(r'[^\w-]', '-', name)


if __name__ == '__main__':
    diagrams = Diagrams(force='--force-diagrams' in sys.argv)
    for bi in ((False, True) if '--bilingual' in sys.argv else (False,)):
        p = build(bi, diagrams)
        print(f'{p.relative_to(ROOT)}  {p.stat().st_size / 1e6:.1f} MB')
        if '--send' in sys.argv:
            device = sys.argv[sys.argv.index('--send') + 1]
            cmd = ['tailscale', 'file', 'cp', str(p), f'{device}:']
            if subprocess.run(cmd).returncode:
                subprocess.run(['sudo', '-n'] + cmd, check=True)
            print(f'  sent to {device} via Taildrop')
