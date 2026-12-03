# Brief for section agents: transcribe + translate e-ARQ Brasil v2

Project: an unofficial English translation of CONARQ, *e-ARQ Brasil: Modelo de Requisitos para Sistemas
Informatizados de Gestão Arquivística de Documentos*, versão 2 (2022; CC BY 4.0), shown side by side with the
Portuguese as an Antora site.
Root: the repository root (run every command from there).

You do two jobs for your page range: (1) transcribe the Portuguese into `work/pt/<name>.md`, (2) translate it
into `work/en/<name>.md` with exactly the same block structure. Then run the checker.

## Read first
- `work/glossary.md`: required terms, normative verbs and style. Follow it strictly: the requirement verbs
  (tem que → must, deve → should, é altamente desejável que → it is highly desirable that, pode → may) carry the obligation level.
- The finished pilot, for voice: `work/pt/00-prefacio.md` + `work/en/00-prefacio.md`.
- Format examples for requirements, metadata tables, glossary entries and diagrams:
  `work/examples/pt.md` + `work/examples/en.md`. Copy these patterns exactly.

## Sources
- The PDF is born-digital, so its text is reliable. Printed page N = PDF page N+1.
- Per-page text in layout mode: `work/raw/pNNN.txt` (NNN = printed page, e.g. `p051.txt`). This is your main source.
  Words hyphenated at line ends (“pla-\n no”) must be rejoined; keep real hyphens (pré-requisito, e-ARQ).
- The PDF itself, for layout, italics, bold and diagrams: `source/e-ARQ-Brasil-v2-2022.pdf`. Read pages with
  the Read tool (`pages: "52-53"`, PDF page numbers, at most 20 per call). Check every page in your range at
  least once for italics/bold, because the text files lose them.
- Ignore running heads (“e-Arq Brasil 51”).

## Part 1: Portuguese transcription (`work/pt/<name>.md`)
- Transcribe the printed text exactly. Do not modernise, correct or summarise. Keep the source's typos.
- Page markers: `<!-- p.NN -->` (printed page). If a page starts between blocks, put it on its own line (own block).
  If a page starts mid-paragraph, mid-list or mid-requirement, put it inline at the exact word, without breaking the block.
  Within a table that runs over a page: put the marker as its own block before the table if the table starts on the
  new page; otherwise leave it out (don't split tables at page breaks; one table = one block).
- Blocks are separated by exactly one blank line. Never put a blank line inside a block.
- `*italic*`, `**bold**`. Literal asterisk: `\*`.
- Headings: the file's title heading is the one given in your assignment, using `##`. Numbered sections `###` keeping
  the number without its trailing dot: `### 8.1 Captura`. Sub-sections `####` (e.g. `#### 8.1.1 Registro` or an
  unnumbered bold run-in heading that stands on its own line). Deeper: `#####`. Keep the Portuguese wording and the source's capitalisation.
- Bulleted lists inside prose: write the list as part of the paragraph block that introduces it, one item per line:
  `- item;` (nested: `  - item`). A text line after the items starts a new paragraph in the same block. A list
  that stands alone (no lead-in sentence on the line before) is its own block.
  Lettered or numbered items (a), b), 1.) are written as text lines starting with the letter/number, each as its own block.
- Requirements tables (Parte II): one block per requirement, starting `{req:<number>|<O|AD|F>}` then the text, as in
  the examples. Drop the table's header row (“Referência / Requisito / Obrig.”). Its footnote 36 is attached once only,
  to requirement 1.1.1 (whoever has page 51 does this); every other repetition of the header and its footnote marker is dropped.
- Other tables: markdown pipe rows, one row per line: `| cell | cell |`. A header row is followed by `|---|---|`.
  Line breaks inside a cell: `<br>`. Bullets inside a cell: `<br>• item`. Every row must have the same number of cells.
- Metadata element tables: copy the pattern in `work/examples/pt.md` exactly (two columns, no header row; the
  “Aplica-se a” and “Repetibilidade” rows give the three sub-columns as `Processo/dossiê: …<br>Volume: …<br>Documento: …`
  in that order; for elements that show a single value instead of three sub-columns, write just that value).
  The element heading is `### 1.2 Número do documento` (number without trailing dot).
- Diagrams: redraw each as a Mermaid `flowchart` in a ```mermaid fenced block, using the printed labels (PT) /
  translated labels (EN). Keep it simple and faithful to the boxes and lines; no blank lines inside the block; use
  `<br/>` for line breaks in labels and quote every label: `A["Evento de gestão<br/>do ciclo de vida"]`.
- Glossary entries: one block per entry: `**Term** \` / definition line(s) ending ` \` / `Ver também: …`
  (each line except the last ends with ` \`). Keep the source citations, e.g. “(ARQUIVO NACIONAL, 2005, p. 49)”.
- Footnotes: the document numbers them continuously; keep the printed numbers. `[^52]` at the reference point and
  `[^52]: text` blocks at the END of the file. Include a definition for every footnote referenced in your range.
- Illegible/unclear: `[?best guess?]` (should be rare).
- Start/stop: your assignment gives a start heading and a stop heading. Start at the start heading (with the page
  marker for its page before it) and stop just before the stop heading, even mid-page.

## Part 2: English translation (`work/en/<name>.md`)
- **Same blocks, same order, same kinds** as the PT file: every heading, paragraph, list line, requirement, table row and
  cell, diagram, page-marker block and footnote definition has a counterpart. Same `{req:…}` tags, same inline page
  markers at the corresponding word, same footnote refs in the same order. The checker enforces this.
- Follow `work/glossary.md`. British spelling. Faithful plain technical English.
- Headings: sentence case, as in the source (“### 8.1 Capture”).
- Translate footnotes too; bibliographic details stay as printed, translate only the prose around them.
- Translator's notes, sparingly: `[^tn: text]` inline, right after the word. Don't repeat one already in the pilot
  (SIGAD, protocolo) or one you have already made in your file.
- If you need a recurring term that is NOT in the glossary, choose a rendering, use it consistently, and list it in
  your final reply (do NOT edit glossary.md).

## Part 3: Check
Run `python3 -I scripts/build_pages.py <name>` from the root for each file you wrote. It must print `wrote <name>.adoc`
with no error and no WARNING (word-ratio warnings need a reason). Fix and re-run until it passes.
Do not edit `scripts/`, `docs/`, `glossary.md`, `BRIEF.md`, the examples or other agents' files.

## Final reply (short)
Files written, page range covered, first and last words of your PT text, counts (requirements, tables, footnotes,
diagrams), new terms you coined (PT → EN), translator's notes added, and anything odd (source typos, a diagram you
simplified, content you were unsure where to cut).
