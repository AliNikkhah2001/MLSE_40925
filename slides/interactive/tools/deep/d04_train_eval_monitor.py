"""Deep deck: 04-train-eval-monitor — Training, evaluation & monitoring."""

from __future__ import annotations

from ._lib import L2, RULES, HUYEN, SRE_MON, SRE_MLOPS, ML_MON, SCULLEY, box, deck, micro_quiz_host, p, slide

SVG_TWO_DASH = """
<figure class="media"><svg viewBox="0 0 720 240" width="100%" role="img">
  <rect x="20" y="40" width="320" height="180" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="180" y="70" text-anchor="middle" font-size="14" font-weight="700">Offline eval dashboard</text>
  <text x="40" y="105" font-size="12">AUROC / FPR slices</text>
  <text x="40" y="130" font-size="12">calibration / bias slices</text>
  <text x="40" y="155" font-size="12">candidate vs champion</text>
  <text x="40" y="180" font-size="12">gate: ship / no-ship</text>
  <rect x="380" y="40" width="320" height="180" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="540" y="70" text-anchor="middle" font-size="14" font-weight="700">Online monitor dashboard</text>
  <text x="400" y="105" font-size="12">latency · traffic · errors · sat.</text>
  <text x="400" y="130" font-size="12">prediction volume / null rates</text>
  <text x="400" y="155" font-size="12">freshness / drift proxies</text>
  <text x="400" y="180" font-size="12">business KPIs + pages</text>
</svg>
<figcaption>Two dashboards: release decision ≠ production health.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — train vs release vs watch",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Training produces candidates. Evaluation decides release. Monitoring decides whether yesterday’s release "
                "is still sane. I keep mixing these three — this deck separates them.</p>",
            )
            + p(
                "Hop 0: bridge <dfn>offline evaluation</dfn> (batch metrics on held-out data), <dfn>release gates</dfn> "
                "(candidate vs champion policy), and <dfn>production monitoring</dfn> (live health + quality signals). "
                "You need the bridge before deploy/canary (05)."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> offline vs online metrics; candidate gates; drift/freshness monitoring.</li>"
                "<li><strong>Hop 2:</strong> four golden signals; training–serving skew; error-analysis loops.</li></ul>",
            ),
            sources=[L2, ML_MON, HUYEN],
        ),
        slide(
            "History — SRE golden signals meet ML",
            p(
                "Google SRE’s monitoring chapter popularized the <strong>four golden signals</strong>: latency, traffic, "
                "errors, saturation. ML crash-course monitoring adds prediction-quality and skew concerns. SRE↔MLOps "
                "posts treat freshness as an SLO. Rules of ML: keep the pipeline solid and measure. Huyen’s monitoring "
                "themes close the textbook loop."
            )
            + box(
                "def",
                "Glossary — four golden signals",
                "<p><dfn>Latency</dfn> (how long), <dfn>traffic</dfn> (demand), <dfn>errors</dfn> (fail rate), "
                "<dfn>saturation</dfn> (resource fullness). ML adds quality/freshness/drift on top — not instead.</p>",
            ),
            sources=[SRE_MON, ML_MON, SRE_MLOPS, RULES],
        ),
        slide(
            "Hop 2 — golden signals in an ML service",
            p(
                "Hop 2 applied: p99 model latency; QPS; 5xx + timeout rate; CPU/GPU/queue depth. If you only watch AUROC "
                "weekly, you miss Tuesday’s saturation-driven timeouts."
            )
            + box(
                "example",
                "Warm-up numbers",
                "<p>Traffic doubles to 2×; saturation hits; latency p99 40ms→180ms; timeouts count as errors. Offline "
                "AUROC unchanged. Online failures are classic SRE — still “ML system” failures.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m forcing ML folks to inherit SRE primitives before inventing exotic drift dashboards.</em></p>",
            ),
            sources=[SRE_MON, ML_MON],
        ),
        slide(
            "Hop 2 — training–serving skew + error analysis",
            p(
                "<dfn>Training–serving skew</dfn>: mismatch between train-time and serve-time features/code. "
                "<dfn>Error analysis</dfn>: structured review of mistakes → data/model/process tickets (feeds 02a loop)."
            )
            + box(
                "example",
                "Skew taxonomy skim",
                "<ul><li>Code skew: different libraries.</li><li>Data skew: different aggregates/windows.</li>"
                "<li>Feedback skew: model changes future labels (Sculley loops — more in 05).</li></ul>",
            ),
            sources=[ML_MON, SCULLEY, HUYEN],
        ),
        slide(
            "Hop 1 — offline vs online metrics",
            p(
                "Ask/orient: why can a challenger win the offline bake-off and still lose the canary? Hop 1 splits two "
                "rulers. <dfn>Offline metrics</dfn> estimate quality on frozen labeled data; <dfn>online metrics</dfn> "
                "measure live user/system outcomes. They disagree when training–serving skew, label delay, or metric "
                "mismatch bites — and that disagreement is information, not paradox."
            )
            + box(
                "example",
                "Warm-up — two dashboards, one week",
                "<p>Monday: challenger AUROC 0.912 vs champion 0.900 on a locked eval → offline green. Wednesday 5% canary: "
                "click metric flat, complaint rate +15%, p99 +30ms → online red, rollback. Root causes to investigate: feature "
                "imputation differs serve-side, delayed labels make AUROC a poor live proxy, or the product cares about "
                "complaints more than ranking AUC. The SVG below is the habit: keep both dashboards.</p>",
            )
            + SVG_TWO_DASH
            + box(
                "def",
                "Glossary — champion / challenger",
                "<p><dfn>Champion</dfn>: current production model. <dfn>Challenger/candidate</dfn>: proposed replacement "
                "evaluated offline then online (canary/A/B).</p>",
            )
            + p(
                "<em>Why</em> teach this as its own hop: teams that only fund offline beauty contests ship skew with "
                "confidence. Online without offline gates ships vibes. Release design needs both calendars — train/eval "
                "versus watch-at-night — from the orient slide."
            )
            + box(
                "intuition",
                "Why disagreement is the lesson",
                "<p><em>Offline is necessary, not sufficient. Online proxies without delayed labels can also lie — design "
                "both rulers deliberately.</em></p>",
            )
            + box(
                "whatif",
                "What if labels arrive a week late?",
                "<p>Then pure online “quality” vanishes; use proxies, sampled audits, and human review. What if ε→0 on "
                "canary traffic for a rare slice? Online estimates are noise — stratify or extend duration. Corner: "
                "champion and challenger evaluated on different frozen sets — offline comparison is invalid before online "
                "even starts.</p>",
            ),
            sources=[HUYEN, ML_MON, RULES],
        ),
        slide(
            "Hop 1 — gates, drift, freshness",
            p(
                "I am learning release gates as booleans that fire before a canary burns error budget: challenger beats "
                "champion on the primary metric, slice floors hold, latency stays inside budget. Drift watches "
                "distributions; freshness tracks how stale features or model weights are when a request arrives."
            )
            + box(
                "example",
                "Numeric gate",
                "<p>Champion AUROC 0.900. Challenger 0.912. Slice “new users” recall 0.62 &lt; floor 0.70 → NO-SHIP despite "
                "global win. <em>Why:</em> the gate encodes product ethics and cohort constraints, not only aggregate ranking "
                "metrics. A global win can still be a product loss.</p>",
            )
            + box(
                "think",
                "Orient — what drift is not",
                "<p>Drift alerts mean “distributions moved — investigate,” not automatic rollback. Warm-up: fraud "
                "chargebacks land thirty days later; until then I need proxy metrics and sampled audits. Feature freshness "
                "SLO: if nightly batch features feed a checkout scorer pretending to be online, I violated freshness "
                "before any AUROC debate.</p>",
            )
            + box(
                "intuition",
                "Why slice floors precede canaries",
                "<p><em>Offline selection is not release.</em> I separate picking a candidate from exposing traffic. "
                "Slice floors catch the emotional whiplash case — offline celebration, online complaint spike — before "
                "five percent of users feel it.</p>",
            ),
            sources=[RULES, SRE_MLOPS, HUYEN],
        ),
        slide(
            "Numerical walkthrough — offline win, online loss",
            p(
                "Offline: challenger +1.2 pts AUROC. Canary 5%: click metric flat, complaint rate +15%, p99 +30ms. "
                "Decision: rollback; open skew + error-analysis tickets. Lesson: offline is necessary, not sufficient."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m rehearsing the emotional whiplash so we design for it instead of denying it.</em></p>",
            ),
            sources=[ML_MON, SRE_MON, RULES],
        ),
        slide(
            "Playground — simple release gate",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I am compiling product values into a boolean gate: primary metric delta, slice floor, latency floor. "
                "Notice the challenger’s higher AUROC still prints NO-SHIP — that is the point, not a bug in the snippet.</p>",
            )
            + box(
                "intuition",
                "Why a gate before the canary",
                "<p><em>Why:</em> offline gates with slices encode ethics/constraints before we burn error budget online. "
                "Running the printer makes “slice floors” feel real.</p>",
            )
            + """<pre class="playground">
