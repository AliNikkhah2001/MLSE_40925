"""Deep deck: 01d-research-vs-production — Research vs production ML."""

from __future__ import annotations

from ._lib import BRIEF, HUYEN, L1, RULES, SCULLEY, SRE_MON, box, deck, micro_quiz_host, p, slide

SVG_STICKY = """
<figure class="media" aria-label="Four stakeholder sticky notes">
<svg viewBox="0 0 720 260" width="100%" role="img">
  <rect x="30" y="40" width="150" height="100" rx="6" fill="#fff7d6" stroke="#a68b00"/>
  <text x="105" y="85" text-anchor="middle" font-size="13" font-weight="700">ML team</text>
  <text x="105" y="110" text-anchor="middle" font-size="11">max accuracy</text>
  <rect x="200" y="40" width="150" height="100" rx="6" fill="#fff7d6" stroke="#a68b00"/>
  <text x="275" y="85" text-anchor="middle" font-size="13" font-weight="700">Sales</text>
  <text x="275" y="110" text-anchor="middle" font-size="11">sell more ads</text>
  <rect x="370" y="40" width="150" height="100" rx="6" fill="#fff7d6" stroke="#a68b00"/>
  <text x="445" y="85" text-anchor="middle" font-size="13" font-weight="700">Product</text>
  <text x="445" y="110" text-anchor="middle" font-size="11">fast inference</text>
  <rect x="540" y="40" width="150" height="100" rx="6" fill="#fff7d6" stroke="#a68b00"/>
  <text x="615" y="85" text-anchor="middle" font-size="13" font-weight="700">Manager</text>
  <text x="615" y="110" text-anchor="middle" font-size="11">maximize profit</text>
  <text x="360" y="190" text-anchor="middle" font-size="13">One test-set accuracy number leaves most notes unhappy</text>
  <text x="360" y="220" text-anchor="middle" font-size="12" fill="#5a2e12">Lecture 1 stakeholder sequence as conflict, not a list</text>
</svg>
<figcaption>Four sticky notes: production utility is multi-stakeholder; a leaderboard cell is not a product contract.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — why one leaderboard number isn’t enough",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Lecture 1’s big comparison table: research often optimizes model performance; production has "
                "many stakeholders, cares about fast inference, shifting data, fairness, interpretability. I need "
                "to feel why a single test-set accuracy is not a shipping contract — and what replaces it.</p>",
            )
            + p(
                "Core idea (hop 0): <dfn>research vs production ML</dfn> contrasts success metrics, compute "
                "priorities (train vs infer), data regimes, and constraints like fairness/interpretability. "
                "You need this because later lifecycle and monitoring decks assume offline accuracy ≠ online utility."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> different success metrics; latency vs throughput; "
                "data/fairness/interpretability rows.</li>"
                "<li><strong>Hop 2:</strong> offline ≠ online utility; A/B tests; ownership of incidents.</li></ul>",
            ),
            sources=[L1, RULES, HUYEN],
        ),
        slide(
            "History — from leaderboards to production guides",
            p(
                "Academic culture optimized leaderboards; practitioners wrote postmortems. Google’s Rules of ML "
                "and the Brief Guide to Running ML Systems in Production pushed measurement, simple first models, "
                "and operational realities. SRE monitoring chapters gave vocabulary for latency, traffic, errors, "
                "and saturation — the four golden signals — that production ML services inherit. Sculley warned "
                "that hidden feedback loops make production objectives drift even when offline metrics look fine."
            )
            + box(
                "intuition",
                "Why history softens the culture clash",
                "<p><em>Research and production are different artifact classes — not “smart vs dumb.” The clash "
                "is objective functions and constraints.</em></p>",
            )
            + box(
                "def",
                "Glossary — leaderboard utility",
                "<p><dfn>Leaderboard-style ML</dfn> (Lecture 1 phrasing) ranks models on a narrow score. Production "
                "wants a richer utility: performance, latency, cost, interpretability, robustness, hardware needs, "
                "and adaptation under shift.</p>",
            )
            + p(
                "Ethayarajh &amp; Jurafsky-style critiques of NLP leaderboards are the academic echo of the same "
                "dissatisfaction Lecture 1 channels into systems design."
            ),
            sources=[RULES, BRIEF, SRE_MON, SCULLEY, L1],
        ),
        slide(
            "Hop 2 — offline accuracy ≠ online utility",
            p(
                "Hop 2: an offline metric is computed on a frozen labeled set. <dfn>Online utility</dfn> is what "
                "users and the business experience under live traffic, feedback loops, and delayed labels. A model "
                "can raise validation AUROC while hurting revenue if it changes user behavior, lags on a slice, "
                "or violates latency so users bounce."
            )
            + box(
                "example",
                "Warm-up mismatch",
                "<p>Offline accuracy 98% on ad show/don’t-show with 99.99% negatives. Always predicting “don’t "
                "show” looks strong offline and destroys revenue online. The metric lied about the product.</p>",
            )
            + box(
                "whatif",
                "What if labels arrive in 30 days?",
                "<p>Then online quality metrics need proxies (clicks, complaints, human review) — otherwise you "
                "steer blind for a month. Ownership must include who watches proxies.</p>",
            )
            + p(
                "You need this hop because “research vs production” is partly “which ruler is allowed to declare "
                "success.”"
            ),
            sources=[L1, RULES, SCULLEY, HUYEN],
        ),
        slide(
            "Hop 2 — A/B tests and incident ownership",
            p(
                "Hop 2 continued: an <dfn>A/B test</dfn> (or canary with business metrics) compares variants on "
                "live traffic with a pre-registered success metric and stop rules. <dfn>Incident ownership</dfn> "
                "names who gets paged when latency, errors, or quality proxies burn — research papers rarely "
                "assign on-call."
            )
            + box(
                "example",
                "Ownership card",
                "<p>Fraud score v4 canary at 5%. ML owns offline gate; platform owns p99 latency; risk owns "
                "false-positive complaints. If only ML looks at AUROC during canary, product and risk are "
                "undeclared consumers of the decision — Sculley vibes.</p>",
            )
            + box(
                "intuition",
                "Why ownership is hop-2",
                "<p><em>Without owners, production “metrics” are screenshots nobody is accountable for.</em></p>",
            )
            + p(
                "Google’s production ML guidance and SRE monitoring chapter both insist on actionable signals "
                "tied to responders — the social half of research-vs-production."
            ),
            sources=[BRIEF, SRE_MON, SCULLEY, RULES],
        ),
        slide(
            "Warm-up — four sticky notes",
            box(
                "example",
                "Warm-up",
                "<p>Imagine four notes on a wall: ML team — highest accuracy; Sales — sell more ads; Product — "
                "fastest inference; Manager — maximize profit. Pick a single test-set accuracy. Which notes are "
                "still unhappy? Usually three of four — latency, revenue, and profit constraints never entered "
                "the accuracy cell.</p>",
            )
            + SVG_STICKY
            + box(
                "intuition",
                "Why this step",
                "<p><em>This is the Lecture 1 stakeholder sequence — I’m replaying it as a conflict, not a list "
                "to memorize.</em></p>",
            ),
            sources=[L1, HUYEN],
        ),
        slide(
            "Hop 1 — different success metrics",
            p(
                "Hop 1: research success is often “state of the art on benchmark B.” Production success is a "
                "bundle: quality on critical slices, latency/availability SLOs, cost, fairness constraints, "
                "and operational load. Rules of ML push measuring what matters before chasing fancy models — "
                "Phase I is infrastructure and metrics discipline."
            )
            + box(
                "example",
                "Metric bundle toy",
                "<p>Search ranking: nDCG@10 on a judged set + p95 latency &lt; 100ms + no revenue regression in "
                "A/B + max cost per 1k queries. Any one alone can look “green” while the product is red.</p>",
            )
            + box(
                "def",
                "Glossary — stakeholder metric",
                "<p>A <dfn>stakeholder metric</dfn> is a number someone with power will use to accept or reject "
                "a launch. If it is not instrumented, that stakeholder will invent a vibe in the launch meeting.</p>",
            )
            + p(
                "Huyen frames design around business objectives and constraints; Lecture 1’s table is the same "
                "idea in comparison rows."
            ),
            sources=[L1, RULES, HUYEN],
        ),
        slide(
            "Hop 1 — latency vs throughput",
            p(
                "Lecture metaphor: latency = time for one leaf to fall; throughput = leaves per second. "
                "Real-time paths need low latency under load; batch jobs tolerate higher latency and push "
                "throughput. Cited vibes: ~100 ms delay can hurt conversion; phones abandon slow pages. "
                "Research compute priority is often fast <em>training</em>; production usually needs fast "
                "<em>inference</em>. Same GPUs, different objective."
            )
            + box(
                "example",
                "Numeric contrast",
                "<p>Batch embedding job: 2 hours for 50M rows OK (high throughput). Checkout fraud score: "
                "p99 80ms hard. A research-trained giant model that needs 300ms is a production non-starter "
                "even if paper accuracy wins.</p>",
            )
            + box(
                "intuition",
                "Why this hop-1 row matters",
                "<p><em>Confusing train-time speed with serve-time latency is a classic research→prod bug.</em></p>",
            )
            + box(
                "whatif",
                "What if you optimize only CTR and ignore latency?",
                "<p>Conversion can fall anyway — users bounce before the clever ranker returns.</p>",
            ),
            sources=[L1, SRE_MON, HUYEN],
        ),
        slide(
            "Hop 1 — data, fairness, interpretability rows",
            p(
                "Research data: often cleaner, more static, collected for the benchmark. Production data: messy, "
                "shifting, biased in unknown ways, privacy-constrained. Fairness and interpretability are “nice” "
                "in many papers and requirements in many products (Lecture’s surgeon poll on interpretability)."
            )
            + box(
                "example",
                "Slice failure",
                "<p>Global accuracy 91%; night-shift dialect slice 72%; complaints cluster there. Average metric "
                "hid a fairness/quality incident. Production tables must include slice floors when slices matter.</p>",
            )
            + box(
                "def",
                "Glossary — interpretability (product sense)",
                "<p><dfn>Interpretability</dfn> here means a stakeholder can get an actionable explanation of a "
                "decision (why was this loan denied / why flagged). It is a product/compliance constraint, not "
                "only a visualization aesthetic.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>If I only report average accuracy, I hide cohort failures and unexplained decisions.</em></p>",
            ),
            sources=[L1, RULES, BRIEF],
        ),
        slide(
            "Applications — richer utilities",
            p(
                "Lecture 1 “Leaderboard-style ML” wants richer utilities adaptive to each company’s needs. "
                "Course bridge: 02a lifecycle gates, 04 online metrics, 05 canaries all implement production "
                "success definitions. Outside: ads (latency+revenue), lending (fairness+explanations), moderation "
                "(guideline versions + precision on review queue)."
            )
            + box(
                "practice",
                "Quick application",
                "<p>Pick one product you use. Name one research-style metric and one production constraint that "
                "could veto a “better” model.</p>",
            )
            + p(
                "Application of 01d in meetings: when someone waves a benchmark screenshot, ask which sticky "
                "notes are still unhappy — and who owns the incident if launch goes wrong."
            ),
            sources=[L1, RULES, HUYEN, BRIEF],
        ),
        slide(
            "Playground — tiny multi-objective utility",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I encode quality with a latency guardrail. Raise λ and watch who wins politically. This is "
                "Lecture 1’s conflict turned into a one-line utility.</p>",
            )
            + box(
                "intuition",
                "Why a utility playground",
                "<p><em>Why:</em> production vs research becomes concrete when shipping flips as p95 crosses "
                "the threshold under different λ.</p>",
            )
            + """<pre class="playground">
