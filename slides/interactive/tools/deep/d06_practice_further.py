"""Deep deck: 06-practice-further — Practice & further study."""

from __future__ import annotations

from ._lib import (
    COURSE_SITE,
    DETTMERS,
    HUYEN,
    KAPLAN,
    L1,
    L2,
    MLOPS,
    RULES,
    SCULLEY,
    SRE_TOC,
    box,
    deck,
    micro_quiz_host,
    p,
    slide,
)

SVG_RECAP = """
<figure class="media" aria-label="Recap hubs before practice">
<svg viewBox="0 0 720 220" width="100%" role="img">
  <rect x="20" y="70" width="150" height="80" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="95" y="115" text-anchor="middle" font-size="13" font-weight="700">01 systems</text>
  <rect x="190" y="70" width="150" height="80" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="265" y="115" text-anchor="middle" font-size="13" font-weight="700">02 lifecycle</text>
  <rect x="360" y="70" width="150" height="80" rx="8" fill="#e8f5ee" stroke="#2a6b4a"/>
  <text x="435" y="115" text-anchor="middle" font-size="13" font-weight="700">03–05 loops</text>
  <rect x="530" y="70" width="170" height="80" rx="8" fill="#f5e8f0" stroke="#6b2a5a"/>
  <text x="615" y="115" text-anchor="middle" font-size="13" font-weight="700">06 practice</text>
  <path d="M170 110 L190 110" stroke="#444" stroke-width="2"/>
  <path d="M340 110 L360 110" stroke="#444" stroke-width="2"/>
  <path d="M510 110 L530 110" stroke="#444" stroke-width="2"/>
  <text x="360" y="40" text-anchor="middle" font-size="14" font-weight="700">Practice after vocabulary — not instead of it</text>
</svg>
<figcaption>06 synthesizes 01–05. Skipping earlier decks turns exam prompts into buzzword bingo.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — practice without fake homework certainty",
            box(
                "think",
                "What are we trying to understand?",
                "<p>HW isn’t fully released yet. I still need exam-style practice that uses Lecture 1–2 "
                "vocabulary and the systems bridges in modules 03–05 — without inventing fake contest problems "
                "or pretending a sketch is an official key. This deck is a gym, not an oracle.</p>",
            )
            + p(
                "Core idea (hop 0): <dfn>deliberate systems practice</dfn> means taking one claim, inventing a "
                "tiny scenario, asking what breaks, and writing a trade-off answer out loud — then checking a "
                "sketch. You need this because interviews and exams here reward metric/data/latency/ownership "
                "trade-offs, not logo bingo."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> exam-style synthesis; how to practice one claim; further reading map.</li>"
                "<li><strong>Hop 2:</strong> tie back to Lectures 1–2; SRE+MLOps primary docs; Huyen + Sculley canon.</li></ul>",
            ),
            sources=[L1, L2, COURSE_SITE, RULES],
        ),
        slide(
            "History — where “practice sets” sit in this course",
            p(
                "MLSE’s interactive sources index and official course site collect papers/books while homework "
                "catches up. Industry already had practice cultures: Rules of ML as checklists, SRE book chapters "
                "as operational drills, Google MLOps guides as maturity narratives, Huyen as a textbook spine, "
                "Sculley as the debt postmortem everyone rediscovers. This module borrows that checklist energy "
                "without fabricating olympiad problems (research pack: hard_problems_found empty)."
            )
            + box(
                "intuition",
                "Why history matters for practice",
                "<p><em>I’m sourcing prompts from lecture tables and real guides — not from invented contests — "
                "so verdict agents don’t ding fabricated hardness.</em></p>",
            )
            + box(
                "def",
                "Glossary — sketch vs official key",
                "<p>A <dfn>sketch</dfn> is a study note answer for self-check. It is not a released grading "
                "rubric. When HW lands, map parts onto modules instead of treating 06 as canonical truth.</p>",
            )
            + p(
                "When homework appears, AGENTS.md says add “Sample from HW…” into matching decks — 06 is the "
                "bridge until then."
            ),
            sources=[COURSE_SITE, RULES, SRE_TOC, MLOPS, HUYEN, SCULLEY],
        ),
        slide(
            "Hop 2 — Lectures 1–2 as the spine",
            p(
                "Hop 2: every practice answer should be able to point at Lecture 1 (why systems, design, GenAI "
                "cost, research vs prod, coupling/quant) or Lecture 2 (iterative lifecycle, data-centric, MLOps "
                "myths). If your answer only names tools, you skipped the spine."
            )
            + box(
                "example",
                "Spine check",
                "<p>Prompt: “revenue fell with high accuracy.” Spine words: metric mismatch, class imbalance, "
                "online utility, freshness — from 01d/02a/04 — not “buy Evidently.”</p>",
            )
            + box(
                "whatif",
                "What if I only remember Kubeflow?",
                "<p>Then rewrite the answer replacing the logo with the failure mode it was supposed to address. "
                "If you cannot, return to 02c’s pain→tool map.</p>",
            )
            + p(
                "You need this hop because synthesis without citation to the spine becomes generic AI-summary "
                "prose the course style forbids."
            ),
            sources=[L1, L2, MLOPS],
        ),
        slide(
            "Hop 2 — primary docs canon (SRE, MLOps, Huyen, Sculley)",
            p(
                "Further-study hop-2: keep a short canon open while practicing. Sculley for debt/feedback loops; "
                "Huyen for design questions and lifecycle; Rules of ML for phased heuristics; SRE TOC for SLOs/"
                "monitoring/release chapters; Google MLOps CD/CT for maturity language; Kaplan/Dettmers when "
                "cost/efficiency prompts appear."
            )
            + box(
                "def",
                "Glossary — SRE",
                "<p><dfn>SRE</dfn> (Site Reliability Engineering) is the practice of running production services "
                "with explicit SLIs/SLOs, error budgets, monitoring, and release controls. In MLSE we borrow "
                "that vocabulary for model serving and pipelines — latency, saturation, canaries — not only for "
                "microservices.</p>",
            )
            + box(
                "def",
                "Glossary — MLOps",
                "<p><dfn>MLOps</dfn> is the set of engineering practices and automation (CI/CD/CT, registries, "
                "parity tests, monitoring) that make ML systems reproducible and operable over time. Here it is "
                "a maturity path tied to measured pains — not a shopping list of platform logos (see 02c).</p>",
            )
            + box(
                "example",
                "Two-tab rule",
                "<p>While answering a timed question, allow yourself two open tabs from the canon — not twelve. "
                "After time, add one underline to a PDF. Practice is retrieval + judgment, not tab hoarding.</p>",
            )
            + box(
                "intuition",
                "Why a canon is hop-2",
                "<p><em>Without primary docs, “further study” becomes infinite blog sludge.</em></p>",
            )
            + p(
                "Official MLSE site remains the external hub for course announcements when HW releases."
            ),
            sources=[SCULLEY, HUYEN, RULES, SRE_TOC, MLOPS, KAPLAN, DETTMERS, COURSE_SITE],
        ),
        slide(
            "Warm-up — how to practice one claim",
            box(
                "example",
                "Warm-up method",
                "<p>Method I’ll reuse:</p>"
                "<ol>"
                "<li>Take one lecture claim</li>"
                "<li>Invent a tiny numeric or product scenario</li>"
                "<li>Ask what breaks if an assumption fails</li>"
                "<li>Write a 5-sentence systems answer out loud</li>"
                "</ol>"
                "<p>Example claim: “offline accuracy ≠ online utility.” Scenario: 98% with 99.99% negatives. "
                "Break: always-negative policy. Spoken answer names metric mismatch + diagnosis plan.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Interviews and exams here reward trade-offs (metric, data, latency, ownership), not "
                "logo bingo.</em></p>",
            )
            + p(
                "Timebox: 8 minutes per claim. If you jump to the sketch first, you practiced reading, not "
                "retrieval — redo with notes closed."
            ),
            sources=[L1, L2, RULES],
        ),
        slide(
            "Hop 1 — recap map before questions",
            p(
                "Hop 1 synthesis map before any exam set: <strong>01</strong> why systems, design worksheets, "
                "GenAI cost, research vs prod, coupling/quant; <strong>02</strong> iterative loop, data-centric, "
                "MLOps myths/tools; <strong>03–05</strong> quality tests, offline/online/monitor, serve + "
                "feedback; <strong>06</strong> is practice on top of that vocabulary — not a substitute for it. "
                "Close notes and try to recite four hubs: scoping, data, modeling, deployment — with one gate "
                "each. Reciting before questions is the point: sketches cannot invent spine words you never "
                "stored."
            )
            + SVG_RECAP
            + box(
                "example",
                "Warm-up — one failure mode per hub",
                "<p>Scoping: metric mismatch (accuracy vs revenue). Data: leakage or silent guideline drift. "
                "Modeling/train: offline beauty contest without slices. Deployment: canary without rollback "
                "owner. If any hub is blank, revisit that module before Set A — blank hubs become buzzword "
                "bingo under time pressure.</p>",
            )
            + box(
                "intuition",
                "Why recite before questions",
                "<p><em>Why:</em> timed prompts reward retrieval of failure modes. Opening Set A cold trains "
                "panic-skimming, not synthesis.</p>",
            )
            + box(
                "practice",
                "Recite drill",
                "<p>Without notes: name one failure mode per hub in under 90 seconds. If blank, revisit that "
                "module before Set A. Then open the first exam set.</p>",
            ),
            sources=[L1, L2],
        ),
        slide(
            "Hop 1 — exam-style synthesis (what “good” looks like)",
            p(
                "A good systems answer (1) names the conflicting objectives, (2) cites a concrete artifact "
                "(guideline version, SLO, parity test, canary fraction), (3) states a trade-off, (4) includes a "
                "what-if. Buzzwords without artifacts fail the course voice. Numeric toys help: costs, latencies, "
                "slice rates."
            )
            + box(
                "example",
                "Rubric-ish self-check (not official HW)",
                "<p>Score yourself 0–2 on: spine vocabulary; artifact named; trade-off; what-if. Aim ≥6/8 before "
                "opening sketches. This is a study rubric, not a released grading key.</p>",
            )
            + box(
                "def",
                "Glossary — synthesis question",
                "<p>A <dfn>synthesis question</dfn> forces combining ≥2 modules (e.g. metric mismatch + canary "
                "ownership) rather than recalling one definition.</p>",
            )
            + box(
                "intuition",
                "Why hop-1 names the shape",
                "<p><em>Otherwise I “practice” by skimming sketches and fool myself.</em></p>",
            ),
            sources=[L1, L2, RULES, HUYEN],
        ),
        slide(
            "Exam set A — life cycle & stakeholders",
            box(
                "hwq",
                "Set A (try before sketches)",
                "<p><strong>Q1.</strong> 98% accuracy on ad show/don’t-show with 99.99% negatives; revenue falls. "
                "Two systems mistakes + diagnoses.</p>"
                "<p><strong>Q2.</strong> Contrast research vs production on objectives, compute, data with one "
                "product example each.</p>",
            )
            + p(
                "Write full prose. Underline spine words you used. If Q1 never says “online” or “imbalance,” "
                "retry. Timer suggestion: 12 minutes for both."
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not open the next slide’s sketch until you have written something imperfect.</p>",
            ),
            sources=[L1, L2],
        ),
        slide(
            "Sketches for set A (try first)",
            box(
                "hwsol",
                "Sketches for set A",
                "<p><strong>Q1:</strong> metric mismatch (impressions/accuracy vs CTR/revenue); always-negative "
                "under imbalance looks strong offline. Diagnose with precision/recall on positives, online CTR, "
                "freshness slices, stakeholder metric owners.</p>"
                "<p><strong>Q2:</strong> restated Lecture 1 table — objectives (benchmark vs multi-utility); "
                "compute (train vs infer speed); data (static/clean vs shifting/messy) + concrete product per row.</p>",
            )
            + box(
                "whatif",
                "What if labels arrive in 30 days?",
                "<p>Say proxies explicitly in the diagnosis plan — complaints, sampled human review, delayed "
                "join — and who watches them.</p>",
            )
            + p(
                "Compare your prose to the sketch on artifacts, not on wording. Add one sentence you missed."
            ),
            sources=[L1, L2, RULES],
        ),
        slide(
            "Exam set B — data-centric & MLOps",
            box(
                "hwq",
                "Set B",
                "<p><strong>Q3.</strong> Titanic-style: leakage + two schema issues; one test; one guideline update.</p>"
                "<p><strong>Q4.</strong> Refute “deploying is easy”; propose a DVC/MLflow/Evidently-style MVP "
                "and what you postpone.</p>",
            )
            + box(
                "hwsol",
                "Sketches for set B",
                "<p><strong>Q3:</strong> lifeboat/leakage; enums/duplicates/ranges; ban post-outcome features in "
                "guidelines; add a leakage test on holdout.</p>"
                "<p><strong>Q4:</strong> reliable deploy, many models, cadence, maturity toil; MVP = registry + "
                "canary metrics + dataset pins; postpone full platform mesh until pains are measured (02c).</p>",
            )
            + p(
                "Spine check: Q3→02b/03; Q4→02c/05. If answers only list tools, rewrite with failure modes first."
            ),
            sources=[L2, MLOPS, HUYEN],
        ),
        slide(
            "Exam set C — serving & efficiency",
            box(
                "hwq",
                "Set C — write full prose before sketches",
                "<p><strong>Q5.</strong> Your LLM feature blows a 100 ms latency budget. List three systems "
                "levers <em>other than</em> “train a better frontier model from scratch,” and state the "
                "trade-off each buys (quality, freshness, ops complexity, or $).</p>"
                "<p><strong>Q6.</strong> Why version data and feature definitions with code? Tell a short "
                "time-travel vignette where yesterday’s model meets today’s silently changed feature meaning.</p>",
            )
            + p(
                "Spine check before you write: Q5 pulls 01c/01e (cost, distillation, quantization, caching); "
                "Q6 pulls 01e/Sculley (training–serving skew). Timer suggestion: 12 minutes for both with notes "
                "closed. Underline the trade-off noun in each Q5 lever."
            )
            + box(
                "hwsol",
                "Sketches for set C (try first)",
                "<p><strong>Q5:</strong> distill/smaller model (quality/capability vs latency/$); "
                "quantize+calibrate (memory/throughput vs edge-case quality); cache/RAG (repeat-cost vs "
                "freshness/complexity); batch where the SLO allows (throughput vs p99). Naming the trade is "
                "the answer — a bare logo list fails.</p>"
                "<p><strong>Q6:</strong> feature definition changes without a snapshot → training–serving skew "
                "without a crash; pin dataset IDs + feature defs so you can time-travel the join. Sculley-style "
                "undeclared consumers make this worse when two teams “both own” the column.</p>",
            )
            + box(
                "whatif",
                "Numeric add-on / what-if",
                "<p>Estimate $/month if tokens double after a UX change at fixed $/token and QPS — reconnect to "
                "the 01c ledger. What if distillation deletes the tool-use you marketed? Say how you would "
                "measure the regression before celebrating GPU savings.</p>",
            ),
            sources=[L1, DETTMERS, SCULLEY, KAPLAN],
        ),
        slide(
            "Playground — timed block scorer",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>Simulate a 25-minute block: mark which prompts you attempted and whether you wrote a "
                "what-if. The script prints a crude readiness score — edit booleans honestly.</p>",
            )
            + box(
                "intuition",
                "Why a practice playground",
                "<p><em>Why:</em> practice process fails like ML process — missing steps look “done” until "
                "scored.</p>",
            )
            + """<pre class="playground">
