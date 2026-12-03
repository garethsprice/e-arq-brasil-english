# e-ARQ Brasil in English

Read it online: https://garethsprice.github.io/e-arq-brasil-english/ (published from `main` by `.github/workflows/pages.yml`).

Unofficial English translation of CONARQ, *e-ARQ Brasil: Modelo de Requisitos para Sistemas Informatizados de
Gestão Arquivística de Documentos*, version 2 (2022), set side by side with the Portuguese. The source is
licensed CC BY 4.0 (`source/e-ARQ-Brasil-v2-2022.pdf`).

Built with [Antora](https://antora.org/) (AsciiDoc).

## Pipeline

1. `work/raw/pNNN.txt`: per-page text from the born-digital PDF (`pdftotext -layout`), keyed by printed page
   (printed page = PDF page − 1).
2. `work/pt/<name>.md` + `work/en/<name>.md`: the Portuguese transcription and the English translation, block for
   block. Format, terminology and the agent brief: `work/BRIEF.md`, `work/glossary.md`, `work/examples/`.
3. `python3 -I scripts/build_pages.py [name ...]` checks that PT and EN have the same structure (blocks,
   requirement numbers and obligation levels, table shapes, page markers, footnotes) and writes
   `docs/modules/ROOT/pages/<name>.adoc` as side-by-side EN | PT pages.

## Build

```sh
npm install
npm run build          # site only -> build/site (needs a git commit: Antora reads the repo at HEAD)
make build-full        # site + PDF + EPUB, in Docker -> build/site/_exports
```

Preview with `cd build/site && python3 -m http.server 8000`.

## Layout

- `docs/modules/ROOT/pages/`: one `.adoc` per page (generated, except `index.adoc` and `00-sobre-a-traducao.adoc`);
  `nav.adoc` is the sidebar; `partials/mermaid.adoc` loads Mermaid for the redrawn diagrams
- `supplemental-ui/`: header with the EN | PT toggle, footer with the CC BY attribution, styles
- `lib/`: Antora extension that titles the footnotes section

## Source and licence

*e-ARQ Brasil: Modelo de Requisitos para Sistemas Informatizados de Gestão Arquivística de Documentos*, versão 2,
© 2022 Conselho Nacional de Arquivos (CONARQ), Câmara Técnica de Documentos Eletrônicos. Rio de Janeiro: Arquivo
Nacional, 2022. ISBN 978-85-7009-007-2. Licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the original PDF is in `source/`.

Changes: the Portuguese text is transcribed into Markdown, translated into English, and laid out side by side;
the diagrams are redrawn in Mermaid. This translation is unofficial and is not made or endorsed by CONARQ or the
Arquivo Nacional. Only the Portuguese text is authoritative.

This repository (the translation, the transcription, the translator's introduction and the build scripts) is
released under the same licence, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see `LICENSE`.
When you reuse it, credit both CONARQ for the original and this repository for the translation.
