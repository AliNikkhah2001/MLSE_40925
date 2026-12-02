"""Deep deck: 05-deploy-serve-feedback — Deployment, serving & feedback loops."""

from __future__ import annotations

from ._lib import (
    L1,
    L2,
    BRIEF,
    MLOPS,
    SCULLEY,
    SRE_CANARY,
    SRE_REL,
    SRE_SLO,
    HUYEN,
    box,
    deck,
    micro_quiz_host,
    p,
    slide,
)

SVG_CANARY = """
<figure class="media"><svg viewBox="0 0 720 230" width="100%" role="img">
  <rect x="40" y="70" width="280" height="100" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="180" y="110" text-anchor="middle" font-size="14" font-weight="700">Champion 95%</text>
  <text x="180" y="140" text-anchor="middle" font-size="12">stable traffic</text>
  <rect x="400" y="70" width="280" height="100" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="540" y="110" text-anchor="middle" font-size="14" font-weight="700">Canary 5%</text>
  <text x="540" y="140" text-anchor="middle" font-size="12">new model version</text>
  <text x="360" y="40" text-anchor="middle" font-size="14" font-weight="700">Canary release (SRE workbook sketch)</text>
  <text x="360" y="210" text-anchor="middle" font-size="12">Compare metrics → promote or rollback</text>
</svg>
<figcaption>Canary ≠ blue/green: canary is a small progressive risk slice.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — shipping is a controlled experiment",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Deploy isn’t “copy the checkpoint.” I need canaries, versions/rollback, serving modes, and how "
                "feedback loops can hide (Sculley).</p>",
            )
            + p(
                "Hop 0: <dfn>Deployment &amp; serving</dfn> means releasing model versions to users under risk controls "
                "(canary, rollback), choosing batch vs online serving, and managing the data that flows back into "
                "training. Capstone bridge for Lectures 1–2 systems arc."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> canaries; versioning/rollback; online feedback / data-engine loops.</li>"
                "<li><strong>Hop 2:</strong> error budgets; batch vs online serving; hidden feedback loops.</li></ul>",
            ),
            sources=[SRE_CANARY, SRE_REL, SCULLEY, L1],
        ),
        slide(
            "History — release engineering meets ML",
            p(
                "SRE books codified release engineering and canaries for services. ML added model artifacts, feature "
                "parity, and delayed quality metrics. Google’s brief guide to running ML in production and MLOps CD "
                "patterns spread the practice. Sculley warned that feedback loops make ML deployments uniquely sneaky."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Canaries aren’t ML fashion — they’re borrowed SRE risk control with ML-specific metrics.</em></p>",
            ),
            sources=[SRE_CANARY, SRE_REL, BRIEF, SCULLEY, MLOPS],
        ),
        slide(
            "Hop 2 — error budgets",
            p(
                "Hop 2: an <dfn>error budget</dfn> is the allowed unreliability derived from an SLO (e.g. 99.9% availability "
                "→ 0.1% budget). Canaries consume budget deliberately to learn; if budget is burned, freeze risky releases."
            )
            + box(
                "example",
                "Warm-up (SRE workbook spirit)",
                "<p>5% canary. If canary doubles error rate relative to baseline, budget burn accelerates ~ with canary "
                "fraction × excess errors. Kill switch beats “maybe it will improve after more traffic.”</p>",
            )
            + p(
                "You need error budgets so canary duration/size are engineering choices, not vibes."
            ),
            sources=[SRE_SLO, SRE_CANARY],
        ),
        slide(
            "Hop 2 — batch vs online serving + hidden loops",
            p(
                "<dfn>Batch serving</dfn>: score offline, write tables. <dfn>Online serving</dfn>: score on request. "
                "Sculley <dfn>hidden feedback loops</dfn>: model outputs influence future inputs/labels (recommendations "
                "shape clicks that retrain ranking)."
            )
            + box(
                "whatif",
                "What if the loop is invisible?",
                "<p>Two models feed each other via user state — changes look like “data drift” but are coupled controllers.</p>",
            ),
            sources=[SCULLEY, BRIEF, HUYEN, L1],
        ),
        slide(
            "Hop 1 — canary releases",
            p(
                "Ask/orient: shipping a new model file to 100% traffic is a faith-based ritual. A <dfn>canary release</dfn> "
                "sends a small traffic fraction to the new version, compares golden signals plus ML quality proxies, then "
                "promotes or rolls back. Hop 1 is learning the SRE workbook questions — population, duration, metrics — "
                "applied to ML where labels may be delayed."
            )
            + box(
                "example",
                "Warm-up — 95/5 for two hours",
                "<p>Baseline error 2.0%. Canary at 5% traffic, 100 QPS, 2 hours → about 36 000 canary requests. Suppose "
                "canary error 2.8% and complaints +10% while latency OK. Kill rule example: rollback if errors &gt; 1.2× "
                "baseline or complaints exceed budget burn. Promote only if metrics stay inside thresholds for the planned "
                "duration — not because offline AUROC looked nicer yesterday.</p>",
            )
            + SVG_CANARY
            + box(
                "def",
                "Glossary — blue/green vs canary",
                "<p><dfn>Blue/green</dfn>: two full environments, switch traffic. <dfn>Canary</dfn>: progressive partial "
                "exposure. Different blast-radius curves.</p>",
            )
            + p(
                "<em>Why</em> canaries for ML: weight files interact with feature configs, caches, and user behavior; blast "
                "radius should be intentional. Fractions and durations should fall out of error budgets and metric variance, "
                "not optimism. Rollback must rewind matching feature config or I invent skew by hand."
            )
            + box(
                "intuition",
                "Why 5% is not a superstition",
                "<p><em>5% without duration, metrics, and kill rules is cosplay. The hop is the observation design.</em></p>",
            )
            + box(
                "whatif",
                "What if the harmed slice is 0.5% of traffic?",
                "<p>A short 5% canary may never see it — stratify, extend duration, or use targeted cohorts. What if business "
                "demands same-day 100%? Name the risk and prepare faster rollback; still not a silent file copy. Corner: "
                "canary green on averages while a hidden feedback loop slowly poisons next week’s training distribution.</p>",
            ),
            sources=[SRE_CANARY, SRE_REL, MLOPS],
        ),
        slide(
            "Hop 1 — versioning, rollback, feedback engines",
            p(
                "Version models immutably (registry IDs). Rollback = point traffic to last known good + matching feature "
                "config. <dfn>Feedback / data engine</dfn>: capture outcomes (clicks, corrections) into labeling/training "
                "queues — intentionally, with privacy controls."
            )
            + box(
                "example",
                "Numeric",
                "<p>Canary 5% for 2 hours at 100 QPS → 36 000 canary requests. Enough to estimate a 1% error-rate delta "
                "roughly; rare slices may still be undersampled — design duration per metric variance.</p>",
            ),
            sources=[MLOPS, BRIEF, HUYEN, SRE_CANARY],
        ),
        slide(
            "Numerical canary decision",
            p(
                "Baseline error 2.0%. Canary error 2.8% over 36k requests. Relative 1.4×. Latency OK. Product also tracks "
                "complaint rate +10% on canary users. Decision: rollback; file skew + policy tickets. Even if offline "
                "gates passed (04), serving reality wins."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m coupling error-budget thinking to an actual go/no-go.</em></p>",
            ),
            sources=[SRE_CANARY, SRE_SLO, BRIEF],
        ),
        slide(
            "Playground — canary burn sketch",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I am coupling a crude kill rule to canary versus baseline error rates. This is not the SRE workbook’s "
                "full budget math — it is practice for thresholded action: CONTINUE vs ROLLBACK when I edit the numbers.</p>",
            )
            + box(
                "intuition",
                "Why a burn sketch",
                "<p><em>Why:</em> error-budget talk stays abstract until I see a printout that says ROLLBACK. Edit "
                "<code>canary_err</code> and feel the decision flip.</p>",
            )
            + """<pre class="playground">
