"""Deep deck: 02a-iterative-lifecycle — Iterative life cycle & CRISP-ML(Q)."""

from __future__ import annotations

from ._lib import L2, CRISP, MLOPS, HUYEN, RULES, box, deck, micro_quiz_host, p, slide

SVG_LOOP = """
<figure class="media"><svg viewBox="0 0 720 260" width="100%" role="img">
  <circle cx="360" cy="130" r="90" fill="none" stroke="#3a5f7a" stroke-width="3"/>
  <text x="360" y="50" text-anchor="middle" font-size="13">Business / scope</text>
  <text x="520" y="100" text-anchor="middle" font-size="13">Data</text>
  <text x="520" y="170" text-anchor="middle" font-size="13">Model</text>
  <text x="360" y="230" text-anchor="middle" font-size="13">Evaluate</text>
  <text x="200" y="170" text-anchor="middle" font-size="13">Deploy</text>
  <text x="200" y="100" text-anchor="middle" font-size="13">Monitor / QA</text>
  <text x="360" y="135" text-anchor="middle" font-size="14" font-weight="700">iterate</text>
</svg>
<figcaption>CRISP-ML(Q)-style loop: quality gates sit on the arrows, not only at the end.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — why is “train again” the process?",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Lecture 2 says ML development is iterative. I want more than a slogan: which phases exist, what a "
                "<em>quality gate</em> is, and why CRISP-ML(Q) added the Q.</p>",
            )
            + p(
                "Hop 0: an <dfn>ML life cycle</dfn> is a repeating sequence of scoping, data work, modeling, evaluation, "
                "deployment, and monitoring with explicit return edges. You need this map before MLOps tooling (02c) or you "
                "will automate chaos."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> iterative train→evaluate→deploy; quality gates; CRISP-ML(Q) phases.</li>"
                "<li><strong>Hop 2:</strong> why retrain is normal; stakeholder requirements; risk/quality documentation.</li></ul>",
            ),
            sources=[L2, CRISP, HUYEN],
        ),
        slide(
            "History — CRISP-DM to CRISP-ML(Q)",
            p(
                "CRISP-DM (late 1990s) gave data mining a common language: business understanding → data → modeling → "
                "evaluation → deployment. ML production added continuous monitoring, model risk, and automated retraining. "
                "CRISP-ML(Q) (documented at ml-ops.org) keeps the spirit and stresses <strong>quality assurance</strong> "
                "across phases — the (Q)."
            )
            + box(
                "def",
                "Glossary — quality gate",
                "<p>A <dfn>quality gate</dfn> is a pass/fail check that must succeed before the next phase — e.g. schema "
                "validation before training, offline metric thresholds before canary, freshness SLO before calling the "
                "system healthy.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m grounding “lifecycle” in a named process model so phase names stop being slide decoration.</em></p>",
            ),
            sources=[CRISP, L2, MLOPS],
        ),
        slide(
            "Hop 2 — stakeholder requirements & risk docs",
            p(
                "Hop 2: before data munging, write who cares and what failure costs. A <dfn>stakeholder requirement</dfn> "
                "might be “reduce chargebacks 15% without increasing support tickets &gt;5%.” A <dfn>risk/quality document</dfn> "
                "records known failure modes, evaluation slices, and rollback criteria — living notes, not a binder for auditors only."
            )
            + box(
                "example",
                "Warm-up",
                "<p>Ad-click model. Marketing wants CTR. Finance wants incremental revenue after position bias. Without a "
                "requirements doc, the team “wins” CTR and loses money — then “iterates” blindly.</p>",
            )
            + p(
                "You need this hop because empty CRISP boxes start with empty “business understanding.”"
            ),
            sources=[CRISP, HUYEN, RULES],
        ),
        slide(
            "Hop 2 — why “train again” is not shame",
            p(
                "Statistical systems track a moving world. Retraining is the control action when monitoring says the "
                "controller (model) is out of date — analogous to recalibrating a sensor."
            )
            + box(
                "example",
                "Numeric cadence",
                "<p>Weekly retrain on 7 days of labels. Label delay = 3 days → the model always misses the newest 3 days. "
                "If attack patterns shift inside those 3 days, cadence design — not learning-rate — is the bug.</p>",
            )
            + box(
                "whatif",
                "What if we never retrain?",
                "<p>Then we chose a frozen system. That can be correct for regulated models — but then monitoring must "
                "detect when frozen is no longer safe.</p>",
            ),
            sources=[L2, MLOPS, HUYEN],
        ),
        slide(
            "Hop 1 — the iterative loop with gates",
            p(
                "Ask/orient: “iterate” is not a poster — it is a control loop where each arrow can refuse to advance. Hop 1 "
                "is learning to place <dfn>quality gates</dfn> on those arrows so the life cycle cannot silently optimize a "
                "ghost objective."
            )
            + box(
                "example",
                "Warm-up — five gates on a napkin",
                "<p>Data → Model: schema + feature tests (null rates, range checks). Model → Evaluate: holdout AUROC plus "
                "slice floors. Evaluate → Deploy: written approval + canary plan with kill rule. Deploy → Monitor: dashboards "
                "and pages actually owned. Monitor → Data/Model: error-analysis tickets that change guidelines, joins, or "
                "weights. Toy numbers: label_coverage 0.92 fails the data gate even if AUROC would have been 0.90.</p>",
            )
            + SVG_LOOP
            + p(
                "I walk the SVG clockwise and ask, for each arrow: what boolean must be true, who owns it, and where we return "
                "on failure. <em>Why</em> gates: without them, “agile ML” means changing prompts, metrics, or labels without "
                "updating the risk doc — silent iteration. CRISP-ML(Q)’s Q is paperwork glued to the same loop as modeling."
            )
            + box(
                "intuition",
                "Why gates engineer the loop",
                "<p><em>Gates turn a vague loop into an engineered process — adjectives like “high quality” cannot page anyone.</em></p>",
            )
            + box(
                "whatif",
                "What if a gate is only global AUROC?",
                "<p>Then a safety slice can collapse while we celebrate. What if monitor has charts but no ticket ritual? The "
                "loop opens and never closes. What if ε→0 label delay? Online quality arrives too late — design proxies and "
                "human review, or the deploy→monitor arrow lies. Corner: regulated freeze still needs monitor→human gates.</p>",
            ),
            sources=[CRISP, L2, MLOPS],
        ),
        slide(
            "Hop 1 — CRISP-ML(Q) phases in practice",
            p(
                "Sketch mapping to Lecture 2: scope &amp; success metrics; data collection/labeling; feature &amp; dataset "
                "versioning; training experiments; evaluation &amp; model selection; deployment; monitoring &amp; QA; "
                "back to scope when metrics change."
            )
            + box(
                "def",
                "Glossary — continuous training (CT)",
                "<p><dfn>Continuous training</dfn> (Google MLOps language) automates retraining/triggering when data or "
                "performance criteria say so — beyond one-off CI for code.</p>",
            )
            + p(
                "Maturity levels in Google’s MLOps article: from manual training to automated CT/CD. Lifecycle thinking "
                "comes before picking a level."
            ),
            sources=[CRISP, MLOPS, L2],
        ),
        slide(
            "Ad-click swimlane story (numerical)",
            p(
                "Day 0: ship model v3. Day 3: CTR flat but revenue down 4%. Day 4: error analysis finds a new UI widget "
                "shifted features. Day 5: relabel 2k examples; retrain v4; offline gate passes; 5% canary. Day 6: canary "
                "OK → full rollout. Day 10: monitor still watches slice “new-widget users.”"
            )
            + box(
                "example",
                "Counts",
                "<p>2k relabels × $0.40 = $800 label cost; engineer-days ≈ 3; prevented continued 4% revenue bleed on a "
                "$100k/day channel → ~$4k/day. Process ROI is obvious once you write the loop times.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m making iteration concrete with calendar + money so “agile ML” isn’t vibes.</em></p>",
            ),
            sources=[L2, HUYEN, RULES],
        ),
        slide(
            "Playground — simulate gate failures",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>This snippet is a tiny state machine for lifecycle gates. I am practicing <em>where the loop refuses to "
                "advance</em>, not fitting a model. Start with failing <code>label_coverage</code>; then fix data and move the "
                "failure to canary.</p>",
            )
            + box(
                "intuition",
                "Why simulate failures",
                "<p><em>Why:</em> reading “put gates on arrows” is cheap; feeling the FAIL line print is what makes predicates "
                "stick when I write a real CI check later.</p>",
            )
            + """<pre class="playground">
