#!/usr/bin/env python3
"""Emit handwriting-oriented condensed theory solutions (HTML + LaTeX/PDF).

Keeps the full mathematical answer for every part (derivation steps + boxed
conclusion) but drops study-only material: orientation, notation/watch/in-words
hints, warm-up examples, italic why-asides, and corner-case commentary.

Run:  python3 _emit_handwrite.py
      tectonic hw1-theory-handwrite.tex
"""
from __future__ import annotations

import html
import re
from pathlib import Path

from walkgen_common import html_text, mathjax_head, prerender_math, tex_text
from walkthrough_data import COURSE, HW, PROBLEMS, TERM

try:
    from handwrite_data import OVERRIDES
except ImportError:  # pragma: no cover
    OVERRIDES = {}

ROOT = Path(__file__).resolve().parent
HW1 = ROOT.parent
OUT_TEX = ROOT / "hw1-theory-handwrite.tex"
OUT_PDF_NAME = "hw1-theory-handwrite.pdf"
OUT_HTML = HW1 / "theory-solutions-handwrite.html"
OUT_MD = ROOT / "solutions-handwrite.md"

CSS = "../../assets/student-theory.css"
MATHJAX_LOCAL = "../../assets/vendor/mathjax/es5/tex-chtml.js"

INTRO = (
    "Handwriting sheet for Homework 1 theory. Every part keeps the full correct "
    "derivation and the final statement, but drops study-only prose (notation hints, "
    "in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this "
    "to copy onto paper; keep the detailed walkthrough open when you want intuition."
)

# Soft cleanup inside step bodies: drop explicit "Plain language: …" clauses.
_PLAIN = re.compile(r"\s*Plain language:[^.]*\.(?:\s*|$)")


def _clean_step(text: str) -> str:
    t = _PLAIN.sub(" ", text)
    return re.sub(r"\s+", " ", t).strip()


def _part_payload(prob_num: int, part: dict) -> dict:
    """Return write-ready steps + final, with optional overrides."""
    key = (prob_num, part["id"])
    ov = OVERRIDES.get(key, {})
    steps = ov.get("steps")
    if steps is None:
        steps = [_clean_step(s["text"]) for s in part["steps"]]
    final = ov.get("final", part["final"])
    note = ov.get("note")
    return {
        "id": part["id"],
        "title": part["title"],
        "question": part["question"],
        "steps": steps,
        "final": final,
        "note": note,
    }


PREAMBLE = r"""% Compact preamble for the handwriting sheet (not the study walkthrough).
\usepackage[margin=1.55cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsthm,bm}
\usepackage{microtype}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=black,urlcolor=blue!50!black}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.35em}
\setlist[enumerate]{leftmargin=1.35em,itemsep=0.25em,topsep=0.2em,parsep=0pt}
\newcommand{\finalans}[1]{\par\smallskip\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{\textbf{Answer.}\enspace #1}}\par\smallskip}
\providecommand{\R}{\mathbb{R}}
\providecommand{\E}{\mathbb{E}}
\providecommand{\Prb}{\mathbb{P}}
\providecommand{\Ind}{\mathbf{1}}
\providecommand{\eps}{\varepsilon}
\providecommand{\Var}{\mathrm{Var}}
\providecommand{\KL}{\mathrm{KL}}
\providecommand{\N}{\mathcal{N}}
\providecommand{\norm}[1]{\lVert #1\rVert}
\allowdisplaybreaks
\emergencystretch=2em
"""


def emit_md() -> str:
    lines = [
        f"# {COURSE} — {HW} · handwriting sheet",
        "",
        f"*{TERM}*",
        "",
        INTRO,
        "",
    ]
    for prob in PROBLEMS:
        lines += [
            f"## Problem {prob['num']}. {prob['title']} ({prob['points']})",
            "",
        ]
        if prob.get("setup"):
            lines += [prob["setup"], ""]
        for part in prob["parts"]:
            p = _part_payload(prob["num"], part)
            lines += [
                f"### ({p['id']}) {p['title']}",
                "",
                f"**Question.** {p['question']}",
                "",
                "**Write.**",
                "",
            ]
            for i, step in enumerate(p["steps"], 1):
                lines += [f"{i}. {step}", ""]
            if p.get("note"):
                lines += [f"*Note.* {p['note']}", ""]
            lines += [f"**Answer.** {p['final']}", ""]
    return "\n".join(lines)


def emit_tex() -> str:
    out = [
        r"\documentclass[10pt,a4paper]{article}",
        r"\input{student-handwrite-preamble}",
        rf"\title{{{HW} -- handwriting sheet\\[0.25em]\large {tex_text(COURSE)}}}",
        r"\author{Full answers, condensed for copying onto paper}",
        rf"\date{{{tex_text(TERM)}}}",
        r"\begin{document}",
        r"\maketitle",
        r"\noindent " + tex_text(INTRO),
        "",
        r"{\small Detailed walkthrough (study version): "
        r"\texttt{theory-solutions.html} / \texttt{hw1-theory-qa.pdf}.}",
        "",
    ]
    for prob in PROBLEMS:
        sec = f"Problem {prob['num']}. {tex_text(prob['title'])} ({prob['points']})"
        out.append(rf"\section*{{{sec}}}\addcontentsline{{toc}}{{section}}{{{sec}}}")
        if prob.get("setup"):
            out += [r"{\small " + tex_text(prob["setup"]) + "}", ""]
        for part in prob["parts"]:
            p = _part_payload(prob["num"], part)
            sub = f"({p['id']}) {tex_text(p['title'])}"
            out.append(rf"\subsection*{{{sub}}}")
            out.append(r"\noindent\textbf{Q.}\enspace " + tex_text(p["question"]))
            out.append(r"\begin{enumerate}")
            for step in p["steps"]:
                out.append(r"\item " + tex_text(step))
            out.append(r"\end{enumerate}")
            if p.get("note"):
                out.append(r"{\small\textit{Note.}\enspace " + tex_text(p["note"]) + "}")
            out.append(r"\finalans{" + tex_text(p["final"]) + "}")
            out.append("")
    out += [r"\end{document}", ""]
    return "\n".join(out)


