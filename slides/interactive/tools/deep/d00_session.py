"""Deep deck: 00-session — How this interactive session works."""

from __future__ import annotations

from ._lib import (
    COURSE_SITE,
    DEEP_TEACH,
    HUYEN,
    INTERACTIVE_README,
    L1,
    L2,
    RULES,
    SCULLEY,
    box,
    deck,
    micro_quiz_host,
    p,
    slide,
)

SVG_MODULE_MAP = """
<figure class="media" aria-label="Module map from session to practice">
<svg viewBox="0 0 760 260" width="100%" role="img">
  <rect x="20" y="100" width="90" height="60" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="65" y="135" text-anchor="middle" font-size="13" font-weight="700">00</text>
  <rect x="140" y="40" width="110" height="50" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="195" y="70" text-anchor="middle" font-size="12" font-weight="700">01a–01e</text>
  <rect x="140" y="170" width="110" height="50" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="195" y="200" text-anchor="middle" font-size="12" font-weight="700">02a–02c</text>
  <rect x="290" y="100" width="100" height="60" rx="8" fill="#e8f5ee" stroke="#2a6b4a"/>
  <text x="340" y="135" text-anchor="middle" font-size="13" font-weight="700">03 data</text>
  <rect x="420" y="100" width="110" height="60" rx="8" fill="#e8f5ee" stroke="#2a6b4a"/>
  <text x="475" y="135" text-anchor="middle" font-size="12" font-weight="700">04 train/mon</text>
  <rect x="560" y="100" width="100" height="60" rx="8" fill="#e8f5ee" stroke="#2a6b4a"/>
  <text x="610" y="135" text-anchor="middle" font-size="12" font-weight="700">05 deploy</text>
  <rect x="680" y="100" width="60" height="60" rx="8" fill="#f5e8f0" stroke="#6b2a5a"/>
  <text x="710" y="135" text-anchor="middle" font-size="13" font-weight="700">06</text>
  <path d="M110 130 L140 65" stroke="#444" stroke-width="1.5"/>
  <path d="M110 130 L140 195" stroke="#444" stroke-width="1.5"/>
  <path d="M250 65 L290 120" stroke="#444" stroke-width="1.5"/>
  <path d="M250 195 L290 140" stroke="#444" stroke-width="1.5"/>
  <path d="M390 130 L420 130" stroke="#444" stroke-width="1.5"/>
  <path d="M530 130 L560 130" stroke="#444" stroke-width="1.5"/>
  <path d="M660 130 L680 130" stroke="#444" stroke-width="1.5"/>
  <text x="380" y="30" text-anchor="middle" font-size="14" font-weight="700" fill="#1c3a52">Study path: systems before tools</text>
</svg>
<figcaption>00 orients chrome; 01–02 build vocabulary; 03–05 deepen loops; 06 practices without skipping earlier decks.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — what is this interactive session?",
            box(
                "think",
                "What are we trying to understand?",
                "<p>I keep opening Lecture PDFs, skimming a slide titled “MLOps,” and then forgetting how the pieces "
                "fit. This interactive session is supposed to be a guided path through ML <em>systems</em> — data "
                "contracts, interfaces, serving, monitoring, and the loops between them — not another pile of "
                "optimizer formulas. Before I chase tool logos, I need a map of how these decks are meant to be used.</p>",
            )
            + p(
                "Core idea (hop 0): an <dfn>interactive teaching deck</dfn> is a JSON-backed Student Walkthrough — "
                "orient, warm-up, stepped explanation with italic <em>why</em>, corner cases, practice, then takeaway — "
                "served in a browser shell with keyboard chrome. You need this framing because every later module "
                "assumes you study that way instead of hunting for the boxed answer on slide one."
            )
            + box(
                "prereq",
                "Two-hop map for this module",
                "<ul><li><strong>Hop 1:</strong> slide box roles; keyboard/chrome; module map 01→06.</li>"
                "<li><strong>Hop 2:</strong> why systems before models; how lecture PDFs link to decks.</li></ul>",
            ),
            sources=[INTERACTIVE_README, L1, L2, DEEP_TEACH],
        ),
        slide(
            "History — why walkthrough decks exist in this course",
            p(
                "MLSE’s official site and Lecture 1–2 PDFs already exist as lecture artifacts. The interactive shell "
                "grew because Master’s students (me included) bounce between PDFs and forget the socio-technical "
                "story: Sculley’s tiny ML box, Huyen’s design questions, Rules of ML Phase I. Walkthrough decks "
                "borrow the same slow note-taking style required for theory homework so “systems” stops feeling "
                "like optional HR fluff."
            )
            + box(
                "def",
                "Glossary — Student Walkthrough",
                "<p>A <dfn>Student Walkthrough</dfn> is the course writing format: never jump to the final answer; "
                "warm up with toys; derive with <em>why</em>; play with corner cases; practice; then box the "
                "takeaway. Deep teaching adds two-hop prerequisites, quizzes, diagrams, and playgrounds.</p>",
            )
            + box(
                "def",
                "Glossary — chrome (first use)",
                "<p><dfn>Chrome</dfn> means the deck UI shell around slide content — nav, T/S/F shortcuts, "
                "drawers, URL params, source chips — study tooling, not decoration.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m locating the session historically so the chrome feels like study tooling, "
                "not a toy UI.</em></p>",
            )
            + p(
                "Outside this repo the same idea shows up as annotated lecture notes and SRE runbook-style "
                "checklists: process that teaches failure modes, not just definitions."
            ),
            sources=[COURSE_SITE, DEEP_TEACH, SCULLEY, HUYEN, RULES],
        ),
        slide(
            "Hop 2 — why systems before models",
            p(
                "Hop 2 prerequisite: before tooling or GenAI cost ledgers make sense, I need the claim that "
                "production ML fails in the surrounding system. Sculley’s NeurIPS 2015 paper draws a tiny "
                "<strong>ML code</strong> box inside glue, data, config, monitoring, and serving. Huyen and "
                "Rules of ML translate that into student language: keep the first model simple; invest in "
                "infrastructure and measurement."
            )
            + box(
                "example",
                "Warm-up numbers",
                "<p>Lecture 1’s rough line: ~85% of ML projects never ship. If a lab trains 20 models, about "
                "\\(0.15 \\times 20 = 3\\) might ship. The other seventeen are usually labels, ownership, latency "
                "SLOs, or metric fights — not “Adam vs SGD.” That count is why module order puts <strong>01a</strong> "
                "before MLOps catalogs.</p>",
            )
            + box(
                "whatif",
                "Corner / what if",
                "<p>What if I skip 01 and jump to platform YAML? I will memorize logos without knowing which "
                "failure each tool is supposed to prevent — classic cargo-cult MLOps.</p>",
            )
            + p(
                "You need this hop because the session map is pedagogical, not alphabetical: systems vocabulary "
                "first, then lifecycle, then deeper data/train/deploy loops."
            ),
            sources=[SCULLEY, HUYEN, RULES, L1],
        ),
        slide(
            "Hop 2 — how lecture PDFs link to decks",
            p(
                "Each deck cites local Lecture PDFs via source chips (open with <strong>S</strong>). Deck "
                "<strong>01*</strong> maps onto Lecture 1 subsections (why systems, design, GenAI cost, research vs "
                "production, code↔data). Deck <strong>02*</strong> maps onto Lecture 2’s life-cycle / data-centric / "
                "MLOps myths. Modules <strong>03–05</strong> are inferred systems foundations that extend those "
                "themes where homework is not yet released."
            )
            + box(
                "example",
                "Concrete link habit",
                "<p>After slide 4 of any deck, I open the cited PDF page, underline one sentence, and write a "
                "one-line what-if in my notes. That 90-second loop beats rereading the whole PDF cold later.</p>",
            )
            + box(
                "def",
                "Glossary — source chip",
                "<p>A <dfn>source chip</dfn> is a clickable citation under a slide (local PDF or paper URL). It is "
                "how the deck stays honest about where a claim came from instead of floating as AI summary prose.</p>",
            )
            + box(
                "intuition",
                "Why this hop",
                "<p><em>Without PDF↔deck links, interactive slides become a second, contradictory curriculum.</em></p>",
            ),
            sources=[L1, L2, INTERACTIVE_README, COURSE_SITE],
        ),
        slide(
            "Warm-up — click around once before reading hard",
            box(
                "example",
                "Warm-up checklist",
                "<p>Do this now, tiny and concrete:</p>"
                "<ol>"
                "<li>Open the module picker and select <strong>01a · Why ML systems?</strong></li>"
                "<li>Press <strong>T</strong> — every module should list.</li>"
                "<li>Press <strong>S</strong> — sources drawer with lecture PDFs / papers.</li>"
                "<li>Arrow back here with ← and confirm the URL still has <code>?deck=</code> / <code>slide=</code>.</li>"
                "</ol>",
            )
            + p(
                "I am checking that JSON decks load over HTTP. If fetch fails, I am probably on "
                "<code>file://</code> and the browser blocked loading — fix the local server "
                "(<code>python3 slides/interactive/serve.py</code> or a courses-tree http.server) before studying "
                "content. Bookmarking a stuck slide only works if query params survive."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Chrome bugs masquerade as “I don’t understand systems.” Separating tooling failures from "
                "concept failures saves an evening.</em></p>",
            )
            + box(
                "whatif",
                "What if T/S do nothing?",
                "<p>Hard-refresh, confirm you are not in a broken iframe, and re-check the README serve instructions "
                "before blaming the material.</p>",
            ),
            sources=[INTERACTIVE_README],
        ),
        slide(
            "Hop 1 — how a walkthrough slide is built",
            p(
                "Hop 1: each topic tries to follow the same rhythm I use on homework theory. (1) Restate what we "
                "are asking. (2) Tiny numeric or product scenario. (3) Explain slowly with italic <em>why</em> "
                "asides — if I cancel a term or skip a constraint, I say why. (4) Corner cases and broken "
                "assumptions. (5) Practice plus an exam-style prompt. (6) Pointer to the PDF or next module."
            )
            + box(
                "def",
                "Glossary — box roles",
                "<p><dfn>Box roles</dfn> are CSS classes on asides: <code>think</code> (orient), <code>example</code> "
                "(warm-up), <code>intuition</code> (why), <code>whatif</code>/<code>watch</code> (corners), "
                "<code>practice</code>, <code>result</code> (takeaway), <code>hwq</code>/<code>hwsol</code>, "
                "<code>def</code>/<code>prereq</code>. They are study cues, not decoration.</p>",
            )
            + box(
                "def",
                "Glossary — micro-quiz",
                "<p>A <dfn>micro-quiz</dfn> is a short end-of-module check (≥3 items) with choices, a committed "
                "answer, and a one-line <em>why</em> — not a graded exam. It forces retrieval on chrome, hops, and "
                "what-ifs before you declare the deck “done.”</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>The takeaway is supposed to come late. If the first paragraph already “solves” the topic, "
                "the slide was written wrong for this course.</em></p>",
            )
            + p(
                "Deep modules also add a micro-quiz, a playground when the platform allows, and a diagram. That "
                "is the density bar from DEEP_TEACHING.md — short definition-only slides fail."
            ),
            sources=[DEEP_TEACH, INTERACTIVE_README],
        ),
        slide(
            "Hop 1 — keyboard and chrome",
            p(
                "Hop 1 chrome literacy: <strong>Next / Prev</strong> buttons, ← →, Space, PageUp/PageDown move "
                "slides. <strong>T</strong> opens contents; <strong>S</strong> opens sources; <strong>F</strong> "
                "toggles fullscreen. Chips under a slide open the Lecture PDF or a paper. The URL keeps "
                "<code>?deck=…&amp;slide=…</code> so I can bookmark a stuck point and send it to a study partner."
            )
            + box(
                "def",
                "Glossary — chrome",
                "<p><dfn>Chrome</dfn> here means the deck UI shell around the slide body — nav buttons, keyboard "
                "shortcuts, contents/sources drawers, fullscreen, URL query params, and source chips — not the "
                "browser window chrome in the CSS sense. You need it as study tooling so logistics failures do "
                "not masquerade as concept failures.</p>",
            )
            + box(
                "example",
                "Numeric chrome drill",
                "<p>Time yourself: from this slide, open T, jump to 02a, open S, return here. Target under 30 "
                "seconds. If it takes minutes, the map is not yet muscle memory — practice before hard content.</p>",
            )
            + box(
                "def",
                "Glossary — deck / slide index",
                "<p>A <dfn>deck</dfn> is one JSON file (a module). A <dfn>slide index</dfn> is the 0- or 1-based "
                "position inside that deck reflected in the URL — your bookmark unit.</p>",
            )
            + box(
                "whatif",
                "What if I study on a phone?",
                "<p>Keyboard shortcuts shrink; use on-screen next/prev and the contents control. Prefer a laptop "
                "for playgrounds (Pyodide) later in the course.</p>",
            ),
            sources=[INTERACTIVE_README],
        ),
        slide(
            "Hop 1 — map of modules (don’t skip 01)",
            p(
                "The session map is intentional: <strong>00</strong> orients chrome and study habits; "
                "<strong>01a–01e</strong> build Lecture 1 vocabulary (why systems, design, GenAI cost, research vs "
                "prod, coupling/efficiency); <strong>02a–02c</strong> build Lecture 2 phases (iterative lifecycle, "
                "data-centric, MLOps myths/tools); <strong>03–05</strong> deepen the data → train/eval/monitor → "
                "deploy loops; <strong>06</strong> practices synthesis while HW is unreleased. Skipping straight "
                "to 06 for “exam vibes” is how I pattern-match answers without the life-cycle words the course "
                "keeps repeating."
            )
            + SVG_MODULE_MAP
            + box(
                "example",
                "Warm-up — name one failure mode per hub",
                "<p>Before opening 01a: say aloud one failure for 01 (tiny ML box drowned in glue), one for 02 "
                "(silent objective drift), one for 03–05 (label/schema skew; offline≠online; canary without "
                "rollback), one for 06 (skimming sketches). If a hub is blank, that is where to study next — not "
                "where to skip.</p>",
            )
            + box(
                "intuition",
                "Why the map is a hop-1 idea",
                "<p><em>Without a map I treat each deck as trivia. With a map I know which failure mode I’m "
                "supposed to be collecting vocabulary for.</em></p>",
            )
            + box(
                "whatif",
                "What if I only “finish” 00 and jump to tooling blogs?",
                "<p>Then the map never becomes muscle memory — I will buy platforms without knowing which "
                "pain each tool is supposed to prevent. Stay on 01a next.</p>",
            ),
            sources=[L1, L2, INTERACTIVE_README],
        ),
        slide(
            "Applications — study loop as systems practice",
            p(
                "Application inside the course: every later deck assumes you can open sources, recite a takeaway "
                "late, and invent a what-if. Application outside: the same loop is how good on-call engineers "
                "read runbooks — orient, toy scenario, why, failure mode, practice the page-out, then the rule. "
                "Treating session logistics as optional is how “I reviewed the slides” becomes false confidence "
                "in an oral exam or design interview."
            )
            + box(
                "example",
                "One-week study sketch",
                "<p>Mon 01a–01b; Tue 01c–01e; Wed 02a–02c; Thu 03–04; Fri 05 + one timed Q from 06. After each "
                "deck: one PDF underline + one spoken sentence without notes. That is ~5 spoken claims/week. If "
                "a week collapses, keep 01a + one what-if rather than half of everything.</p>",
            )
            + box(
                "intuition",
                "Why applications here",
                "<p><em>If “how to use the session” stays meta forever, I never convert chrome into learning "
                "outcomes.</em></p>",
            )
            + p(
                "When homework theory appears, map each part onto a module and add a “Sample from HW…” aside into "
                "the matching deck rather than inventing a parallel track — that is the packaging rule from "
                "AGENTS.md. Until then, the study loop above is the systems practice: owners, next actions, and "
                "failure modes written down."
            ),
            sources=[DEEP_TEACH, COURSE_SITE, L1],
        ),
        slide(
            "Playground — plan a four-line study loop",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I am not training a model. I am forcing a concrete study plan into code so “I’ll review "
                "systems sometime” becomes four printable fields. Edit the strings; print the plan; notice when "
                "a field is still a vibe.</p>",
            )
            + box(
                "intuition",
                "Why a planning playground",
                "<p><em>Why:</em> session logistics fail the same way ML projects fail — missing owners and "
                "missing next actions. A tiny ledger makes the gap visible.</p>",
            )
            + """<pre class="playground">
