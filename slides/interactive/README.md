# Interactive teaching slides — MLSE 40925

JSON-backed Student Walkthrough decks for Machine Learning Systems Engineering.
Shell pattern mirrors DGM `study/slides/` (deck picker, TOC, KaTeX, sources).

Canonical writing standard:
[`courses/_shared/student-walkthrough/README.md`](../../../_shared/student-walkthrough/README.md)
and [`AGENTS.md`](../../../../AGENTS.md).

## Preview locally

From the course root (`MLSE_40925/`):

```bash
python3 slides/interactive/serve.py
```

Open [http://127.0.0.1:8766/slides/interactive/](http://127.0.0.1:8766/slides/interactive/).

Or from the semester `courses/` tree:

```bash
python3 -m http.server 8020 --directory /home/ali/Documents/university/courses
```

Then open `/MLSE_40925/slides/interactive/`.

Keyboard: `←` `→` or Space, `T` contents, `S` sources, `F` fullscreen.

## Layout

| Path | Role |
|---|---|
| `index.html` / `slides.css` / `platform.js` | Viewer shell |
| `catalog.json` | Module → deck index (slide counts) |
| `decks/*.json` | Walkthrough slide bodies |
| `sources/index.json` | Global further-reading library |
| `tools/build_decks.py` | Regenerates decks + catalog (deep builders preferred for priority ids) |
| `tools/build_deep_priority.py` | Rebuilds deep-teach priority decks only |
| `tools/deep/` | Canonical deep-teaching slide sources |
| `../../../_shared/playground/` | Shared Pyodide playground + quiz enhancer |
| `serve.py` | Localhost server for the course root |
| `../../assets/katex/` | Local KaTeX (copied for standalone serve) |

## Modules

0. Session · 1. Introduction (Lecture 1 subsections) · 2. Life cycle (Lecture 2 phases) ·
3. Data / labeling / quality · 4. Train / eval / monitor · 5. Deploy / serve / feedback ·
6. Practice & further study

Lecture-tied slides cite the PDFs under `slides/`. Slides marked **Inferred systems foundation** extend the curriculum where homework is not yet released.

## Regenerate decks

```bash
# Full catalog (uses deep builders for 01a/01b/02*/03/04/05 when present)
python3 slides/interactive/tools/build_decks.py

# Priority deep-teach modules only
python3 slides/interactive/tools/build_deep_priority.py
```

Each slide object:

```json
{
  "title": "Slide title",
  "html": "<p>...</p>\\[\\mu\\]...",
  "sources": [{"label": "...", "href": "...", "kind": "paper|local"}],
  "videos": [{"label": "...", "href": "https://..."}]
}
```

Box classes: `prereq`, `def`, `result`, `intuition`, `watch`, `practice`, `think`, `example`, `whatif`, `corner`, `hwq`, `hwsol`, `sources`.