champion = {"auroc": 0.900, "slice_recall": 0.74, "p99_ms": 50}
challenger = {"auroc": 0.912, "slice_recall": 0.62, "p99_ms": 55}
floors = {"slice_recall": 0.70, "p99_ms": 80}
delta_needed = 0.005

ok = (
    challenger["auroc"] >= champion["auroc"] + delta_needed
    and challenger["slice_recall"] >= floors["slice_recall"]
    and challenger["p99_ms"] <= floors["p99_ms"]
)
print("SHIP" if ok else "NO-SHIP")
print("reasons:")
if challenger["auroc"] < champion["auroc"] + delta_needed:
    print("- primary metric delta too small/negative")
if challenger["slice_recall"] < floors["slice_recall"]:
    print("- slice floor failed")
if challenger["p99_ms"] > floors["p99_ms"]:
    print("- latency floor failed")
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Raise <code>slice_recall</code> to 0.71 and re-run. What if the slice floor is deleted? Global wins can "
                "hide harm — that is the corner this gate exists to catch.</p>",
            ),
            sources=[RULES, HUYEN],
        ),
        slide(
            "Applications",
            p(
                "Ads, fraud, recommendations, LLM assist features — all need dual dashboards. Course: Lecture 2 eval/monitor "
                "bridge; SRE + ML monitoring docs as primary outside sources."
            )
            + box(
                "def",
                "How this showed up",
                "<p>SRE monitoring culture collided with ML quality metrics → hybrid dashboards and freshness SLOs.</p>",
            ),
            sources=[SRE_MON, ML_MON, L2, SRE_MLOPS],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if labels for online metrics arrive after 14 days? Need proxy metrics + delayed evaluation.</li>"
                "<li>What if drift alerts fire daily (alert fatigue)? Tune sensitivity; tie to decisions.</li>"
                "<li>What if ε→0 allowed latency and model dies? Golden signals catch it before quality metrics.</li>"
                "</ul>",
            ),
            sources=[SRE_MON, ML_MON, SCULLEY],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>Sketch two dashboards for ETA prediction with ≥4 signals each; mark which drive pages.</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>Challenger wins offline, loses canary on complaints. Outline error-analysis steps and one skew test.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Slice complaints; compare train/serve feature histograms; check guideline/version; rollback; ticket.</p>",
            ),
            sources=[ML_MON, HUYEN, L2],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>SRE monitoring chapter; ML crash-course monitoring; SRE↔MLOps freshness; next 05 deploy/canary/feedback.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Separate train / release gates / monitor; inherit golden signals; gate on slices; expect offline≠online.</p>",
            ),
            sources=[SRE_MON, ML_MON, RULES, L2],
        ),
        slide(
            "Micro-quiz — train/eval/monitor",
            micro_quiz_host(
                "Golden signals, slice-aware NO-SHIP gates, and training–serving skew — the bridge from Lecture 1 "
                "objectives to Lecture 2 continuous monitoring. Offline necessary, not sufficient.",
                "Can I list latency, traffic, errors, saturation without substituting precision-recall-F1? Can I "
                "explain why challenger area-under-curve can rise while new-user recall fails a floor? Can I separate "
                "skew from covariate drift in one sentence each?",
                "Warm-up: canary five percent flat on clicks but complaints plus fifteen percent — rollback and open "
                "skew tickets. Champion and challenger trained on different frozen snapshots — offline comparison "
                "invalid before online even starts.",
                "What breaks if drift pages fire daily with no runbook decision? Alert fatigue hides real skew when "
                "a broken pipeline silently zeros a feature column. Online business metrics move for reasons unrelated "
                "to the model — I need stratified duration, not superstition.",
                "Gate items want NO-SHIP when floors fail, not vibes. Golden-signal items are SRE classics — ML adds "
                "quality charts but does not replace the four. I draw the offline-to-canary arrow before clicking.",
            ),
            sources=[SRE_MON, ML_MON, RULES],
            quiz=[
                {
                    "q": "Which are the four golden signals?",
                    "choices": [
                        "Precision, recall, F1, AUROC",
                        "Latency, traffic, errors, saturation",
                        "CPU only",
                        "Drift, skew, bias, fairness only",
                    ],
                    "answer": "Latency, traffic, errors, saturation",
                    "why": "SRE classic; ML adds more but doesn’t replace them.",
                },
                {
                    "q": "Challenger AUROC 0.912 vs 0.900 but slice recall 0.62&lt;0.70. Gate result?",
                    "choices": ["SHIP", "NO-SHIP on slice floor", "Ignore slices", "Only check p99"],
                    "answer": "NO-SHIP on slice floor",
                    "why": "Global win can fail product floors.",
                },
                {
                    "q": "Training–serving skew means…",
                    "choices": [
                        "Train and serve disagree on features/code paths",
                        "Batch size differs",
                        "Optimizer differs",
                        "Users disagree in surveys only",
                    ],
                    "answer": "Train and serve disagree on features/code paths",
                    "why": "Parity failure mode.",
                },
                {
                    "q": "Freshness SLO for features primarily watches…",
                    "choices": [
                        "How old/stale inputs are vs allowed age",
                        "Font size on dashboards",
                        "Number of notebooks",
                        "Dropout rate",
                    ],
                    "answer": "How old/stale inputs are vs allowed age",
                    "why": "SRE↔MLOps freshness framing.",
                },
            ],
        ),
    ]
    return deck("04-train-eval-monitor", "04 · Training, evaluation & monitoring bridge", slides)