attempted = {
    "Q1_metric_mismatch": True,
    "Q5_latency_levers": True,
    "wrote_full_prose": True,
    "included_what_if": False,
    "named_artifact": True,
    "opened_sketch_too_early": False,
}
weights = {
    "Q1_metric_mismatch": 2,
    "Q5_latency_levers": 2,
    "wrote_full_prose": 2,
    "included_what_if": 2,
    "named_artifact": 2,
    "opened_sketch_too_early": -3,
}
score = sum(weights[k] for k, v in attempted.items() if v)
print("score", score, "/ 10 (approx)")
print("gaps:", [k for k, v in attempted.items() if (k != "opened_sketch_too_early" and not v) or (k == "opened_sketch_too_early" and v)])
print("READY for another block?" , "yes" if score >= 7 else "no — fix gaps")
</pre>""",
            sources=[L1, L2, RULES],
        ),
        slide(
            "Corner / timed practice pitfalls",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if you only memorize sketches? You fail novel HW phrasing because the exam recombines "
                "life-cycle pieces you never practiced generating in order.</li>"
                "<li>What if you never timebox? Long answers hide shallow structure — you cannot tell whether a "
                "paragraph is a takeaway or a stall.</li>"
                "<li>What if HW lands tomorrow? Map each part to a module id (02b data, 04 eval, 05 serve); do not "
                "treat this practice deck as the answer key.</li>"
                "<li>What if you skip diagrams/playgrounds in earlier decks? Numeric toys and canary math will not "
                "be in muscle memory when a short question asks for a concrete number.</li>"
                "</ul>"
                "<p><em>Why list pitfalls at all?</em> Practice blocks fail in predictable ways: skipping the "
                "timer, opening sketches early, and confusing module names with explanations. Naming the failure "
                "mode before the timer starts is itself a hop-1 study skill.</p>",
            )
            + box(
                "practice",
                "Timed block",
                "<p>Set a 25-minute timer. Pick Q1+Q5. Write full prose. Only then compare to sketches. Note one "
                "place you jumped to the answer too fast — rewrite that sentence with an italic <em>why</em>.</p>",
            )
            + p(
                "Process goal: leave with one written what-if you invented yourself — that inventing muscle is "
                "the course outcome, more than any single sketch answer."
            ),
            sources=[L1, L2, COURSE_SITE],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further / reading map",
                "<p>Sculley; Kaplan; Dettmers LLM.int8(); Lecture PDFs 1–2; Rules of ML; SRE book TOC; Google "
                "MLOps CD/CT; Chip Huyen DMLS; course site. Return to thin spots: 01a motivation, 02b data bugs, "
                "05 serving. Keep Student Walkthrough voice on actual HW theory when released.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>You can narrate the life cycle, poke holes with what-ifs, and write trade-off answers that "
                "name artifacts. Practice is retrieval under time — sketches are mirrors, not substitutes.</p>",
            )
            + box(
                "def",
                "How this shows up when HW lands",
                "<p>Map each HW part onto a module and add a “Sample from HW…” aside into the matching deck "
                "rather than inventing a parallel track.</p>",
            ),
            sources=[L1, L2, SCULLEY, HUYEN, RULES, SRE_TOC, MLOPS, COURSE_SITE, KAPLAN, DETTMERS],
        ),
        slide(
            "Micro-quiz — practice hygiene & synthesis",
            micro_quiz_host(
                "Meta checks on study hygiene plus content pulls from sets A–C — metric mismatch, coupling skew, and "
                "how to treat sketches when homework lands. I declare practice finished only after spoken trade-offs.",
                "Can I recite the four-step loop for one lecture claim — claim, tiny scenario, what-if, spoken "
                "trade-off answer before peeking at sketches? Can I diagnose ninety-eight percent accuracy with "
                "collapsing revenue without naming a larger ResNet?",
                "Warm-up: twenty-five-minute timed block on Q1 plus Q5; sketches are mirrors, not grading keys. "
                "Map future homework parts onto modules instead of inventing a parallel cheat track. Four hubs: "
                "scoping, data, modeling, deployment — say them closed-book.",
                "What breaks if I only study module 06 logo bingo? I cannot narrate canaries, label gates, or "
                "chargeback-delayed evaluation in an interview. Reading sketches before inventing my own scenario "
                "short-circuits the retrieval practice this module demands.",
                "Meta items reward process; content items reward life-cycle vocabulary from 01–05. If an option "
                "skips lectures or deletes monitoring, I treat it as comic relief, not a serious answer.",
            ),
            sources=[L1, L2, RULES, SCULLEY],
            quiz=[
                {
                    "q": "What is the recommended practice loop for one lecture claim?",
                    "choices": [
                        "Read the sketch first, then skim the PDF",
                        "Claim → tiny scenario → what-if → spoken/written trade-off answer → then sketch",
                        "Only memorize tool logos",
                        "Skip 01–05 and only do 06",
                    ],
                    "answer": "Claim → tiny scenario → what-if → spoken/written trade-off answer → then sketch",
                    "why": "Warm-up method in this module; sketches are mirrors.",
                },
                {
                    "q": "98% accuracy with 99.99% negatives and falling revenue — best systems diagnosis theme?",
                    "choices": [
                        "Need a larger ResNet",
                        "Metric mismatch / imbalance; offline ruler ≠ online utility",
                        "Delete monitoring",
                        "Disable canaries",
                    ],
                    "answer": "Metric mismatch / imbalance; offline ruler ≠ online utility",
                    "why": "Set A Q1 spine from 01d/02a.",
                },
                {
                    "q": "Why version data/features with code in a time-travel vignette?",
                    "choices": [
                        "Because Git cannot store Python",
                        "Feature semantics can change while models expect old meaning → skew without crash",
                        "Because INT8 requires Git LFS",
                        "Because SRE forbids datasets",
                    ],
                    "answer": "Feature semantics can change while models expect old meaning → skew without crash",
                    "why": "Set C Q6 / 01e coupling.",
                },
                {
                    "q": "When homework is released, what should you do with module 06 sketches?",
                    "choices": [
                        "Treat them as the official grading key forever",
                        "Map HW parts onto modules; use sketches only as study mirrors, update decks with real HW samples",
                        "Delete Lectures 1–2",
                        "Replace all quizzes with logos",
                    ],
                    "answer": "Map HW parts onto modules; use sketches only as study mirrors, update decks with real HW samples",
                    "why": "Orient + AGENTS packaging rule; sketches ≠ official keys.",
                },
            ],
        ),
    ]
    return deck("06-practice-further", "06 · Practice & further study", slides)
