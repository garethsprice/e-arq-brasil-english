#!/usr/bin/env python3
"""Pair work/pt/<name>.md with work/en/<name>.md block-for-block and write
docs/modules/ROOT/pages/<name>.adoc as side-by-side EN | PT AsciiDoc.

Source format (both languages, same block structure; see work/BRIEF.md):
  - blocks are separated by blank lines
  - `<!-- p.NN -->` on its own line = printed page NN starts here; inline = starts mid-block
  - `#`..`####` headings; the top-most level in the file is the page title
  - `> ...` blockquote, last line `> — Author, *Work*` is the attribution
  - paragraph blocks may contain list lines: `- item` (level 1), `  - item` (level 2);
    text lines after a list start a new paragraph; a line ending in ` \\` is a hard line break
  - `{req:1.2.3|O}` at the start of a block = requirement 1.2.3, obligation O / AD / F
  - table block: every line starts with `|`; optional `|---|` row after the first marks a header row;
    `<br>` inside a cell = line break
  - figure block: a ```mermaid fenced block (no blank lines inside); EN and PT each carry their own labels
  - `*it*`, `**bold**`, `` `code` ``, `\\*` literal asterisk
  - `[^n]` footnote ref, `[^n]: text` footnote def; EN only: `[^tn: text]` translator's note

Usage: build_pages.py [name ...]   (default: every file present in both work/pt and work/en)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PT, EN = ROOT / 'work/pt', ROOT / 'work/en'
OUT = ROOT / 'docs/modules/ROOT/pages'

PAGE_ONLY = re.compile(r'^<!-- p\.(\d+) -->$')
FN_DEF = re.compile(r'^\[\^(\d+)\]:\s*(.*)$', re.S)
REQ = re.compile(r'^\{req:([\d.]+)\|(O|AD|F)\}\s*', re.S)
LIST = re.compile(r'^( *)[-•] (.*)$')



def section_id(md, seen):
    """Stable section id from the English heading, in Asciidoctor's default style."""
    t = re.sub(r'\[\^[^\]]*\]', '', md)
    t = re.sub(r'[*`\\]', '', t).lower()
    sid = '_' + re.sub(r'\W+', '_', t).strip('_')
    seen[sid] = seen.get(sid, 0) + 1
    return sid if seen[sid] == 1 else f'{sid}_{seen[sid]}'

def parse(path):
    text = path.read_text(encoding='utf-8')
    raw = [b.strip('\n') for b in re.split(r'\n[ \t]*\n', text) if b.strip()]
    blocks, notes = [], {}
    for b in raw:
        b = b.rstrip()
        s = b.strip()
        m = FN_DEF.match(s)
        if m:
            notes[m.group(1)] = ' '.join(m.group(2).split())
            continue
        if PAGE_ONLY.match(s):
            blocks.append(('page', PAGE_ONLY.match(s).group(1)))
        elif s.startswith('```mermaid'):
            body = s.split('\n', 1)[1].rsplit('```', 1)[0].rstrip()
            blocks.append(('fig', body))
        elif s.startswith('#'):
            level = len(s) - len(s.lstrip('#'))
            blocks.append(('h%d' % level, ' '.join(s[level:].split())))
        elif s.startswith('>'):
            lines = [re.sub(r'^>\s?', '', l) for l in s.splitlines()]
            lines = [l for l in lines if l.strip()]
            attrib = None
            if lines and re.match(r'^[—–-]\s', lines[-1]):
                attrib = lines.pop()[2:].strip()
            blocks.append(('quote', (' '.join(lines), attrib)))
        elif s.startswith('|'):
            rows = []
            header = False
            for l in s.splitlines():
                l = l.strip()
                if re.match(r'^\|[\s:|-]+\|?$', l) and '-' in l:
                    header = len(rows) == 1
                    continue
                cells = l.strip('|').split('|')
                rows.append([' '.join(c.split()) for c in cells])
            blocks.append(('table', (header, rows)))
        else:
            req = None
            m = REQ.match(s)
            if m:
                req = (m.group(1), m.group(2))
                s = s[m.end():]
            blocks.append(('req' if req else 'p', (req, runs(s))))
    return blocks, notes