phases = ["scope", "data", "train", "evaluate", "deploy", "monitor"]
gates = {
    "data": lambda s: s["schema_ok"] and s["label_coverage"] >= 0.95,
    "evaluate": lambda s: s["auroc"] >= 0.85 and s["slice_min_recall"] >= 0.7,
    "deploy": lambda s: s["canary_error_rate"] <= 1.1 * s["baseline_error_rate"],
}
state = {
    "schema_ok": True,
    "label_coverage": 0.92,  # FAIL data gate
    "auroc": 0.90,
    "slice_min_recall": 0.75,
    "canary_error_rate": 0.04,
    "baseline_error_rate": 0.035,
}
for g, fn in gates.items():
    ok = fn(state)
    print(f"gate:{g} -> {'PASS' if ok else 'FAIL — iterate before advancing'}")
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Raise <code>label_coverage</code> to 0.96 and worsen <code>canary_error_rate</code> — watch the failure "
                "move. What if evaluate’s slice floor is removed? Global AUROC can hide harm.</p>",
            ),
            sources=[CRISP, MLOPS],
        ),
        slide(
            "Applications + lecture bridge",
            p(
                "Lecture 2 centers this loop. Google MLOps CD/CT doc operationalizes it. Huyen’s lifecycle chapters match. "
                "Applications: fraud, ads, recommendations, moderation — all live in monitor→iterate mode."
            )
            + box(
                "def",
                "How this showed up",
                "<p>Process models migrated from data mining (CRISP-DM) into MLOps maturity models once teams needed "
                "shared vocabulary across DS and engineering.</p>",
            ),
            sources=[L2, CRISP, MLOPS, HUYEN],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if every gate is manual email approval? Iteration latency dominates model quality.</li>"
                "<li>What if CT retrains on poisoned labels overnight? Automation amplifies data bugs.</li>"
                "<li>What if scope changes weekly with no doc updates? Phases desynchronize from goals.</li>"
                "<li>Discrete vs continuous delivery: batch weekly vs streaming features change gate design.</li>"
                "</ul>",
            ),
            sources=[MLOPS, CRISP, RULES],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>Draw the loop for ETA prediction. Put one quality gate on each arrow. Mark which gate is currently "
                "missing in a typical student project.</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>Explain how CRISP-ML(Q)’s quality emphasis changes a team that only tracks training loss. Give two "
                "concrete gates.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Add schema/label coverage gate pre-train; add slice-metric + canary gate pre-full-deploy. Loss alone "
                "ignores data and production risk.</p>",
            ),
            sources=[CRISP, L2],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>ml-ops.org CRISP-ML(Q); Google MLOps CD/CT; Lecture 2 PDF; next 02b data-centric iteration inside the data phase.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Lifecycle = intentional iteration with quality gates; retrain is normal; document stakeholders/risks "
                "or the loop optimizes the wrong thing.</p>",
            ),
            sources=[L2, CRISP, MLOPS],
        ),
        slide(
            "Micro-quiz — lifecycle",
            micro_quiz_host(
                "Three-plus checks on CRISP-ML(Q) phases, boolean gates, and continuous training vocabulary from "
                "Lecture 2’s ad-click loop. Retrain is one edge, not the whole diagram.",
                "Can I walk the ad-click story edges — bad labels, imbalance, stale test set, metric change — and "
                "say which hub each returns to (scoping, data, modeling, deployment)? Can I state what the Q adds "
                "beyond classic CRISP-DM without saying “quality” as a empty word?",
                "Warm-up: impressions metric until revenue falls, then switch to click-through and return to step "
                "one. Gates sound like predicates: schema_ok, label_coverage above threshold, slice floor — not "
                "“high quality data.”",
                "What breaks if ninety-eight percent accuracy on show-don’t-show with endless negatives ships while "
                "revenue bleeds? The loop never revisited scoping — offline ruler mismatched online utility. Quarterly "
                "deploy freeze without a data path still blocks the iterate story.",
                "Phase questions: name the hub you return to before clicking. Any answer that treats one training run "
                "as the entire product lifecycle should feel wrong in my gut.",
            ),
            sources=[CRISP, MLOPS, L2],
            quiz=[
                {
                    "q": "What does the (Q) in CRISP-ML(Q) emphasize beyond classic CRISP-DM?",
                    "choices": [
                        "Quantization-only workflows",
                        "Quality assurance / gates across ML phases",
                        "Quantum ML",
                        "Quick-and-dirty prototypes with no docs",
                    ],
                    "answer": "Quality assurance / gates across ML phases",
                    "why": "CRISP-ML(Q) foregrounds quality management in the ML process model.",
                },
                {
                    "q": "Label delay is 3 days and you retrain weekly. What’s the systems issue?",
                    "choices": [
                        "SGD is biased",
                        "Cadence/freshness design: newest patterns may be invisible to training",
                        "AUROC cannot be computed weekly",
                        "CRISP forbids weekly cadence",
                    ],
                    "answer": "Cadence/freshness design: newest patterns may be invisible to training",
                    "why": "Process timing, not optimizer choice, dominates.",
                },
                {
                    "q": "Continuous training (CT) differs from ordinary code CI because it…",
                    "choices": [
                        "Only lints Python",
                        "Automates model retraining/triggers from data or performance signals",
                        "Deletes monitoring",
                        "Requires GPUs by definition",
                    ],
                    "answer": "Automates model retraining/triggers from data or performance signals",
                    "why": "Google MLOps: CT extends CD ideas to models/data.",
                },
                {
                    "q": "A quality gate that blocks deploy when canary error &gt; 1.1× baseline is mainly protecting…",
                    "choices": [
                        "Notebook aesthetics",
                        "Production users from a regressing candidate",
                        "The mathematical uniqueness of the optimum",
                        "License headers",
                    ],
                    "answer": "Production users from a regressing candidate",
                    "why": "Gates encode risk controls on lifecycle arrows.",
                },
            ],
        ),
    ]
    # ensure ≥12 slides - we have 14
    return deck("02a-iterative-lifecycle", "02a · Iterative life cycle & CRISP-ML(Q)", slides)