# Four-line study loop for today's MLSE session
plan = {
    "deck_today": "01a-why-systems",
    "pdf_after_slide_4": "01-Introduction.pdf — Sculley tiny-box figure",
    "what_if_I_invent": "What if the only feature-join owner is on leave?",
    "spoken_sentence": "The model file is a small fraction of the production surface.",
}
for k, v in plan.items():
    ok = bool(str(v).strip()) and "TODO" not in str(v).upper()
    print(f"{k}: {'ok' if ok else 'EMPTY'} → {v}")
print("READY?" , "yes" if all(str(v).strip() and "TODO" not in str(v).upper() for v in plan.values()) else "no — fill blanks")
</pre>""",
            sources=[INTERACTIVE_README, DEEP_TEACH],
        ),
        slide(
            "Corner cases & what-ifs",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if I only read module 06 “for the exam”? I will pattern-match without lifecycle words.</li>"
                "<li>What if I study on <code>file://</code>? Decks may not load; I misdiagnose as content failure.</li>"
                "<li>What if I skip source chips? Claims become unanchored AI-summary vibes.</li>"
                "<li>What if I rush takeaways to slide one mentally? I violate the walkthrough contract.</li>"
                "<li>What if ε→0 time this week? Still do 01a + one what-if rather than half of everything.</li>"
                "<li>What if T/S shortcuts work but I never open a Lecture PDF? Chrome literacy without sources "
                "is still unanchored study.</li>"
                "</ul>",
            )
            + p(
                "Each what-if is a study-process failure mode, analogous to production process failures later "
                "decks discuss. Treating session hygiene as optional is how “I reviewed the slides” becomes "
                "false confidence in an oral exam. The fix is usually a tiny loop — open one chip, invent one "
                "what-if — not another binge of half-finished modules."
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not confuse knowing keyboard shortcuts with knowing why systems design exists. Chrome "
                "is necessary; 01a is the substance bridge. A perfect 30-second T/S drill still fails if the "
                "spoken takeaway never appears.</p>",
            ),
            sources=[L1, DEEP_TEACH],
        ),
        slide(
            "Practice + sample meta-question",
            box(
                "practice",
                "Practice",
                "<p>Write a 4-line plan in your notes: (1) which deck today, (2) which lecture PDF page after "
                "slide 4, (3) one what-if you invent, (4) one sentence you will say out loud without looking. "
                "Then run the playground and compare.</p>"
                "<p><em>Why these four lines?</em> (1) picks a hop-0 target so you do not wander the catalog. "
                "(2) forces a lecture PDF bridge before intuition freezes into slide-only memory. (3) is the "
                "corner-case muscle this whole deep-teaching format trains. (4) is a retrieval check: if you "
                "cannot say the takeaway without looking, you only recognized the box titles. After the "
                "playground, mark which of the four lines you skipped — that skip is usually the next study "
                "debt.</p>",
            )
            + box(
                "hwq",
                "Sample exam-style / HW scaffold",
                "<p>In two sentences: why does this course treat “you’ve trained a model, now what?” as the "
                "central question rather than “which architecture wins ImageNet?”</p>",
            )
            + box(
                "hwsol",
                "Sketch (try first)",
                "<p>Because production failure usually sits in data, metrics, serving, and iteration — the "
                "surrounding system — not only in the loss. Architecture choice is one component inside a larger "
                "socio-technical loop (Sculley / Lecture 1).</p>",
            ),
            sources=[L1, SCULLEY],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further study",
                "<p>Canonical format: <code>courses/_shared/student-walkthrough/</code> and DEEP_TEACHING.md. "
                "Course hub: sut-ce-courses MLSE site. Next: <strong>01a · Why ML systems?</strong> — start with "
                "the 85% statistic and the Sculley tiny-box picture. Keep Huyen Ch.1 and Rules of ML Phase I nearby.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Serve over HTTP, walk modules in order (systems before tools), use box roles as study cues, "
                "and keep takeaways at the end of each topic. The session exists to make Lecture 1–2 operable "
                "as a mental model, not as a PDF graveyard.</p>",
            )
            + p(
                "If you remember one habit from 00, remember: open a source chip and invent a what-if before you "
                "declare a deck “done.”"
            ),
            sources=[DEEP_TEACH, COURSE_SITE, L1, SCULLEY, HUYEN],
        ),
        slide(
            "Micro-quiz — session logistics & intent",
            micro_quiz_host(
                "This micro-quiz checks chrome literacy, hop-2 systems-before-models motivation, and a "
                "what-breaks study-process question. I commit to each choice before revealing the why — "
                "guessing with the explanation open does not count as retrieval practice.",
                "Can I explain, without scrolling, why JSON decks need HTTP instead of file://, why the "
                "takeaway is supposed to land late in a walkthrough, and why module 06 alone cannot substitute "
                "for the 01→05 life-cycle vocabulary the exams assume?",
                "Mental replay: Student Walkthrough order (orient → warm-up → steps with italic why → corner → "
                "practice → takeaway), source chips for Lecture 1–2 PDFs, keyboard T/S/F, module map 00 through 06, "
                "and Sculley’s tiny ML-code box inside a large glue rectangle.",
                "I treat the micro-quiz like a grade and peek at every why — then I memorize phrasing without "
                "retrieval. I jump straight to module 06 for exam patterns while skipping labeling gates and "
                "canary stories — that passes clicks here but fails spoken trade-off answers in an interview.",
                "Answer from session chrome plus Lecture 1 motivation, not tool logos. If two choices sound "
                "plausible, I say out loud which production failure Sculley is pointing at (data, serve, monitor, "
                "ownership) before I click.",
            ),
            sources=[INTERACTIVE_README, L1, SCULLEY, DEEP_TEACH],
            quiz=[
                {
                    "q": "Why does this course put “systems” orientation before MLOps tool catalogs?",
                    "choices": [
                        "Because GPUs are illegal without a systems lecture",
                        "Because production failures usually live in data/serving/ownership around a small ML box",
                        "Because ImageNet architectures are deprecated",
                        "Because JSON decks cannot load tool names",
                    ],
                    "answer": "Because production failures usually live in data/serving/ownership around a small ML box",
                    "why": "Sculley/Lecture 1: model code is a tiny fraction; tools without failure-mode vocabulary become cargo cult.",
                },
                {
                    "q": "You open the interactive site via file:// and decks fail to load. Best first diagnosis?",
                    "choices": [
                        "The scaling-law exponents are wrong",
                        "HTTP serve is required so fetch can load JSON decks",
                        "You must skip to module 06",
                        "KaTeX cannot render without a GPU",
                    ],
                    "answer": "HTTP serve is required so fetch can load JSON decks",
                    "why": "Warm-up in 00: file:// often blocks fetch; use serve.py / http.server.",
                },
                {
                    "q": "In Student Walkthrough order, where should the boxed takeaway usually appear?",
                    "choices": [
                        "In the first paragraph",
                        "After orient, warm-up, derivation/why, and corner practice — late in the topic",
                        "Only in the PDF, never in slides",
                        "Only inside the playground",
                    ],
                    "answer": "After orient, warm-up, derivation/why, and corner practice — late in the topic",
                    "why": "Walkthrough contract: never jump to the final answer.",
                },
                {
                    "q": "What breaks if you only study module 06 practice prompts?",
                    "choices": [
                        "Nothing — practice replaces lectures",
                        "You pattern-match answers without lifecycle/systems vocabulary from 01–05",
                        "Source chips uninstall themselves",
                        "Latency SLOs become undefined in math",
                    ],
                    "answer": "You pattern-match answers without lifecycle/systems vocabulary from 01–05",
                    "why": "Module map warning: 06 assumes earlier words for trade-off answers.",
                },
            ],
        ),
    ]
    return deck("00-session", "How this session works", slides)