def emit_html() -> str:
    toc, body = [], []
    for prob in PROBLEMS:
        title = html_text(prob["title"])
        toc.append(f'<li><a href="#p{prob["num"]}">Problem {prob["num"]}. {title}</a></li>')
        body.append(f'<section id="p{prob["num"]}">')
        body.append(
            f'<h2>Problem {prob["num"]}. {title} '
            f'<span class="pts">({prob["points"]})</span></h2>'
        )
        if prob.get("setup"):
            body.append(f'<p class="setup">{html_text(prob["setup"])}</p>')
        for part in prob["parts"]:
            p = _part_payload(prob["num"], part)
            qid = f'hw{prob["num"]}{p["id"]}'
            body.append(f'<article class="part" id="{qid}">')
            body.append(
                f'<h3><span class="pid">{prob["num"]}.({p["id"]})</span> '
                f'{html_text(p["title"])}</h3>'
            )
            body.append(f'<p class="q"><strong>Q.</strong> {html_text(p["question"])}</p>')
            body.append('<ol class="write">')
            for step in p["steps"]:
                body.append(f"<li>{html_text(step)}</li>")
            body.append("</ol>")
            if p.get("note"):
                body.append(f'<p class="note"><em>Note.</em> {html_text(p["note"])}</p>')
            body.append(f'<div class="answer"><strong>Answer.</strong> {html_text(p["final"])}</div>')
            body.append("</article>")
        body.append("</section>")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(HW)} — Handwriting sheet · {html.escape(COURSE)}</title>
<link rel="stylesheet" href="{CSS}">
{mathjax_head(MATHJAX_LOCAL)}
<style>
  body.theory-hw .wrap {{ max-width: 52rem; }}
  .banner {{
    margin: .6rem 0 1rem; padding: .65rem .85rem;
    background: #f7f4ee; border: 1px solid #d2c7b0; border-radius: 5px;
    font-size: .95rem;
  }}
  .pts {{ color: var(--muted,#666); font-weight: 400; font-size: .75em; }}
  .setup {{ color: var(--muted,#555); font-size: .92rem; }}
  article.part {{
    margin: .9rem 0 1.15rem; padding-bottom: .85rem;
    border-bottom: 1px dashed var(--line,#ccc);
  }}
  article.part h3 {{ margin: 0 0 .35rem; font-size: 1.05rem; }}
  .pid {{ color: #6a5430; margin-right: .25rem; }}
  .q {{ margin: .25rem 0 .45rem; }}
  ol.write {{ margin: .25rem 0 .5rem 1.2rem; padding: 0; }}
  ol.write > li {{ margin: .35rem 0; }}
  .note {{ font-size: .92rem; color: #5a4a32; }}
  .answer {{
    margin: .55rem 0 0; padding: .55rem .75rem;
    background: #eef6ee; border: 1px solid #b7d0b7; border-radius: 4px;
  }}
  @media print {{
    nav.site, .fold-toolbar, .banner a {{ display: none !important; }}
    article.part {{ break-inside: avoid; }}
    body {{ font-size: 10.5pt; }}
  }}
</style>
</head>
<body class="theory-hw">
<div class="wrap">
  <nav class="site" aria-label="Site">
    <a href="../../index.html">Course</a>
    <a href="../index.html">Homeworks</a>
    <a href="./MLSE_HW1.pdf">HW1 PDF</a>
    <a href="./theory-solutions.html">Detailed walkthrough</a>
    <a href="./theory-solutions-handwrite.html" aria-current="page">Handwriting sheet</a>
    <a href="./theory/{OUT_PDF_NAME}">Handwrite PDF</a>
  </nav>
  <p class="crumb">{html.escape(COURSE)} · {html.escape(HW)} · handwriting</p>
  <h1>Homework 1 — Handwriting sheet</h1>
  <div class="banner">{html_text(INTRO)}
    PDF: <a href="./theory/{OUT_PDF_NAME}">{OUT_PDF_NAME}</a> ·
    LaTeX: <a href="./theory/hw1-theory-handwrite.tex">hw1-theory-handwrite.tex</a> ·
    Detailed: <a href="./theory-solutions.html">theory-solutions.html</a>.
  </div>
  <div class="meta-bar">
    <span>{html.escape(TERM)}</span>
    <span>31 parts · full answers · no study boxes</span>
  </div>
  <nav aria-label="Contents">
    <h2>Contents</h2>
    <ol>{''.join(toc)}</ol>
  </nav>
  {''.join(body)}
</div>
</body>
</html>
"""


def main() -> None:
    (ROOT / "student-handwrite-preamble.tex").write_text(PREAMBLE, encoding="utf-8")
    OUT_MD.write_text(emit_md(), encoding="utf-8")
    OUT_TEX.write_text(emit_tex(), encoding="utf-8")
    OUT_HTML.write_text(prerender_math(emit_html()), encoding="utf-8")
    n = sum(len(p["parts"]) for p in PROBLEMS)
    print(f"Wrote {OUT_MD}")
    print(f"Wrote {ROOT / 'student-handwrite-preamble.tex'}")
    print(f"Wrote {OUT_TEX}")
    print(f"Wrote {OUT_HTML}")
    print(f"parts: {n}; overrides: {len(OVERRIDES)}")


if __name__ == "__main__":
    main()
