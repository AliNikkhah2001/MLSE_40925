#!/usr/bin/env python3
"""Generate MLSE interactive decks + catalog.json (Student Walkthrough format).

Each deck targets ~6–10 slides with separate ask / warm-up / explanation /
lecture-bridge / what-if / practice / exam / further slides.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECKS = ROOT / "decks"

L1 = {"label": "Lecture 1 · Introduction (PDF)", "href": "../01-Introduction.pdf", "kind": "local"}
L2 = {
    "label": "Lecture 2 · ML system life cycle (PDF)",
    "href": "../02_ML_System_Development_Life_Cycle.pdf",
    "kind": "local",
}
SCULLEY = {
    "label": "Sculley et al. Hidden Technical Debt (NeurIPS 2015)",
    "href": "https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems",
    "kind": "paper",
}
KAPLAN = {
    "label": "Kaplan et al. Scaling Laws (2020)",
    "href": "https://arxiv.org/abs/2001.08361",
    "kind": "paper",
}
DETTMERS = {
    "label": "Dettmers et al. LLM.int8() (2022)",
    "href": "https://arxiv.org/abs/2208.07339",
    "kind": "paper",
}
CRISP = {
    "label": "CRISP-ML(Q) overview",
    "href": "https://ml-ops.org/content/crisp-ml",
    "kind": "paper",
}


def slide(title: str, html: str, sources=None, videos=None):
    return {
        "title": title,
        "html": html,
        "sources": sources or [],
        "videos": videos or [],
    }


def deck(deck_id: str, title: str, slides: list):
    return {"id": deck_id, "title": title, "slides": slides}


def ask(text: str) -> str:
    return (
        f'<aside class="box think"><p class="box-title">What are we trying to understand?</p>'
        f"<p>{text}</p></aside>"
    )


def warm(text: str) -> str:
    return f'<aside class="box example"><p class="box-title">Warm-up</p>{text}</aside>'


def why(text: str) -> str:
    return (
        f'<aside class="box intuition"><p class="box-title">Why this step</p>'
        f"<p><em>{text}</em></p></aside>"
    )


def whatif(text: str) -> str:
    return f'<aside class="box whatif"><p class="box-title">Corner / what if</p>{text}</aside>'


def practice(text: str) -> str:
    return f'<aside class="box practice"><p class="box-title">Practice</p>{text}</aside>'


def result(text: str) -> str:
    return f'<aside class="box result"><p class="box-title">Takeaway</p>{text}</aside>'


def further(text: str) -> str:
    return f'<aside class="box sources"><p class="box-title">Further study</p>{text}</aside>'


def lecture_bridge(text: str) -> str:
    return (
        f'<aside class="box def"><p class="box-title">How this shows up in lecture / industry</p>'
        f"{text}</aside>"
    )


def hwq(text: str) -> str:
    return f'<aside class="box hwq"><p class="box-title">Sample exam-style / HW scaffold</p>{text}</aside>'


def hwsol(text: str) -> str:
    return f'<aside class="box hwsol"><p class="box-title">Sketch (try first)</p>{text}</aside>'


def inferred(text: str) -> str:
    return (
        '<aside class="box watch"><p class="box-title">Inferred systems foundation</p>'
        f"<p>Not a verbatim lecture dump — extended from course themes: {text}</p></aside>"
    )


# ── 00 session ─────────────────────────────────────────────────────────────

def deck_00():
    return deck(
        "00-session",
        "How this session works",
        [
            slide(
                "What is this interactive session?",
                ask(
                    "I keep opening lecture PDFs and then forgetting how the pieces fit. "
                    "This session is supposed to be a guided path through ML <em>systems</em> — "
                    "not another pile of algorithm formulas."
                )
                + "<p>So the goal is a mental model of production ML: data, interfaces, infra, "
                "monitoring, and the loops between them — with Lecture 1–2 as the spine.</p>"
                + why(
                    "If I jump straight to “MLOps tools,” I memorize logos without knowing "
                    "which failure they fix. Orientation first."
                ),
                sources=[L1, L2],
            ),
            slide(
                "Warm-up: click around once before reading hard",
                warm(
                    "<p>Do this now, tiny and concrete:</p>"
                    "<ol>"
                    "<li>Open the module picker and select <strong>01a · Why ML systems?</strong></li>"
                    "<li>Press <strong>T</strong> — you should see every module listed.</li>"
                    "<li>Press <strong>S</strong> — sources drawer (lecture PDFs / papers).</li>"
                    "<li>Arrow back here with ←.</li>"
                    "</ol>"
                )
                + why(
                    "I’m checking that JSON decks load over HTTP. If this fails, I’m probably on "
                    "<code>file://</code> and fetch is blocked — fix the server before studying content."
                ),
                sources=[],
            ),
            slide(
                "How a walkthrough slide is built",
                "<p>Each topic tries to follow the same rhythm I use on homework theory:</p>"
                "<ol>"
                "<li>Restate what we’re asking</li>"
                "<li>Tiny numeric / product scenario</li>"
                "<li>Explain slowly with <em>why</em> asides</li>"
                "<li>Corner cases</li>"
                "<li>Practice + exam-style prompt</li>"
                "<li>Pointer to the PDF or next module</li>"
                "</ol>"
                + why(
                    "The takeaway is supposed to come <em>late</em>. If the first paragraph already "
                    "“solves” the topic, I wrote it wrong."
                ),
                sources=[],
            ),
            slide(
                "Keyboard and chrome",
                lecture_bridge(
                    "<ul>"
                    "<li><strong>Next / Prev</strong>, ← →, Space, PageUp/PageDown</li>"
                    "<li><strong>T</strong> contents · <strong>S</strong> sources · <strong>F</strong> fullscreen</li>"
                    "<li>Chips under a slide open the Lecture PDF or a paper</li>"
                    "</ul>"
                )
                + "<p>URL keeps <code>?deck=…&amp;slide=…</code> so I can bookmark a stuck point.</p>",
                sources=[],
            ),
            slide(
                "Map of modules (don’t skip 01)",
                "<ol>"
                "<li><strong>00</strong> this session</li>"
                "<li><strong>01a–01e</strong> Lecture 1 subsections</li>"
                "<li><strong>02a–02c</strong> Lecture 2 phases</li>"
                "<li><strong>03–05</strong> data → train/eval/monitor → deploy loops</li>"
                "<li><strong>06</strong> practice while HW is unreleased</li>"
                "</ol>"
                + whatif(
                    "<p>What if I only read module 06 “for the exam”? I’ll pattern-match answers "
                    "without the life-cycle vocabulary the course keeps repeating.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Practice: set up a study loop",
                practice(
                    "<p>Write a 4-line plan in your notes:</p>"
                    "<ol>"
                    "<li>Which deck today?</li>"
                    "<li>Which lecture PDF page you’ll open after slide 4?</li>"
                    "<li>One what-if you’ll invent yourself</li>"
                    "<li>One sentence you’ll say out loud without looking</li>"
                    "</ol>"
                ),
                sources=[],
            ),
            slide(
                "Sample “exam” meta-question",
                hwq(
                    "<p>In two sentences: why does this course treat “you’ve trained a model, now what?” "
                    "as the central question rather than “which architecture wins ImageNet?”</p>"
                )
                + hwsol(
                    "<p>Because production failure usually sits in data, metrics, serving, and iteration — "
                    "the surrounding system — not only in the loss. Architecture choice is one component.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Canonical format: <code>courses/_shared/student-walkthrough/</code>. "
                    "Next: <strong>01a · Why ML systems?</strong> — start with the 85% statistic and the "
                    "Sculley “tiny black box” picture.</p>"
                )
                + result(
                    "<p>Serve over HTTP, walk modules in order, and keep takeaways at the end of each topic.</p>"
                ),
                sources=[L1],
            ),
        ],
    )


# ── 01a ────────────────────────────────────────────────────────────────────

def deck_01a():
    return deck(
        "01a-why-systems",
        "01a · Why ML systems?",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "ML is everywhere in the Lecture 1 montage — recommendations, fraud, ETA, "
                    "self-driving — and yet the next slides claim most projects never ship. "
                    "I need to understand <em>why systems</em>, not why another classifier."
                )
                + "<p>Concrete target: explain, in my own words, where time and failure actually go "
                "once the notebook accuracy looks fine.</p>",
                sources=[L1],
            ),
            slide(
                "Warm-up with tiny numbers",
                warm(
                    "<p>Suppose my lab trains <strong>20</strong> models this year. "
                    "Lecture 1 says about <strong>85%</strong> never make it into production.</p>"
                    r"<p>Quick arithmetic: \(0.15 \times 20 = 3\). So maybe three ship. "
                    "The other seventeen aren’t “bad SGD” stories — something else blocked them.</p>"
                )
                + why(
                    "I’m forcing the statistic into a count so it stops being a vague buzzword."
                ),
                sources=[L1],
            ),
            slide(
                "The tiny black box of ML code",
                "<p>Sculley et al. (NeurIPS 2015) draw a picture Lecture 1 repeats: "
                "a huge diagram of glue (data collection, features, config, monitoring, serving…) "
                "and a <strong>tiny</strong> box labeled ML code in the middle.</p>"
                + why(
                    "If only a small fraction of the real system is the model file, then debugging "
                    "only the model is looking under the wrong lamp."
                )
                + "<p>Lecture also notes many failures are in non-ML components (they cite a split "
                "like 60/96 in discussion of failures) — I should budget time accordingly.</p>",
                sources=[L1, SCULLEY],
            ),
            slide(
                "Expectation fantasy vs the long reality list",
                "<p><strong>Fantasy:</strong> collect data → train → deploy → …</p>"
                "<p><strong>Reality (Lecture 1):</strong> wrong labels → relabel; one class fails → "
                "collect more; model stale on yesterday’s data; deploy; 2am bias complaint → revert; "
                "revenue falls → change metric → start over.</p>"
                + why(
                    "Each “train again” is not personal failure — it’s the default control loop "
                    "when data and stakeholders move."
                ),
                sources=[L1],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture 1’s “Why ML Systems Design?” slide: algorithms are the less "
                    "problematic part; the hard part is making them work with the rest to solve "
                    "real-world problems.</p>"
                    "<p>Industry postmortems sound the same: labeling queues, feature pipelines, "
                    "and metric debates eat the calendar.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if offline accuracy is great but one rare class is mislabeled? "
                    "Users still hit that class daily → “success” offline, failure online.</li>"
                    "<li>What if leadership celebrates a model that never leaves staging because "
                    "compliance blocked a feature?</li>"
                    "<li>What if we optimize the wrong metric for six months?</li>"
                    "</ul>"
                ),
                sources=[L1],
            ),
            slide(
                "Practice",
                practice(
                    "<p>List three <em>non-ML</em> blockers that could stop a fraud model from shipping. "
                    "For each, say whether it’s data, interface, infra, or process.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>A teammate says: “Our ResNet is SOTA on the test set; systems work is optional.” "
                    "Write a short rebuttal using the 85% figure and the Sculley diagram. "
                    "No buzzwords without a concrete component name.</p>"
                )
                + hwsol(
                    "<p>Sketch: most models don’t ship; the model is a small fraction of the system; "
                    "name monitoring, labeling, serving latency, metric ownership as concrete blockers.</p>"
                ),
                sources=[L1, SCULLEY],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Open Lecture 1 around the Hidden Technical Debt slide. "
                    "Next deck <strong>01b</strong> defines ML systems design "
                    "(interface · data · algorithms · infra · hardware).</p>"
                )
                + result(
                    "<p>Systems design exists because production is a loopy socio-technical system, "
                    "not a single training run.</p>"
                ),
                sources=[L1],
            ),
        ],
    )


# ── 01b ────────────────────────────────────────────────────────────────────

def deck_01b():
    return deck(
        "01b-systems-design",
        "01b · What is ML systems design?",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Lecture 1 gives a definition: defining the <strong>interface, algorithms, data, "
                    "infrastructure, and hardware</strong> for an ML system to meet requirements "
                    "(reliable, scalable, maintainable, adaptable). "
                    "I need to unpack each word so it isn’t a slogan."
                ),
                sources=[L1],
            ),
            slide(
                "Warm-up: name the five pieces for one product",
                warm(
                    "<p>Take <strong>smart compose</strong> in email:</p>"
                    "<ul>"
                    "<li><em>Interface:</em> suggestion UI + accept/reject</li>"
                    "<li><em>Data:</em> typed prefixes, accepted completions (privacy!)</li>"
                    "<li><em>Algorithms:</em> sequence model / retrieval</li>"
                    "<li><em>Infrastructure:</em> low-latency serving, logging</li>"
                    "<li><em>Hardware:</em> CPU/GPU fleet or on-device</li>"
                    "</ul>"
                )
                + why(
                    "If I only change the algorithm and ignore the interface contract, users still break."
                ),
                sources=[L1],
            ),
            slide(
                "Maintainability ↔ adaptability",
                "<p>Lecture 1 stresses these go hand in hand: if a system is hard to maintain, "
                "it can’t keep up with changing data or business needs.</p>"
                + why(
                    "Adaptability isn’t a vibe — it’s “can we redeploy a fixed data slice in hours, "
                    "not quarters?”"
                ),
                sources=[L1],
            ),
            slide(
                "The question list this class wants answered",
                "<p>Lecture 1 literally lists questions like:</p>"
                "<ul>"
                "<li>You’ve trained a model — now what?</li>"
                "<li>Data engineering? Feature engineering?</li>"
                "<li>Offline vs online evaluation?</li>"
                "<li>Online vs batch prediction?</li>"
                "<li>Cloud vs edge serving?</li>"
                "<li>Monitor and continually deploy?</li>"
                "</ul>"
                + why(
                    "I’m treating this list as the course syllabus in question form. "
                    "Later modules map onto these bullets."
                ),
                sources=[L1],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>The Lecture 1 diagram puts “System” around Interface + Data + Algorithms + "
                    "Infra + Hardware, and notes that most ML courses only teach the algorithms circle.</p>"
                    "<p>In companies, job titles split these circles (MLE, data eng, platform, product) — "
                    "design is the contract between them.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if “hardware” is a phone NPU, not a datacenter GPU? "
                    "Same algorithm may need quantization and a different release channel.</li>"
                    "<li>What if the interface is a batch CSV drop nightly? Then “online serving” tools are overkill.</li>"
                    "<li>What if requirements omit latency? You may ship accuracy that destroys conversion.</li>"
                    "</ul>"
                ),
                sources=[L1],
            ),
            slide(
                "Practice",
                practice(
                    "<p>For a hospital readmission model, write one sentence each for interface, data, "
                    "algorithm, infra, hardware. Circle which sentence is currently underspecified on your team "
                    "(or invent a fictional team).</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Define ML systems design in one sentence (paraphrase Lecture 1), then give an example "
                    "where changing only the model fails to meet a reliability requirement.</p>"
                )
                + hwsol(
                    "<p>Sketch: definition with the five nouns + quality attributes; example: model update "
                    "without versioned features → training/serving skew → unreliable predictions.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Stay in Lecture 1 for GenAI / scaling / cost next (<strong>01c</strong>). "
                    "Keep the five-circle diagram in your notes — we’ll hang latency and fairness on it.</p>"
                )
                + result(
                    "<p>Systems design = specifying all five circles against explicit requirements.</p>"
                ),
                sources=[L1],
            ),
        ],
    )


# ── 01c ────────────────────────────────────────────────────────────────────

def deck_01c():
    return deck(
        "01c-genai-scale-cost",
        "01c · GenAI, scaling, and cost",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Lecture 1 shifts into LLMs: they keep getting bigger; capabilities like few-shot and "
                    "chain-of-thought show up at scale; training is expensive upfront; inference is cheap "
                    "per call but huge in aggregate. I need the systems reading of that story."
                ),
                sources=[L1],
            ),
            slide(
                "Warm-up: a toy cost ledger",
                warm(
                    "<p>Pretend training costs <strong>$2M</strong> once. "
                    "Each inference costs <strong>$0.0002</strong>.</p>"
                    r"<p>At 50M calls/month: \(50\\times10^6 \\times 0.0002 = \\$10{,}000\)/month.</p>"
                    "<p>After ~17 years you’d match training — but real products grow users, so inference "
                    "often dominates much sooner (Lecture’s OctoML-style cartoon).</p>"
                )
                + why(
                    "I’m separating fixed training cost from variable serving cost so “the model is expensive” "
                    "becomes a precise claim."
                ),
                sources=[L1],
            ),
            slide(
                "Scaling intuition (without pretending I derived Kaplan)",
                "<p>Lecture points at Kaplan et al.: performance improves with compute, dataset size, "
                "and parameters. I’ll remember the shape, not memorize exponents:</p>"
                r"\[ L \approx a N^{-\alpha} + b D^{-\beta} + \cdots \]"
                + why(
                    "For systems, the point is trade-offs: more tokens vs more parameters vs more serving "
                    "budget. Prompting and context windows become first-class design choices when abilities "
                    "“emerge” mainly at large scale (GPT-3 few-shot; CoT papers in Lecture 1)."
                ),
                sources=[L1, KAPLAN],
            ),
            slide(
                "Emergent behavior as a systems headache",
                "<p>Few-shot and chain-of-thought are cool demos — and also product requirements: "
                "longer contexts, tool use, higher latency, higher $ per request.</p>"
                + why(
                    "If a capability only appears above a size threshold, “just distill everything” "
                    "may delete the behavior you sold to users."
                ),
                sources=[L1],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture 1 reframes GenAI progress as motivating systems thinking: "
                    "education, SE, law, healthcare… all hit training vs inference economics.</p>"
                    "<p>Industry: rate limits, caching, retrieval-augmented generation, and smaller "
                    "specialists exist because the ledger above is real.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if you cannot spend millions on training? Shift to fine-tune / distill / RAG.</li>"
                    "<li>What if latency SLO is 100 ms and the big model needs 400 ms? "
                    "Lecture 1 cites conversion damage from delay — you may ship a smaller model.</li>"
                    "<li>What if batching raises throughput but kills p99 latency?</li>"
                    "</ul>"
                ),
                sources=[L1],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Name one capability that is “emergent” in the lecture sense and one that is mostly "
                    "engineering (caching, rate limits, prompt templates). Say how you’d measure each.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Your LLM feature blows a 100 ms latency budget. List three systems levers "
                    "<em>other than</em> “train a better frontier model from scratch,” and state the trade-off "
                    "each buys.</p>"
                )
                + hwsol(
                    "<p>Sketch: distill/smaller model; quantize with calibration; cache/retrieve; "
                    "speculative decoding; edge split. Each trades quality, freshness, or complexity.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Optional: Kaplan arXiv abstract; Brown GPT-3 / Wei CoT figures in Lecture 1. "
                    "Next <strong>01d</strong>: research vs production objectives (stakeholders, latency, fairness).</p>"
                )
                + result(
                    "<p>Cost = training + Σ inference; scale changes both capabilities and the serving bill.</p>"
                ),
                sources=[L1, KAPLAN],
            ),
        ],
    )


# ── 01d ────────────────────────────────────────────────────────────────────

def deck_01d():
    return deck(
        "01d-research-vs-production",
        "01d · Research vs production",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Lecture 1’s big comparison table: research often optimizes model performance; "
                    "production has many stakeholders, cares about fast inference, shifting data, "
                    "fairness, interpretability. I need to feel why one leaderboard number isn’t enough."
                ),
                sources=[L1],
            ),
            slide(
                "Warm-up: four sticky notes",
                warm(
                    "<p>Imagine four notes on a wall:</p>"
                    "<ul>"
                    "<li>ML team — highest accuracy</li>"
                    "<li>Sales — sell more ads</li>"
                    "<li>Product — fastest inference</li>"
                    "<li>Manager — maximize profit</li>"
                    "</ul>"
                    "<p>Pick a single test-set accuracy. Which notes are still unhappy?</p>"
                )
                + why(
                    "This is the Lecture 1 stakeholder sequence — I’m replaying it as a conflict, not a list."
                ),
                sources=[L1],
            ),
            slide(
                "Latency vs throughput (leaves metaphor)",
                "<p>Lecture: latency = time for one leaf to fall; throughput = leaves per second.</p>"
                "<ul>"
                "<li>Real-time path: low latency under load</li>"
                "<li>Batch jobs: tolerate higher latency, push throughput</li>"
                "</ul>"
                "<p>Cited vibes: ~100 ms delay can hurt conversion; phones abandon slow pages.</p>"
                + why(
                    "Research compute priority is often fast <em>training</em>; production usually needs "
                    "fast <em>inference</em>. Same GPUs, different objective."
                ),
                sources=[L1],
            ),
            slide(
                "Data, fairness, interpretability rows",
                "<p>Research data: cleaner, more static. Production: messy, shifting, biased in unknown ways, "
                "privacy constraints.</p>"
                "<p>Fairness / interpretability: “nice” in many papers; requirements in many products "
                "(Lecture’s surgeon poll on interpretability).</p>"
                + why(
                    "If I only report average accuracy, I hide cohort failures and unexplained decisions."
                ),
                sources=[L1],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture 1 “Leaderboard-style ML” wants richer utilities: performance, latency, "
                    "cost, interpretability, robustness, hardware needs, dynamic shifts — adaptive to "
                    "each company’s needs.</p>"
                    "<p>Ethayarajh &amp; Jurafsky critique of NLP leaderboards is the academic echo.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if you optimize only CTR and ignore latency? Conversion can fall anyway.</li>"
                    "<li>What if the validation set is two months old (foreshadow Lecture 2 ad-click story)?</li>"
                    "<li>What if fairness is measured only on one demographic attribute you happen to have?</li>"
                    "</ul>"
                ),
                sources=[L1],
            ),
            slide(
                "Practice: write a tiny utility",
                practice(
                    "<p>Write a one-line utility mixing quality and a latency guardrail for search ranking, e.g.</p>"
                    r"\[ U = \mathrm{nDCG} - \lambda\,\mathbf{1}[\mathrm{p95} > 100\,\mathrm{ms}] \]"
                    r"<p>Then say in words what \(\lambda\) is doing politically (who wins when \(\lambda\) grows).</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Fill a 3-row table (objectives, compute priority, data) contrasting research vs production "
                    "with one concrete product example per row. Then add a fourth row of your choice "
                    "(fairness or interpretability).</p>"
                )
                + hwsol(
                    "<p>Sketch: restated Lecture 1 table + e.g. checkout fraud for latency; "
                    "lending for fairness.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Re-skim Lecture 1 comparison tables. Next <strong>01e</strong>: code↔data coupling, "
                    "versioning pain, poisoning, quantization.</p>"
                )
                + result(
                    "<p>Production utility is multi-objective; latency and shifting data are first-class.</p>"
                ),
                sources=[L1],
            ),
        ],
    )


# ── 01e ────────────────────────────────────────────────────────────────────

def deck_01e():
    return deck(
        "01e-code-data-efficiency",
        "01e · Code↔data coupling & efficiency",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Traditional software separates code and data. Lecture 1 says ML systems couple them: "
                    "we must test and version data too. Separately: quantization is how SysML fits big models "
                    "into memory/latency — naive INT8 can wreck accuracy."
                ),
                sources=[L1],
            ),
            slide(
                "Warm-up: a one-line feature change",
                warm(
                    "<p>Feature: <code>active_user = last_7_days</code>. Someone “improves” it to 14 days "
                    "in the pipeline but doesn’t rebuild training snapshots.</p>"
                    "<p>Yesterday’s model still expects 7-day semantics; today’s traffic uses 14-day. "
                    "Nothing crashes. Predictions quietly rot.</p>"
                )
                + why(
                    "That’s the time-travel / training-serving skew story Lecture 1 points at "
                    "(Tecton “Back to the Future” theme)."
                ),
                sources=[L1],
            ),
            slide(
                "Why Git-style diffs aren’t enough",
                "<p>Lecture questions: how do we validate data? test feature usefulness? detect distribution "
                "change? detect bad changes without labels? detect malicious data?</p>"
                "<p>Line diffs don’t scale to huge datasets; naive copies are expensive; merges are messy.</p>"
                + why(
                    "This is why later MLOps talks about DVC / feature stores — not because tools are trendy, "
                    "because the coupling problem is real."
                ),
                sources=[L1],
            ),
            slide(
                "Poisoning as a systems threat",
                "<p>Lecture 1 shows data poisoning / backdoor attacks: not all points are equal; "
                "bad points can steer models or plant triggers.</p>"
                + why(
                    "Data validation isn’t only “schema checks” — sometimes it’s a security boundary."
                ),
                sources=[L1],
            ),
            slide(
                "Quantization without magic",
                "<p>FP32 is comfortable; INT8 is smaller/faster. Naive scaling with outliers wastes bins. "
                "Outlier-aware mixed precision (LLM.int8() in Lecture 1) keeps quality at large scale.</p>"
                + warm(
                    r"<p>Toy: most weights in \([-10,10]\), a few at \(\pm 60\). One global 8-bit scale "
                    "is dominated by outliers — bulk weights get coarse steps.</p>"
                )
                + why(
                    "The OOM meme (new weights → rent A100s → still OOM) is the systems punchline: "
                    "efficiency work is part of design, not a homework afterthought."
                ),
                sources=[L1, DETTMERS],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Coupling slides sit next to efficiency slides in Lecture 1 on purpose: "
                    "both are about making the whole system operable under constraints.</p>"
                    "<p>Industry: feature stores, data contracts, canary deploys, and quantization-aware "
                    "serving stacks.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if you quantize without calibrating on realistic prompts?</li>"
                    "<li>What if PII cannot be versioned in the clear — do you version hashes / aggregates?</li>"
                    "<li>What if poisoned rows look schema-valid?</li>"
                    "</ul>"
                ),
                sources=[L1],
            ),
            slide(
                "Practice",
                practice(
                    "<p>(1) Write two checks before merging a new labeling batch. "
                    "(2) Give one reason training often stays higher precision while serving uses INT8.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Explain training/serving skew with a vignette, then argue why quantizing a 70B model "
                    "is a systems decision involving outliers — not just “cast to int8.”</p>"
                )
                + hwsol(
                    "<p>Sketch: feature definition drift without snapshots; naive quantization vs "
                    "outlier-aware mixed precision; mention calibration / accuracy trade-off.</p>"
                ),
                sources=[L1, DETTMERS],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Lecture 1 end. Next module group <strong>02a</strong>: iterative life cycle, "
                    "CRISP-ML(Q), ad-click loop from Lecture 2.</p>"
                )
                + result(
                    "<p>Version code <em>and</em> data/features; treat efficiency (e.g. quantization) as design.</p>"
                ),
                sources=[L1],
            ),
        ],
    )


# ── 02a ────────────────────────────────────────────────────────────────────

def deck_02a():
    return deck(
        "02a-iterative-lifecycle",
        "02a · Iterative life cycle & CRISP-ML(Q)",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Lecture 2 Part 1: ML system development is iterative and usually never-ending, "
                    "with lots of back-and-forth. CRISP-DM isn’t enough; CRISP-ML(Q) adds ML + QA. "
                    "I need a usable loop, not a waterfall poster."
                ),
                sources=[L2],
            ),
            slide(
                "Warm-up: walk the ad-click story slowly",
                warm(
                    "<p>Lecture’s running example (compress, don’t skip):</p>"
                    "<ol>"
                    "<li>Metric = impressions</li>"
                    "<li>Collect / label / features / train</li>"
                    "<li>Bad labels → relabel → retrain</li>"
                    "<li>Always predicts “don’t show” (99.99% negatives) → more positives → retrain</li>"
                    "<li>Test set two months old → stale → refresh → retrain → deploy</li>"
                    "<li>Revenue down → switch metric to CTR → go to step 1</li>"
                    "</ol>"
                ),
                sources=[L2],
            ),
            slide(
                "Why “train again” is the process",
                why(
                    "Each retrain edge is triggered by a different discovery: labels, imbalance, "
                    "staleness, business metric. If my diagram has no edges back, I’m lying to myself."
                )
                + "<p>Four hubs Lecture keeps returning to: <strong>scoping → data → modeling → deployment</strong>.</p>",
                sources=[L2],
            ),
            slide(
                "CRISP-DM → CRISP-ML(Q)",
                "<p>CRISP-DM (1999) targeted data mining. Lecture: it doesn’t cover long-lived real-time "
                "inference well and lacks QA methodology for ML.</p>"
                "<p>CRISP-ML(Q) = Cross-Industry Standard Process for ML applications with Quality assurance.</p>"
                + why(
                    "Quality gates (data tests, model tests, monitoring) belong inside the loop diagram."
                ),
                sources=[L2, CRISP],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture 2 contrasts data-mining processes vs ML applications and shows "
                    "“who does what” across roles — ambiguity here stalls even a perfect phase list.</p>"
                    "<p>Industry agile boards that only have “Train model” as a ticket are reenacting the fantasy SDLC.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if the metric is frozen forever? You may optimize impressions while revenue dies.</li>"
                    "<li>What if deployment is owned by another team with a quarterly freeze?</li>"
                    "<li>What if “scoping” never revisits after the first OKR?</li>"
                    "</ul>"
                ),
                sources=[L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Redraw the ad-click story as a state machine with edges labeled "
                    "relabel / rebalance / refresh / change-metric. Mark which edge is a scoping change.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>A model hits 98% accuracy on show/don’t-show ads with extreme class imbalance; "
                    "revenue falls after deploy. Name two life-cycle mistakes and where in "
                    "scoping/data/modeling/deployment you’d intervene first.</p>"
                )
                + hwsol(
                    "<p>Sketch: wrong metric; imbalance / always-negative. Intervene in scoping (CTR/revenue) "
                    "and data (positives, metrics) before “bigger model.”</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Lecture 2 Part 2 is data-centric AI — next deck <strong>02b</strong>. "
                    "Optional: CRISP-ML(Q) writeups for vocabulary only.</p>"
                )
                + result(
                    "<p>Expect loops; put QA in the diagram; revisit metrics when the business moves.</p>"
                ),
                sources=[L2],
            ),
        ],
    )


# ── 02b ────────────────────────────────────────────────────────────────────

def deck_02b():
    return deck(
        "02b-data-centric",
        "02b · Data-centric AI",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Andrew Ng’s framing in Lecture 2: model-centric keeps data fixed and iterates code; "
                    "data-centric keeps the model mostly fixed and systematically improves data. "
                    "I need to see when that wins — and how the Titanic-style exercise trains my eye."
                ),
                sources=[L2],
            ),
            slide(
                "Warm-up: commodity model, unique mess",
                warm(
                    "<p>Imagine everyone fine-tunes the same open-source backbone. "
                    "Your company’s edge is the proprietary, messy dataset. "
                    "If that dataset has inconsistent labels, a fancier head won’t save you.</p>"
                )
                + why(
                    "Lecture: models are often commodities; data is unique — and garbage-in/garbage-out still holds."
                ),
                sources=[L2],
            ),
            slide(
                "Titanic-style bugs (find them before the key)",
                warm(
                    "<p>Made-up passenger table in Lecture 2: missing ages, “F” vs “female”, age=250, "
                    "negative fare, duplicate person, Survived=“Yes” vs 0/1, lifeboat but Survived=0, "
                    "and <strong>leakage</strong> via Lifeboat (known after the outcome).</p>"
                    "<p>Pause: list five issues on paper before reading the lecture key.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Tips that become an engineering loop",
                "<p>Landing-AI-style tips from lecture:</p>"
                "<ol>"
                r"<li>Make labels \(y\) consistent (clear rules / thresholds)</li>"
                "<li>Multiple labelers to spot inconsistency</li>"
                "<li>Clarify instructions from ambiguous examples; document decisions; relabel</li>"
                "<li>Toss bad examples — more data ≠ better if acquisition is broken</li>"
                "<li>Error analysis to focus on a subset</li>"
                "</ol>"
                "<p>Loop: train → error analysis → improve data where it matters → repeat "
                "(OpenAI label errors; Tesla Data Engine stories).</p>",
                sources=[L2],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture lists data-centric methods: outlier/error detection, consensus labels, "
                    "augmentation, feature selection, active learning, curriculum learning, confident learning.</p>"
                    "<p>Also the mind vs data debate quotes (Pearl / Manning / Sutton / Norvig) — "
                    "engineers still need trustworthy pipelines either way. "
                    "~$3T bad-data cost cite (Redman) is the economic hammer.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if you impute missing ages with the global mean <em>and</em> keep Lifeboat? "
                    "You hide missingness and leak the label.</li>"
                    "<li>What if you toss all ambiguous examples and users mostly send ambiguous ones?</li>"
                    "<li>What if RLHF-style feedback still can’t fix low-quality pretraining data "
                    "(lecture caution)?</li>"
                    "</ul>"
                ),
                sources=[L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Draft a 3-bullet labeling guideline distinguishing “scratch defect” vs “dust artifact” "
                    "on pills. Then write one sentence you’d add after two inspectors disagree on a borderline case.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>In the Titanic-style table, name the leakage feature and two schema inconsistencies. "
                    "Propose one automated data test and one guideline update.</p>"
                )
                + hwsol(
                    "<p>Sketch: Lifeboat leakage; F vs female / Survived Yes vs 0/1 / age=250 / duplicates…; "
                    "range &amp; enum tests; ban post-outcome features in guidelines.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Lecture 2 Part 3 MLOps myths &amp; tools → <strong>02c</strong>. "
                    "Module <strong>03</strong> will drill more quality what-ifs.</p>"
                )
                + result(
                    "<p>When data is bad, iterate the data systematically; don’t only swap architectures.</p>"
                ),
                sources=[L2],
            ),
        ],
    )


# ── 02c ────────────────────────────────────────────────────────────────────

def deck_02c():
    return deck(
        "02c-mlops",
        "02c · MLOps myths and tooling",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "Lecture 2 Part 3: MLOps myths, DevOps cadence vs slow ML delivery, "
                    "and a map of tools (data / modeling / ops) plus platforms. "
                    "I need the questions behind the tool logos."
                ),
                sources=[L2],
            ),
            slide(
                "Warm-up: five myths in plain language",
                warm(
                    "<ol>"
                    "<li>Deploying is hard → <em>reliably</em> is hard</li>"
                    "<li>Only 1–2 models → Booking 150+, Uber 1000s, Netflix many use cases</li>"
                    "<li>Rarely update models → reality needs continuous training</li>"
                    "<li>ML transforms the business overnight → not overnight</li>"
                    "<li>Scale is someone else’s problem → most devs are at larger orgs</li>"
                    "</ol>"
                ),
                sources=[L2],
            ),
            slide(
                "Wrong question vs right question",
                "<p>Lecture: “How often SHOULD I update?” is the wrong first question. "
                "Build the ability to update <em>fast and safe</em>, then choose cadence.</p>"
                + why(
                    "DevOps elite performers deploy orders of magnitude more often; "
                    "ML delivery charts still look slow when maturity is low."
                )
                + "<p>Punchline: MLOps = faster, safer, more frequent delivery of ML systems.</p>",
                sources=[L2],
            ),
            slide(
                "10% ML / 90% engineering",
                "<p>Paraphrasing Chip Huyen via lecture: lots of MLE time is wrangling data, "
                "infra, deploy — not tweaking architectures.</p>"
                + why(
                    "If my calendar is 90% training runs, I’m probably under-investing in the system "
                    "that makes training useful."
                ),
                sources=[L2],
            ),
            slide(
                "Tool map (only after the pain is named)",
                lecture_bridge(
                    "<div class=\"grid-2\">"
                    "<div><strong>Data</strong><br>Label Studio, DVC, Feast</div>"
                    "<div><strong>Modeling</strong><br>MLflow, Hyperopt</div>"
                    "<div><strong>Ops</strong><br>Kubeflow, Evidently</div>"
                    "<div><strong>Platforms</strong><br>Vertex, SageMaker, Azure ML, Databricks</div>"
                    "</div>"
                    "<p>Best practices called out: automate heavy steps, standardize handoffs, "
                    "continuous training. Challenges: manual labor, team disconnection, scale limits.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>What if you adopt five tools without standardization? YAML chaos ≠ MLOps.</li>"
                    "<li>What if monitoring pages but nobody owns the remediating data loop?</li>"
                    "<li>What if maturity is “one hero Jupyter notebook on a VM”?</li>"
                    "</ul>"
                ),
                sources=[L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>For a two-person startup, pick one tool each for data versioning, experiment tracking, "
                    "and monitoring. One sentence justification each — name the failure it prevents.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Refute “Deploying is easy” using Lecture 2 myths, then propose a minimum viable "
                    "MLOps stack (three tools) and what you deliberately postpone.</p>"
                )
                + hwsol(
                    "<p>Sketch: reliable deploy + many models + update cadence + maturity; "
                    "e.g. DVC + MLflow + Evidently; postpone full feature store until feature definitions hurt.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Lecture promises MLflow &amp; DVC labs later. Next <strong>03</strong> deepens "
                    "data quality what-ifs; <strong>04–05</strong> connect eval/monitor to serving loops.</p>"
                )
                + result(
                    "<p>MLOps is delivery capability; tools follow named pains in the life cycle.</p>"
                ),
                sources=[L2],
            ),
        ],
    )


# ── 03 ─────────────────────────────────────────────────────────────────────

def deck_03():
    return deck(
        "03-data-labeling-quality",
        "03 · Data, labeling & quality what-ifs",
        [
            slide(
                "What are we trying to understand?",
                inferred("extends Lecture 2 data-centric tips into an operational quality checklist.")
                + ask(
                    "“Clean the CSV” is not a definition. I need operational meaning: completeness, "
                    "consistency, timeliness, label accuracy, no leakage — and how labeling guidelines behave "
                    "like API contracts."
                ),
                sources=[L2],
            ),
            slide(
                "Warm-up: agreement isn’t the same as truth",
                warm(
                    "<p>Two labelers mark 100 images. They agree on 70. Of the 30 disagreements, "
                    "a senior says 20 are genuinely ambiguous.</p>"
                    "<p>Blind majority vote “fixes” numbers but may invent false certainty on the 20.</p>"
                )
                + why(
                    "Quality work is often clarifying the ambiguous set, not maximizing a fake agreement score."
                ),
                sources=[L2],
            ),
            slide(
                "From tips to tests",
                "<p>Translate Lecture 2 bugs into tests I could automate:</p>"
                "<ul>"
                r"<li>Age in \([0, 120]\)</li>"
                "<li>Sex ∈ {male, female} after normalizing F/female</li>"
                "<li>Fare ≥ 0</li>"
                "<li>Unique person IDs</li>"
                "<li>Survived ∈ {0,1}</li>"
                "<li>Forbid post-outcome features like Lifeboat for training</li>"
                "</ul>"
                + why(
                    "Tests turn “we’ll be careful” into something CI can fail."
                ),
                sources=[L2],
            ),
            slide(
                "Guidelines as versioned contracts",
                "<p>Lecture loop: find ambiguous example → discuss → update guideline → relabel affected rows.</p>"
                + why(
                    "If guidelines aren’t versioned, two training runs aren’t comparable — "
                    "the <em>task definition</em> changed silently."
                ),
                sources=[L2],
            ),
            slide(
                "How this shows up in lecture / industry",
                lecture_bridge(
                    "<p>Lecture 2’s pill inspection tips + Titanic exercise + OpenAI/Tesla anecdotes. "
                    "Industry data contracts / Great Expectations-style checks rhyme with the same idea.</p>"
                    "<p>Lecture 1 already warned about poisoning and unequal value of rare points.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>Class priors shift weekly; validation is quarterly → wrong thresholds.</li>"
                    "<li>Toss all hard examples → model never sees production difficulty.</li>"
                    "<li>Privacy bans raw features → you version aggregates / hashes carefully.</li>"
                    "<li>Drift alert without labels online → need proxies (preview module 04).</li>"
                    "</ul>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Write three data tests (in words) that would have caught negative fares, age=250, "
                    "and duplicate Brown rows. Then invent one leakage bug for a churn model.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style / HW scaffold",
                hwq(
                    "<p>Design a labeling guideline change process for a 3-person team: who proposes, "
                    "who approves, how you find affected rows, how you version the guideline ID in training metadata.</p>"
                )
                + hwsol(
                    "<p>Sketch: proposal from error analysis → short review → guideline vN → query by old rule → "
                    "relabel → log guideline_id with dataset snapshot.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Revisit Lecture 2 Titanic key. Next <strong>04</strong>: offline vs online eval "
                    "and monitoring when labels are delayed.</p>"
                )
                + result(
                    "<p>Data quality is tested, versioned, and clarified — not hoped for.</p>"
                ),
                sources=[L2],
            ),
        ],
    )


# ── 04 ─────────────────────────────────────────────────────────────────────

def deck_04():
    return deck(
        "04-train-eval-monitor",
        "04 · Training, evaluation & monitoring bridge",
        [
            slide(
                "What are we trying to understand?",
                inferred("bridges Lecture 1 research-vs-production with Lecture 2 continuous training.")
                + ask(
                    "How do I know a model is good enough to ship — and still good next week — "
                    "when offline sets go stale and labels arrive late?"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Warm-up: two dashboards",
                warm(
                    "<p><strong>Offline:</strong> fixed test set, AUC / accuracy / nDCG.</p>"
                    "<p><strong>Online:</strong> A/B on live traffic, business KPI, latency SLO.</p>"
                    "<p>Lecture 2’s “test set is two months old” story: offline can look fine while yesterday’s "
                    "traffic already shifted.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Candidate selection vs release decision",
                why(
                    "Systems practice separates picking a candidate (offline + slices) from releasing "
                    "(online guardrails). Collapsing them is how always-negative classifiers ship."
                )
                + "<p>Under 1:10000 imbalance, accuracy is a trap — use precision/recall on the rare class "
                "or a cost-weighted utility.</p>",
                sources=[L1, L2],
            ),
            slide(
                "Error analysis as the bridge",
                "<p>Data-centric loop from the training desk: train → slice errors → decide data vs features "
                "vs capacity → retrain.</p>"
                + why(
                    "Without slices, average loss improves while a critical cohort collapses."
                ),
                sources=[L2],
            ),
            slide(
                "Monitoring sketch (not a finished product)",
                r"<p>Simple drift check idea:</p>"
                r"\[ \Delta_j = \big|\hat\mu_j^{\mathrm{today}} - \hat\mu_j^{\mathrm{train}}\big| / \hat\sigma_j^{\mathrm{train}} \]"
                r"<p>Large \(\Delta_j\) → review, not automatic panic. Integrity checks catch broken pipelines; "
                "delayed labels catch true performance later (fraud chargebacks).</p>"
                + lecture_bridge(
                    "<p>Lecture 2 points at tools like Evidently for drift/anomaly alerts; "
                    "continuous training is listed as a best practice.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>Nightly fine-tune with batch size 1 overfits yesterday’s spam campaign.</li>"
                    "<li>Monitor uses a leaked feature → misses real regressions.</li>"
                    "<li>Online metric moves for business reasons unrelated to the model.</li>"
                    "</ul>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Propose one offline metric and one online metric for ad CTR that would have caught "
                    "the Lecture 2 failure. Then design a 3-tier alert: page now / ticket today / weekly review.</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Ground truth for fraud arrives in 30 days. Describe an evaluation plan with "
                    "(a) immediate proxies, (b) delayed label evaluation, (c) a rollback rule.</p>"
                )
                + hwsol(
                    "<p>Sketch: proxy = high-risk rate / manual review agreement / latency; "
                    "delayed precision-recall; rollback if proxy burns error budget or delayed metric drops vs control.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Next <strong>05</strong>: batch vs online serving and feedback loops that feed module 03’s "
                    "data engine. Re-read Lecture 1 latency citations when writing SLOs.</p>"
                )
                + result(
                    "<p>Offline selects; online releases; monitoring + delayed labels keep the loop honest.</p>"
                ),
                sources=[L1, L2],
            ),
        ],
    )


# ── 05 ─────────────────────────────────────────────────────────────────────

def deck_05():
    return deck(
        "05-deploy-serve-feedback",
        "05 · Deployment, serving & feedback loops",
        [
            slide(
                "What are we trying to understand?",
                inferred("answers Lecture 1 questions on online vs batch and cloud vs edge.")
                + ask(
                    "When do I precompute scores vs score per request? How do I deploy reliably "
                    "(Lecture 2 myth: deploying is easy)? How do production mistakes become better data?"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Warm-up: two serving modes",
                warm(
                    "<ul>"
                    "<li><strong>Batch:</strong> nightly churn scores → table. High throughput; latency of hours OK.</li>"
                    "<li><strong>Online:</strong> fraud score at checkout. Milliseconds matter; features must be fresh.</li>"
                    "</ul>"
                    "<p>If I serve “online” with features refreshed daily, I paid for online infra and still "
                    "decide on stale inputs.</p>"
                ),
                sources=[L1],
            ),
            slide(
                "Reliable deploy: canaries and versions",
                "<p>Canary 5% traffic to model B; watch latency + proxy KPI; auto-rollback if error budget burns.</p>"
                + why(
                    "Reliable deploy needs versioned models <em>and</em> versioned feature schemas "
                    "(Lecture 1 coupling). Otherwise canaries compare apples to skew."
                ),
                sources=[L1, L2],
            ),
            slide(
                "Cloud vs edge",
                "<p>Edge (phone NPU) changes packaging, quantization, and update channels "
                "(app stores may lag weeks). Cloud can roll faster but costs per call and needs connectivity.</p>"
                + why(
                    "Hardware choice from the five-circle diagram shows up as a release-engineering problem."
                ),
                sources=[L1],
            ),
            slide(
                "Feedback loops (Data Engine style)",
                lecture_bridge(
                    "<p>Lecture 2 Tesla “Data Engine”: deployed model finds hard/wrong cases → relabel → "
                    "retrain → redeploy. Same spirit as active learning with a production filter.</p>"
                    "<p>Without a closed loop, monitoring only pages humans; with a loop, alerts feed data-centric work.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Corner cases & what-ifs",
                whatif(
                    "<ul>"
                    "<li>Feedback oversamples viral edge cases → model drifts toward niches.</li>"
                    "<li>Edge model can’t update for weeks → need graceful degradation / server override.</li>"
                    "<li>Batch scores for a use case that needed real-time ETA features.</li>"
                    "</ul>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Practice",
                practice(
                    "<p>Write a go/no-go checklist with three metrics before promoting a canary. "
                    "Then design a sampling policy: 50% random errors + 50% stratified rare classes — "
                    "why both?</p>"
                ),
                sources=[],
            ),
            slide(
                "Sample exam-style question",
                hwq(
                    "<p>Compare batch vs online prediction for ride ETA. Argue which features must be online. "
                    "Then describe one feedback-loop failure mode and a mitigation.</p>"
                )
                + hwsol(
                    "<p>Sketch: traffic/GPS freshness → online; mitigation for niche overfitting = mix random "
                    "and stratified samples + cap weight per incident type.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Further / next bridge",
                further(
                    "<p>Lecture 2 tool pointers (Kubeflow etc.). Next <strong>06</strong> practice set "
                    "pulls Lectures 1–2 + modules 03–05 into exam-style prompts.</p>"
                )
                + result(
                    "<p>Serving mode matches freshness/SLO; deploy is versioned; feedback closes the life cycle.</p>"
                ),
                sources=[L2],
            ),
        ],
    )


# ── 06 ─────────────────────────────────────────────────────────────────────

def deck_06():
    return deck(
        "06-practice-further",
        "06 · Practice & further study",
        [
            slide(
                "What are we trying to understand?",
                ask(
                    "HW isn’t fully released yet. I still need exam-style practice that uses Lecture 1–2 "
                    "vocabulary and the systems bridges in modules 03–05 — without fake certainty."
                ),
                sources=[L1, L2],
            ),
            slide(
                "Warm-up: how to practice one claim",
                warm(
                    "<p>Method I’ll reuse:</p>"
                    "<ol>"
                    "<li>Take one lecture claim</li>"
                    "<li>Invent a tiny numeric or product scenario</li>"
                    "<li>Ask what breaks if an assumption fails</li>"
                    "<li>Write a 5-sentence systems answer out loud</li>"
                    "</ol>"
                )
                + why(
                    "Interviews and exams here reward trade-offs (metric, data, latency, ownership), "
                    "not logo bingo."
                ),
                sources=[],
            ),
            slide(
                "Recap map before questions",
                "<ul>"
                "<li>01: why systems, five circles, GenAI cost, research vs prod, coupling/quant</li>"
                "<li>02: iterative loop, data-centric, MLOps myths/tools</li>"
                "<li>03–05: quality tests, offline/online/monitor, serve + feedback</li>"
                "</ul>"
                + practice(
                    "<p>Close notes and recite the four hubs: scoping, data, modeling, deployment.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Exam set A — life cycle & stakeholders",
                hwq(
                    "<p><strong>Q1.</strong> 98% accuracy on ad show/don’t-show with 99.99% negatives; "
                    "revenue falls. Two systems mistakes + diagnoses.</p>"
                    "<p><strong>Q2.</strong> Contrast research vs production on objectives, compute, data "
                    "with one product example each.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Sketches for set A (try first)",
                hwsol(
                    "<p><strong>Q1:</strong> metric mismatch (impressions/accuracy vs CTR/revenue); "
                    "always-negative under imbalance. Diagnose with PR on positives, online CTR, freshness slices.</p>"
                    "<p><strong>Q2:</strong> restated Lecture 1 table + concrete product per row.</p>"
                )
                + whatif(
                    "<p>What if labels arrive in 30 days? Say proxies explicitly in the diagnosis plan.</p>"
                ),
                sources=[L1, L2],
            ),
            slide(
                "Exam set B — data-centric & MLOps",
                hwq(
                    "<p><strong>Q3.</strong> Titanic-style: leakage + two schema issues; one test; one guideline update.</p>"
                    "<p><strong>Q4.</strong> Refute “deploying is easy”; propose DVC/MLflow/Evidently-style MVP "
                    "and what you postpone.</p>"
                )
                + hwsol(
                    "<p><strong>Q3:</strong> Lifeboat; enums/duplicates/ranges; ban post-outcome features.</p>"
                    "<p><strong>Q4:</strong> reliable deploy, many models, cadence, maturity; postpone full platform.</p>"
                ),
                sources=[L2],
            ),
            slide(
                "Exam set C — serving & efficiency",
                hwq(
                    "<p><strong>Q5.</strong> LLM blows 100 ms budget — three systems levers ≠ train frontier from scratch.</p>"
                    "<p><strong>Q6.</strong> Why version data/features with code? Time-travel vignette.</p>"
                )
                + hwsol(
                    "<p><strong>Q5:</strong> distill, quantize+calibrate, cache/RAG, batch where allowed.</p>"
                    "<p><strong>Q6:</strong> feature definition changes without snapshot → skew.</p>"
                ),
                sources=[L1, DETTMERS],
            ),
            slide(
                "Practice: timed block",
                practice(
                    "<p>Set a 25-minute timer. Pick Q1+Q5. Write full prose as in an exam. "
                    "Only then compare to sketches. Note one place you jumped to the answer too fast.</p>"
                ),
                sources=[],
            ),
            slide(
                "How this shows up when HW lands",
                lecture_bridge(
                    "<p>When homework appears, map each part onto a module and add a "
                    "“Sample from HW…” aside into the matching deck rather than inventing a parallel track.</p>"
                )
                + further(
                    "<p>Reading list: Sculley; Kaplan; Dettmers LLM.int8(); Lecture PDFs 1–2; "
                    "upcoming MLflow/DVC labs; Chip Huyen book externally.</p>"
                ),
                sources=[L1, L2, SCULLEY],
            ),
            slide(
                "Further / close the loop",
                further(
                    "<p>Return to any thin spot: 01a for motivation, 02b for data bugs, 05 for serving. "
                    "Keep Student Walkthrough voice on actual HW theory when released.</p>"
                )
                + result(
                    "<p>You can narrate the life cycle, poke holes with what-ifs, and write trade-off answers.</p>"
                ),
                sources=[L1, L2],
            ),
        ],
    )


# ── catalog assembly ───────────────────────────────────────────────────────

MODULES = [
    {"id": "session", "title": "0 · Session", "builders": [deck_00]},
    {
        "id": "intro",
        "title": "1 · Introduction (Lecture 1)",
        "builders": [deck_01a, deck_01b, deck_01c, deck_01d, deck_01e],
    },
    {
        "id": "lifecycle",
        "title": "2 · ML system life cycle (Lecture 2)",
        "builders": [deck_02a, deck_02b, deck_02c],
    },
    {"id": "data", "title": "3 · Data / labeling / quality", "builders": [deck_03]},
    {"id": "train", "title": "4 · Train / eval / monitor", "builders": [deck_04]},
    {"id": "deploy", "title": "5 · Deploy / serve / feedback", "builders": [deck_05]},
    {"id": "practice", "title": "6 · Practice & further study", "builders": [deck_06]},
]


def main() -> None:
    DECKS.mkdir(parents=True, exist_ok=True)
    try:
        from deep import get_builders
        from deep._density import ensure_density

        deep_map = get_builders()
    except Exception:
        deep_map = {}
        ensure_density = None  # type: ignore

    catalog_modules = []
    total = 0
    for module in MODULES:
        decks_meta = []
        for builder in module["builders"]:
            d = builder()
            if d["id"] in deep_map and ensure_density is not None:
                d = ensure_density(deep_map[d["id"]]())
            path = DECKS / f"{d['id']}.json"
            path.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            n = len(d["slides"])
            total += n
            decks_meta.append(
                {
                    "id": d["id"],
                    "title": d["title"],
                    "file": f"decks/{d['id']}.json",
                    "slides": n,
                }
            )
            print(f"wrote {path.name} ({n} slides)")
        catalog_modules.append(
            {"id": module["id"], "title": module["title"], "decks": decks_meta}
        )

    catalog = {
        "title": "Interactive MLSE teaching session",
        "summary": (
            "Student-walkthrough decks covering Lecture 1 Introduction, "
            "Lecture 2 ML system development life cycle, and systems foundations "
            "for data, training/evaluation/monitoring, deployment, and practice."
        ),
        "modules": catalog_modules,
    }
    out = ROOT / "catalog.json"
    out.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"catalog → {out} ({total} slides across {sum(len(m['decks']) for m in catalog_modules)} decks)")


if __name__ == "__main__":
    main()