baseline_err = 0.020
canary_err = 0.028
canary_frac = 0.05
# Toy: excess errors attributed to canary mix
excess = max(0.0, canary_err - baseline_err)
# Rough relative burn factor vs baseline-only world
burn_factor = 1 + canary_frac * (canary_err / baseline_err - 1)
print(f"excess err rate on canary pop: {excess:.3f}")
print(f"toy burn_factor vs baseline: {burn_factor:.3f}")
print("action:", "ROLLBACK" if canary_err > 1.2 * baseline_err else "CONTINUE")
# Edit canary_err to 0.021 and re-run
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Set <code>canary_err = 0.021</code> — is CONTINUE correct or just noise? Real designs need duration and "
                "variance, not only a 1.2× superstition.</p>",
            ),
            sources=[SRE_CANARY, SRE_SLO],
        ),
        slide(
            "Applications + cloud vs edge",
            p(
                "Cloud online scoring, batch churn tables, on-device edge models (latency/privacy). Same canary/rollback "
                "ideas; edge adds staged app releases. Course lectures nod at serving modes; industry: ads, fraud, mobile "
                "ML kits."
            )
            + box(
                "def",
                "How this showed up",
                "<p>Release engineering + ML artifact versioning + Sculley loops → modern “deploy ML” checklists.</p>",
            ),
            sources=[BRIEF, MLOPS, L1, L2, SCULLEY],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if canary users aren’t random (only internal dogs)? Metrics lie — sampling bias.</li>"
                "<li>What if rollback leaves feature config on vNext? Partial rollback = skew.</li>"
                "<li>What if feedback loop rewards clickbait? Optimize long-term metrics / constraints.</li>"
                "<li>Edge: what if users offline for days? Staged compatibility matters.</li>"
                "</ul>",
            ),
            sources=[SRE_CANARY, SCULLEY, BRIEF],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>Write a canary plan: %, duration, metrics, rollback owner, and one hidden-loop check.</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>Contrast blue/green vs canary for a recommender. Include feedback-loop risk.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Canary limits blast radius &amp; learns online; blue/green switches fast but risks all-or-nothing; "
                "both need loop monitoring on item consumption.</p>",
            ),
            sources=[SRE_CANARY, SCULLEY, MLOPS],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>SRE canary workbook; release engineering; Sculley feedback loops; Brief Guide; MLOps CD.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Deploy with versions, canaries, error budgets, and rollback; choose serving mode deliberately; hunt "
                "hidden feedback loops.</p>",
            ),
            sources=[SRE_CANARY, SRE_REL, SCULLEY, BRIEF, MLOPS],
        ),
        slide(
            "Micro-quiz — deploy/serve/feedback",
            micro_quiz_host(
                "Canaries and error budgets, Sculley hidden feedback loops, and whether batch or online serving matches "
                "feature freshness — module 05 closes the life cycle into module 03’s data engine.",
                "Can I define a canary as a small traffic fraction limiting blast radius? Can I paraphrase hidden "
                "feedback loops — model outputs change future inputs or labels — without confusing them with Git merge "
                "pain? Can I argue which ETA features must be online?",
                "Warm-up: nightly churn scores in a table versus checkout fraud scoring in milliseconds. Versioned "
                "model weights without versioned feature schemas make canaries compare skewed apples. Tesla-style data "
                "engine: production mistakes become relabel candidates — without that, monitoring only pages.",
                "What breaks if user-feedback sampling oversamples viral edge cases? The model drifts toward niches "
                "while average dashboards look stable. Edge devices stuck on old weights for weeks need degradation "
                "paths, not denial.",
                "Serving-mode answers must mention freshness, not only throughput. Loop answers should close into "
                "labeling or guideline work. If an option deletes monitoring to “simplify deploy,” it is almost surely bait.",
            ),
            sources=[SRE_CANARY, SCULLEY, SRE_SLO],
            quiz=[
                {
                    "q": "A canary release primarily…",
                    "choices": [
                        "Trains a smaller model",
                        "Exposes a new version to a small traffic fraction to limit blast radius",
                        "Deletes monitoring",
                        "Replaces SLOs with AUROC",
                    ],
                    "answer": "Exposes a new version to a small traffic fraction to limit blast radius",
                    "why": "SRE canary definition.",
                },
                {
                    "q": "Hidden feedback loop risk (Sculley) means…",
                    "choices": [
                        "GPUs overheat",
                        "Model outputs change future inputs/labels, coupling systems in hard-to-see ways",
                        "Git merge conflicts",
                        "Batch jobs finish early",
                    ],
                    "answer": "Model outputs change future inputs/labels, coupling systems in hard-to-see ways",
                    "why": "Classic ML-specific debt/risk.",
                },
                {
                    "q": "Baseline err 2.0%, canary 2.8%. With a 1.2× kill rule, action is…",
                    "choices": ["CONTINUE", "ROLLBACK", "Ignore", "Train longer only"],
                    "answer": "ROLLBACK",
                    "why": "2.8 &gt; 1.2×2.0 = 2.4 → kill.",
                },
                {
                    "q": "Error budget is mainly derived from…",
                    "choices": [
                        "An SLO’s allowed unreliability",
                        "The number of notebooks",
                        "Dropout",
                        "Canary fraction alone without SLO",
                    ],
                    "answer": "An SLO’s allowed unreliability",
                    "why": "SRE: budgets come from SLOs.",
                },
            ],
        ),
    ]
    return deck("05-deploy-serve-feedback", "05 · Deployment, serving & feedback loops", slides)