# U = nDCG - λ * 1[p95_ms > budget]
candidates = [
    {"name": "big_model", "ndcg": 0.82, "p95_ms": 140},
    {"name": "mid_model", "ndcg": 0.79, "p95_ms": 95},
    {"name": "tiny_model", "ndcg": 0.74, "p95_ms": 40},
]
budget = 100
for lam in [0.0, 0.05, 0.2]:
    print(f"--- λ={lam} ---")
    scored = []
    for c in candidates:
        penalty = lam if c["p95_ms"] > budget else 0.0
        U = c["ndcg"] - penalty
        scored.append((U, c))
    scored.sort(reverse=True)
    for U, c in scored:
        flag = "FAIL_SLO" if c["p95_ms"] > budget else "ok"
        print(f"{c['name']:10s} U={U:.3f} nDCG={c['ndcg']} p95={c['p95_ms']} {flag}")
</pre>""",
            sources=[L1, HUYEN, SRE_MON],
        ),
        slide(
            "Corner cases & what-ifs",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if you optimize only CTR and ignore latency? Conversion can fall anyway.</li>"
                "<li>What if the validation set is two months old (foreshadow Lecture 2 ad-click story)?</li>"
                "<li>What if fairness is measured only on one demographic attribute you happen to have?</li>"
                "<li>What if A/B is underpowered on the safety slice?</li>"
                "<li>What if research publishes only average accuracy and production copies that culture?</li>"
                "</ul>",
            )
            + p(
                "Corners show that production tables fail open when slices, delay, or ownership are missing — "
                "the same class of failure as undeclared consumers in Sculley."
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not treat “we beat the benchmark” as a launch criterion without latency, cost, and "
                "stakeholder metrics.</p>",
            ),
            sources=[L1, SCULLEY, RULES],
        ),
        slide(
            "Practice + sample question",
            box(
                "practice",
                "Practice",
                "<p>Write a one-line utility mixing quality and a latency guardrail for search ranking, e.g. "
                "\\( U = \\mathrm{nDCG} - \\lambda\\,\\mathbf{1}[\\mathrm{p95} > 100\\,\\mathrm{ms}] \\). "
                "Then say in words what \\(\\lambda\\) is doing politically (who wins when \\(\\lambda\\) grows).</p>",
            )
            + box(
                "hwq",
                "Sample exam-style / HW scaffold",
                "<p>Fill a 3-row table (objectives, compute priority, data) contrasting research vs production "
                "with one concrete product example per row. Then add a fourth row of your choice (fairness or "
                "interpretability).</p>",
            )
            + box(
                "hwsol",
                "Sketch (try first)",
                "<p>Restate Lecture 1 table: objectives (benchmark vs multi-stakeholder utility); compute "
                "(fast train vs fast infer); data (static/clean vs shifting/messy). Examples: checkout fraud for "
                "latency; lending for fairness; clinical decision support for interpretability.</p>",
            ),
            sources=[L1, RULES, HUYEN],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further study",
                "<p>Re-skim Lecture 1 comparison tables; Rules of ML; Brief Guide to Running ML in Production; "
                "SRE monitoring golden signals; Sculley feedback-loop section. Next <strong>01e</strong>: "
                "code↔data coupling, versioning pain, poisoning, quantization.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Production utility is multi-objective; latency and shifting data are first-class; offline "
                "winners need online/A-B and owners. Research and production differ by constraints and rulers, "
                "not by IQ.</p>",
            )
            + p(
                "Sticky sentence: ask which sticky notes are still unhappy before celebrating a leaderboard cell."
            ),
            sources=[L1, RULES, BRIEF, SRE_MON, SCULLEY],
        ),
        slide(
            "Micro-quiz — research vs production",
            micro_quiz_host(
                "Items cover sticky-note stakeholder conflicts, latency versus throughput, and why offline leaderboard "
                "cells mislead production. I commit before revealing each why.",
                "Can I replay the four sticky notes (ML team, sales, product, manager) and name which remain unhappy "
                "when I only announce test-set accuracy? Can I define latency as one leaf falling versus throughput as "
                "leaves per second without swapping training FLOPs into the sentence?",
                "Warm-up: ninety-eight percent accuracy on ads with ninety-nine point nine nine percent negatives — "
                "always-don’t-show can look strong offline. Fraud chargebacks arriving thirty days later mean online "
                "quality is a delayed label problem, not a single dashboard refresh.",
                "What breaks if product optimizes only click-through while p99 inference creeps past the signed "
                "service level? Conversion falls even though the research slide still shows a higher area under curve. "
                "Validation frozen two months ago flatters offline while yesterday’s traffic already shifted.",
                "Mark any choice that collapses production utility into one offline number. Trade-off answers should "
                "name at least two stakeholders or constraints before I click.",
            ),
            sources=[L1, RULES, SRE_MON, SCULLEY],
            quiz=[
                {
                    "q": "Why can 98% offline accuracy on a heavily negative ad dataset be a production failure?",
                    "choices": [
                        "Because 98% is low",
                        "Because a trivial always-negative policy can look strong offline while destroying revenue online",
                        "Because GPUs cannot serve ads",
                        "Because A/B tests are illegal",
                    ],
                    "answer": "Because a trivial always-negative policy can look strong offline while destroying revenue online",
                    "why": "Offline ruler ≠ online utility under imbalance.",
                },
                {
                    "q": "Research often prioritizes fast training; production often prioritizes…",
                    "choices": [
                        "Fast inference under latency SLOs",
                        "Larger batch sizes only",
                        "Ignoring stakeholders",
                        "Higher FLOPs regardless of users",
                    ],
                    "answer": "Fast inference under latency SLOs",
                    "why": "Lecture 1 compute-priority contrast.",
                },
                {
                    "q": "In the four sticky-note warm-up, what does a single test-set accuracy leave unresolved?",
                    "choices": [
                        "Nothing — accuracy covers all stakeholders",
                        "Sales/product/manager constraints like revenue, latency, and profit",
                        "Only GPU brand choice",
                        "Only the choice of activation function",
                    ],
                    "answer": "Sales/product/manager constraints like revenue, latency, and profit",
                    "why": "Stakeholder conflict is the point of the warm-up.",
                },
                {
                    "q": "What breaks if a canary watches only AUROC with no latency/error owners?",
                    "choices": [
                        "Nothing if AUROC rises",
                        "Saturation/latency/product incidents can ship unnoticed — undeclared consumers of risk",
                        "SRE golden signals become optional forever",
                        "Fairness automatically improves",
                    ],
                    "answer": "Saturation/latency/product incidents can ship unnoticed — undeclared consumers of risk",
                    "why": "Hop-2 ownership + SRE signals; Sculley undeclared consumers vibe.",
                },
            ],
        ),
    ]
    return deck("01d-research-vs-production", "01d · Research vs production", slides)