def runs(s):
    """Split a paragraph block into [('text', str) | ('li', level, str)] runs."""
    out = []
    for line in s.splitlines():
        m = LIST.match(line)
        if m:
            out.append(('li', 1 + len(m.group(1)) // 2, m.group(2).strip()))
            continue
        line = line.strip()
        if not line:
            continue
        if out and out[-1][0] == 'text':
            prev = out[-1][1]
            out[-1] = ('text', prev + ('\n' if prev.endswith(' \\') else ' ') + line)
        else:
            out.append(('text', line))
    return [(r[0], r[1].replace(' \\\n', ' +\n')) if r[0] == 'text' else r for r in out]


def inline(s, notes=None, lang='en'):
    """Markdown-ish inline -> AsciiDoc inline."""
    out_notes = []
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f'\x00{len(codes) - 1}\x00'
    s = re.sub(r'`([^`]+)`', keep_code, s)
    s = s.replace('\\*', '\x01')
    for ch, attr in (('+', '{plus}'), ('^', '{caret}'), ('~', '{tilde}'), ('`', '{backtick}')):
        s = s.replace(ch, attr)
    s = s.replace('{plus}\n', '+\n')  # hard line breaks survive

    def tn(m):
        return 'footnote:[__Translator’s note:__ %s]' % inline(m.group(1))[0].replace(']', '\\]')
    s = re.sub(r'\[\{caret\}tn:\s*(.+?)\](?!\()', tn, s)

    def fn(m):
        n = m.group(1)
        body = (notes or {}).get(n, '')
        if not body:
            print(f'WARNING: footnote {n} has no definition', file=sys.stderr)
        if lang == 'en':
            return 'footnote:[%s]' % inline(body)[0].replace(']', '\\]')
        out_notes.append((n, body))
        return '^[%s]^' % n
    s = re.sub(r'\[\{caret\}(\d+)\]', fn, s)
    s = re.sub(r'<!-- p\.(\d+) -->', r'[.pg]##p.{nbsp}\1##', s)
    s = re.sub(r'\{m:([^}]+)\}\s*', lambda m: '[.mm]#%s#{nbsp}' % m.group(1), s)
    s = re.sub(r'\s*<br>\s*', ' +\n', s)
    s = emphasis(s)
    s = s.replace('\x01', '{asterisk}')
    s = re.sub(r'\x00(\d+)\x00', lambda m: '``+%s+``' % codes[int(m.group(1))], s)
    if re.match(r'^(\d+|[a-zA-Z]|[ivx]+)[.)]\s', s) or s.startswith(('. ', '* ', '- ', '|', '[')):
        s = '{empty}' + s
    return s, out_notes


def emphasis(s):
    """*it* / **bold** / ***both*** -> AsciiDoc unconstrained __it__ / **bold**, closing in stack order."""
    out, stack, i = [], [], 0
    for m in re.finditer(r'\*{1,3}', s):
        out.append(s[i:m.start()])
        i = m.end()
        n = len(m.group())
        want = {1: ['i'], 2: ['b'], 3: ['i', 'b']}[n]
        opened = [k for k in want if k in stack]
        if n == 3 and len(opened) == 2:
            closing = sorted(want, key=stack.index, reverse=True)
        else:
            closing = opened
        for k in closing:
            reopen = stack[stack.index(k) + 1:]
            for r in reversed(reopen):
                out.append('__' if r == 'i' else '**')
            out.append('__' if k == 'i' else '**')
            stack = stack[:stack.index(k)]
            for r in reopen:
                out.append('__' if r == 'i' else '**')
                stack.append(r)
        for k in want:
            if k not in opened:
                out.append('__' if k == 'i' else '**')
                stack.append(k)
    out.append(s[i:])
    if stack:
        print(f'WARNING: unbalanced emphasis in: {s[:90]!r}', file=sys.stderr)
    return ''.join(out)


OBLIG = {'en': {'O': 'Mandatory', 'AD': 'Highly desirable', 'F': 'Optional'},
         'pt': {'O': 'Obrigatório', 'AD': 'Altamente desejável', 'F': 'Facultativo'}}


def body_lines(req, rs, notes, lang):
    lines, extra, first = [], [], True
    prev = None
    for r in rs:
        if r[0] == 'text':
            t, x = inline(r[1], notes, lang)
            extra += x
            if first and req:
                rid, ob = req
                t = f'[.req-id]#{rid}# [.ob.ob-{ob.lower()}]#{ob}#{{nbsp}} ' + t
                lines += ['[.req]']
            if prev is not None:
                lines.append('')
            if t.startswith('[') and t.endswith(']'):
                t += '{empty}'  # else Asciidoctor reads the whole line as a block attribute list
            lines.append(t)
        else:
            t, x = inline(r[2], notes, lang)
            extra += x
            if prev != 'li':
                if prev is not None:
                    lines.append('')
                if first and req:
                    rid, ob = req
                    lines += ['[.req]', f'[.req-id]#{rid}# [.ob.ob-{ob.lower()}]#{ob}#', '']
            lines.append('*' * r[1] + ' ' + t)
        first = False
        prev = r[0]
    return lines, extra


def table(header, rows, notes, lang):
    ncol = max(len(r) for r in rows)
    cols = '1h,3' if ncol == 2 and not header else f'{ncol}*'
    lines = [f'[cols="{cols}"{", options=header" if header else ""}]', '|===']
    extra = []
    for r in rows:
        cells = []
        for c in r + [''] * (ncol - len(r)):
            t, x = inline(c, notes, lang) if c else ('', [])
            extra += x
            cells.append('|' + t.replace('|', '{vbar}'))
        lines.append('\n'.join(cells))
        lines.append('')
    lines.append('|===')
    return lines, extra


MERMAID_WORDS = {'flowchart', 'graph', 'TD', 'TB', 'BT', 'LR', 'RL', 'subgraph', 'end', 'style', 'classDef',
                 'class', 'linkStyle', 'direction', 'click', 'default'}


def prefix_ids(body, prefix):
    """Give flowchart node ids a per-diagram prefix: Mermaid lays out diagrams by DOM id, so the same ids
    in the EN and PT copies of a diagram on one page corrupt each other."""
    if not re.match(r'\s*(flowchart|graph)\b', body):
        return body
    out = []
    for line in body.split('\n'):
        parts = re.split(r'("[^"]*"|\|[^|]*\|)', line)  # keep labels and edge texts untouched
        for i in range(0, len(parts), 2):
            if re.match(r'\s*(classDef|linkStyle|style)\b', line):
                continue
            parts[i] = re.sub(r'(?<![\w-])([A-Za-z_][\w]*)(?![\w-])',
                              lambda m: m.group(1) if m.group(1) in MERMAID_WORDS else prefix + m.group(1), parts[i])
        out.append(''.join(parts))
    return '\n'.join(out)


def fig(body, prefix=''):
    body = prefix_ids(body, prefix) if prefix else body
    return ['++++', '<pre class="mermaid">', body.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'), '</pre>', '++++']


def pair(en_lines, pt_lines, role=''):
    r = f'[.pair{role}]'
    return [r, '====', '[.en]', '--', *en_lines, '--', '', '[.pt]', '[lang=pt]', '--', *pt_lines, '--', '====', '']


def quote(body, attrib, notes, lang):
    q, extra = inline(body, notes, lang)
    lines = []
    if attrib:
        a = re.sub(r'\*(.+?)\*', r'\1', attrib)
        who, _, work = a.partition(', ')
        lines.append('[quote,"%s","%s"]' % (who.replace('"', ''), work.replace('"', '')))
    lines += ['____', q, '____']
    return lines, extra


def shape(k, v):
    """Structural fingerprint that must match between PT and EN."""
    if k == 'table':
        return (v[0], [len(r) for r in v[1]])
    if k in ('p', 'req'):
        return (v[0], [(r[0], r[1]) if r[0] == 'li' else ('text',) for r in v[1]])
    return None


def build(name):
    pt, pt_notes = parse(PT / f'{name}.md')
    en, en_notes = parse(EN / f'{name}.md')
    kinds_pt = [k for k, _ in pt]
    kinds_en = [k for k, _ in en]
    if kinds_pt != kinds_en:
        for i, (a, b) in enumerate(zip(kinds_pt, kinds_en)):
            if a != b:
                sys.exit(f'{name}: block {i} differs: pt={a} {pt[i][1]!r:.90} / en={b} {en[i][1]!r:.90}')
        sys.exit(f'{name}: block counts differ (pt {len(pt)}, en {len(en)}); last pt {pt[-1][1]!r:.80}')

    marks = re.compile(r'\{m:[^}]*\}|<!-- p\.\d+ -->|\[\^\d+\]')
    for i, ((k, a), (_, b)) in enumerate(zip(pt, en)):
        if shape(k, a) != shape(k, b):
            sys.exit(f'{name}: block {i} ({k}) structure differs:\n  pt {shape(k, a)}\n  en {shape(k, b)}\n  in: {str(a)[:120]!r}')
        ma, mb = marks.findall(str(a)), marks.findall(str(b))
        if ma != mb:
            sys.exit(f'{name}: block {i}: page markers / footnote refs differ:\n  pt {ma}\n  en {mb}\n  in: {str(a)[:120]!r}')
    if set(pt_notes) != set(en_notes):
        sys.exit(f'{name}: footnote definitions differ: pt {sorted(pt_notes)} en {sorted(en_notes)}')

    def words(bl):
        t = ' '.join(str(v) for k, v in bl if k != 'fig')
        return len(re.sub(r'\{m:[^}]*\}|\{req:[^}]*\}|\[\^tn:[^\]]*\]|<!--[^>]*-->', ' ', t).split())
    wp, we = words(pt), words(en)
    if wp and not 0.85 <= we / wp <= 1.3:
        print(f'WARNING {name}: EN/PT word ratio {we / wp:.2f} (pt {wp}, en {we}) - check for omissions')

    heads = [k for k in kinds_pt if k.startswith('h')]
    top = min(int(k[1]) for k in heads) if heads else None
    out, pending, title_done, seen_ids = [], None, False, {}
    for (k, ptv), (_, env) in zip(pt, en):
        if k == 'page':
            pending = ptv
            continue
        mark = f'[.pg]#p.{{nbsp}}{pending}# ' if pending else ''
        anchor = [f'[[p{pending}]]'] if pending else []
        pending = None
        if k.startswith('h'):
            lvl = int(k[1])
            if lvl == top and not title_done:
                out[:0] = [f'= {inline(env)[0]}', f':page-title-pt: {inline(ptv)[0]}', ':page-toclevels: 2', '']
                title_done = True
                out += anchor
                continue
            h_en = inline(env, en_notes, 'en')[0]
            h_pt, extra = inline(ptv, pt_notes, 'pt')
            assert '##' not in h_en + h_pt, f'nested unconstrained mark in heading: {env}'
            sid = section_id(env, seen_ids)
            out += anchor + [f'[#{sid}]', '=' * (lvl - top + 1) + f' [.h-en]##{h_en}##[.h-pt]##{mark}{h_pt}##', '']
            if extra:
                out += fn_lines(extra)[1:] + ['']
        elif k == 'quote':
            e, _ = quote(*env, en_notes, 'en')
            p, extra = quote(*ptv, pt_notes, 'pt')
            if mark:
                e, p = [mark.strip(), ''] + e, [mark.strip(), ''] + p
            out += anchor + pair(e, p + fn_lines(extra))
        elif k == 'table':
            e, _ = table(*env, en_notes, 'en')
            p, extra = table(*ptv, pt_notes, 'pt')
            if mark:
                e, p = [mark.strip(), ''] + e, [mark.strip(), ''] + p
            out += anchor + pair(e, p + fn_lines(extra), '.tbl')
        elif k == 'fig' and env == ptv:
            # identical diagram in both languages (identifiers only): show it once, full width
            out += anchor + ['[.fig-shared]', '--'] + ([mark.strip(), ''] if mark else []) + fig(env) + ['--', '']
        elif k == 'fig':
            e, p = fig(env, 'en_'), fig(ptv, 'pt_')
            if mark:
                e, p = [mark.strip(), ''] + e, [mark.strip(), ''] + p
            out += anchor + pair(e, p, '.fig')
        else:
            e, _ = body_lines(*env, en_notes, 'en')
            p, extra = body_lines(*ptv, pt_notes, 'pt')
            if mark:
                e, p = with_mark(mark, e), with_mark(mark, p)
            out += anchor + pair(e, p + fn_lines(extra), '.reqp' if k == 'req' else '')
    if any(k == 'fig' for k in kinds_pt):
        out += ['', 'include::partial$mermaid.adoc[]']
    (OUT / f'{name}.adoc').write_text('\n'.join(out).rstrip() + '\n', encoding='utf-8')
    n_req = kinds_pt.count('req')
    print(f'wrote {name}.adoc ({sum(1 for k in kinds_pt if k not in ("page",) and not k.startswith("h"))} paired blocks'
          + (f', {n_req} requirements' if n_req else '') + ')')


def with_mark(mark, lines):
    # put the page tag at the start of the first text line (after any [.req] role line)
    for i, l in enumerate(lines):
        if l and not l.startswith('['):
            if l.startswith('*'):
                return [mark.strip(), ''] + lines
            lines[i] = mark + l
            return lines
        if l.startswith('[.req-id]'):
            lines[i] = mark + l
            return lines
    return lines


def fn_lines(extra):
    return ['', *['[.fn-pt]\n^[%s]^ %s' % (n, inline(t)[0]) for n, t in extra]] if extra else []


if __name__ == '__main__':
    names = sys.argv[1:] or sorted(p.stem for p in PT.glob('*.md') if (EN / p.name).exists())
    for n in names:
        build(n)
