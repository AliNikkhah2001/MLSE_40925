#!/usr/bin/env python3
"""Emit HW1 walkthrough markdown, LaTeX, and HTML from walkthrough_data.

Run:  python3 _emit_walkthrough.py   (then latexmk -pdf hw1-theory-qa.tex)
Math in the HTML is typeset at build time (inline SVG, no JavaScript needed): run `npm install` once in this
folder (mathjax-full, see package.json); without node the page falls back to runtime MathJax.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

from hints_data import HINTS
from walkgen_common import PREAMBLE, html_text, mathjax_head, prerender_math, tex_text
from walkthrough_data import COURSE, HW, INTRO, PROBLEMS, TERM


def _with_hints(prob_num: int, part: dict) -> dict:
    """Attach optional notation / watch / in_words hints for this part."""
    out = dict(part)
    hint = HINTS.get((prob_num, part["id"]))
    if hint:
        out.setdefault("notation", hint.get("notation", ""))
        out.setdefault("watch", hint.get("watch", ""))
        out.setdefault("in_words", hint.get("in_words", ""))
        if hint.get("visual"):
            out.setdefault("visual", hint.get("visual", ""))
    return out

ROOT = Path(__file__).resolve().parent
HW1 = ROOT.parent
OUT_MD = ROOT / "solutions-walkthrough.md"
OUT_TEX = ROOT / "hw1-theory-qa.tex"
OUT_PRE = ROOT / "student-walkthrough-preamble.tex"
OUT_HTML = HW1 / "theory-solutions.html"

CSS = "../../assets/student-theory.css"
MATHJAX_LOCAL = "../../assets/vendor/mathjax/es5/tex-chtml.js"


def render_body_md(part: dict) -> str:
    lines = [f"*What is being asked.* {part['asking']}\n"]
    if part.get("notation"):
        lines.append(f"**Notation hint.** {part['notation']}\n")
    if part.get("watch"):
        lines.append(f"*Watch the notation.* {part['watch']}\n")
    if part.get("in_words"):
        lines.append(f"**In words.** {part['in_words']}\n")
    if part.get("visual"):
        lines.append(f"**Picture / real-world.** {part['visual']}\n")
    lines.append(f"**Warm-up.** {part['example']}\n")
    for i, step in enumerate(part["steps"], 1):
        lines.append(f"**Step {i}.** {step['text']}")
        lines.append(f"\n\n*{step['why']}*\n" if step.get("why") else "")
    lines.append(f"**Corner case.** {part['corner']}\n")
    lines.append(f"**Putting it together.** {part['final']}\n")
    return "\n".join(lines)


def render_body_tex(part: dict) -> str:
    c = ["\\begin{thinkbox}\n" + tex_text(part["asking"]) + "\n\\end{thinkbox}\n"]
    if part.get("notation"):
        c.append("\\begin{notationbox}\n" + tex_text(part["notation"]) + "\n\\end{notationbox}\n")
    if part.get("watch"):
        c.append("\\begin{watchbox}\n" + tex_text(part["watch"]) + "\n\\end{watchbox}\n")
    if part.get("in_words"):
        c.append("\\begin{inwordsbox}\n" + tex_text(part["in_words"]) + "\n\\end{inwordsbox}\n")
    if part.get("visual"):
        c.append("\\begin{visualbox}\n" + tex_text(part["visual"]) + "\n\\end{visualbox}\n")
    c.append("\\begin{exbox}\n" + tex_text(part["example"]) + "\n\\end{exbox}\n")
    for i, step in enumerate(part["steps"], 1):
        c.append(f"\\stephead{{Step {i}}} {tex_text(step['text'])}\n")
        if step.get("why"):
            c.append("\\why{" + tex_text(step["why"]) + "}\n")
    c.append("\\begin{cornerbox}\n" + tex_text(part["corner"]) + "\n\\end{cornerbox}\n")
    c.append("\\finalans{" + tex_text(part["final"]) + "}\n")
    return "\n".join(c)


def render_body_html(part: dict) -> str:
    c = [f'<div class="think">{html_text(part["asking"])}</div>\n']
    if part.get("notation"):
        c.append(f'<div class="notation">{html_text(part["notation"])}</div>\n')
    if part.get("watch"):
        c.append(f'<div class="watch">{html_text(part["watch"])}</div>\n')
    if part.get("in_words"):
        c.append(f'<div class="inwords">{html_text(part["in_words"])}</div>\n')
    if part.get("visual"):
        c.append(f'<div class="visual">{html_text(part["visual"])}</div>\n')
    c.append(f'<div class="example">{html_text(part["example"])}</div>\n')
    for i, step in enumerate(part["steps"], 1):
        c.append(f'<div class="step">\n<span class="step-title">Step {i}.</span>\n<p>{html_text(step["text"])}</p>\n')
        if step.get("why"):
            c.append(f'<p class="why">{html_text(step["why"])}</p>\n')
        c.append("</div>\n")
    c.append(f'<div class="corner">{html_text(part["corner"])}</div>\n')
    c.append(f'<div class="final">{html_text(part["final"])}</div>\n')
    return "".join(c)


def emit_md() -> str:
    out = [f"# {COURSE} — {HW} theory solutions\n", f"*{TERM}*\n", INTRO + "\n"]
    for prob in PROBLEMS:
        out.append(f"\n---\n\n## Problem {prob['num']}. {prob['title']} ({prob['points']})\n")
        if prob.get("setup"):
            out.append(prob["setup"] + "\n")
        for part in prob["parts"]:
            part = _with_hints(prob["num"], part)
            out.append(f"\n### ({part['id']}) {part['title']}\n")
            out.append(f"\n**Question.** {part['question']}\n")
            out.append("\n" + render_body_md(part))
    out.append("\n")
    return "\n".join(out)


def emit_tex() -> str:
    out = [r"\documentclass[11pt,a4paper]{article}", r"\input{student-walkthrough-preamble}",
           rf"\title{{{HW} -- theory solutions\\[0.35em]\large {tex_text(COURSE)}}}",
           r"\author{Problems 1--11}", rf"\date{{{tex_text(TERM)}}}",
           r"\begin{document}", r"\maketitle", r"\noindent " + tex_text(INTRO), "", r"\tableofcontents", ""]
    for prob in PROBLEMS:
        sec = f"Problem {prob['num']}. {tex_text(prob['title'])} ({prob['points']})"
        out.append(rf"\section*{{{sec}}}\addcontentsline{{toc}}{{section}}{{{sec}}}")
        if prob.get("setup"):
            out += [tex_text(prob["setup"]), ""]
        for part in prob["parts"]:
            part = _with_hints(prob["num"], part)
            sub = f"({part['id']}) {tex_text(part['title'])}"
            out.append(rf"\subsection*{{{sub}}}\addcontentsline{{toc}}{{subsection}}{{{sub}}}")
            out += [r"\begin{hwqbox}", tex_text(part["question"]), r"\end{hwqbox}",
                    r"\begin{hwsolbox}", render_body_tex(part), r"\end{hwsolbox}", ""]
    out += [r"\end{document}", ""]
    return "\n".join(out)


def emit_html() -> str:
    toc, body = [], []
    for prob in PROBLEMS:
        title = html_text(prob["title"])
        toc.append(f'<li><a href="#p{prob["num"]}">Problem {prob["num"]}. {title}</a></li>')
        body.append(f'<section id="p{prob["num"]}">')
        body.append(f'<h2>Problem {prob["num"]}. {title} '
                    f'<span style="color:var(--muted);font-weight:400">({prob["points"]})</span></h2>')
        if prob.get("setup"):
            body.append(f'<p class="lede">{html_text(prob["setup"])}</p>')
        for part in prob["parts"]:
            part = _with_hints(prob["num"], part)
            qid = f'q{prob["num"]}{part["id"]}'
            pt = html_text(part["title"])
            body.append(
                f'<details class="qa q" id="{qid}" open>\n'
                f'  <summary><span class="kind">Question</span>'
                f'<span class="summary-title">{prob["num"]}.({part["id"]}) · {pt}</span></summary>\n'
                f'  <div class="qa-body"><p>{html_text(part["question"])}</p></div>\n</details>')
            body.append(
                f'<details class="qa a" id="{qid}-sol">\n'
                f'  <summary><span class="kind">Solution</span>'
                f'<span class="summary-title">{prob["num"]}.({part["id"]}) · solution</span></summary>\n'
                f'  <div class="qa-body">\n{render_body_html(part)}  </div>\n</details>')
        body.append("</section>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(HW)} — Theory solutions · {html.escape(COURSE)}</title>
<link rel="stylesheet" href="{CSS}">
{mathjax_head(MATHJAX_LOCAL)}
<style>
  .fold-toolbar {{ display:flex; gap:10px; flex-wrap:wrap; margin:.6rem 0 1rem; }}
  .fold-toolbar button {{ font:inherit; font-size:14px; padding:.35rem .7rem; border:1px solid var(--line,#ccc); background:var(--paper,#fff); border-radius:4px; cursor:pointer; }}
</style>
</head>
<body class="theory-hw">
<div class="wrap">
  <nav class="site" aria-label="Site">
    <a href="../../index.html">Course</a>
    <a href="../index.html">Homeworks</a>
    <a href="./MLT_HW1.pdf">HW1 PDF</a>
    <a href="./study/hw1-theory-guide.html">Study guide</a>
    <a href="./theory-solutions.html" aria-current="page">Theory solutions</a>
    <a href="./theory-solutions-handwrite.html">Handwriting sheet</a>
    <a href="./theory/hw1-theory-qa.pdf">Solutions PDF</a>
  </nav>
  <p class="crumb">{html.escape(COURSE)} · {html.escape(HW)}</p>
  <h1>Homework 1 — Theory solutions</h1>
  <p class="lede">{html_text(INTRO)}</p>
  <div class="meta-bar">
    <span>{html.escape(TERM)}</span>
    <span>Handout: <a href="./MLT_HW1.pdf">MLT_HW1.pdf</a></span>
    <span>Markdown: <a href="./theory/solutions-walkthrough.md">solutions-walkthrough.md</a></span>
    <span>LaTeX/PDF: <a href="./theory/hw1-theory-qa.tex">tex</a> · <a href="./theory/hw1-theory-qa.pdf">pdf</a></span>
    <span>Handwriting: <a href="./theory-solutions-handwrite.html">HTML</a> · <a href="./theory/hw1-theory-handwrite.pdf">PDF</a></span>
  </div>
  <div class="fold-toolbar"><button type="button" id="expand-all">Expand all</button><button type="button" id="collapse-all">Collapse all</button></div>
  <nav aria-label="Contents">
    <h2>Contents</h2>
    <ol>
      {''.join(toc)}
    </ol>
  </nav>
  {''.join(body)}
<script>
(function () {{
  var all = function () {{ return Array.prototype.slice.call(document.querySelectorAll('details.qa')); }};
  var e = document.getElementById('expand-all'), c = document.getElementById('collapse-all');
  if (e) e.addEventListener('click', function () {{ all().forEach(function (d) {{ d.open = true; }}); }});
  if (c) c.addEventListener('click', function () {{ all().forEach(function (d) {{ d.open = false; }}); }});
}})();
</script>
</div>
</body>
</html>
"""


def main() -> None:
    OUT_MD.write_text(emit_md(), encoding="utf-8")
    OUT_PRE.write_text(PREAMBLE, encoding="utf-8")
    OUT_TEX.write_text(emit_tex(), encoding="utf-8")
    OUT_HTML.write_text(prerender_math(emit_html()), encoding="utf-8")
    for p in (OUT_MD, OUT_PRE, OUT_TEX, OUT_HTML):
        print(f"Wrote {p}")


if __name__ == "__main__":
    main()
