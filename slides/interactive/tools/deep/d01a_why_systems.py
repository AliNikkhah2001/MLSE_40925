"""Deep deck: 01a-why-systems — Why ML systems?"""

from __future__ import annotations

from ._lib import L1, ML_MON, RULES, SCULLEY, HUYEN, box, deck, micro_quiz_host, p, slide


SVG_NOTEBOOK_VS_PROD = """
<figure class="media" aria-label="Notebook vs production checklist">
<svg viewBox="0 0 720 280" width="100%" role="img">
  <rect x="20" y="40" width="300" height="200" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="170" y="70" text-anchor="middle" font-size="16" font-weight="700" fill="#1c3a52">Notebook fantasy</text>
  <text x="40" y="105" font-size="13" fill="#1c3a52">1. load CSV</text>
  <text x="40" y="130" font-size="13" fill="#1c3a52">2. fit model</text>
  <text x="40" y="155" font-size="13" fill="#1c3a52">3. print accuracy</text>
  <text x="40" y="180" font-size="13" fill="#1c3a52">4. celebrate</text>
  <text x="40" y="210" font-size="12" fill="#6b4a2a">missing: owners, SLOs, labels…</text>
  <rect x="400" y="40" width="300" height="200" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="550" y="70" text-anchor="middle" font-size="16" font-weight="700" fill="#5a2e12">Production reality</text>
  <text x="420" y="100" font-size="12" fill="#5a2e12">data contracts · feature store</text>
  <text x="420" y="122" font-size="12" fill="#5a2e12">training–serving parity</text>
  <text x="420" y="144" font-size="12" fill="#5a2e12">monitoring · on-call</text>
  <text x="420" y="166" font-size="12" fill="#5a2e12">rollback · privacy · cost</text>
  <text x="420" y="188" font-size="12" fill="#5a2e12">stakeholder metrics</text>
  <text x="420" y="210" font-size="12" fill="#5a2e12">relabel → retrain loop</text>
  <path d="M330 140 L390 140" stroke="#444" stroke-width="2" marker-end="url(#arrow)"/>
  <defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
    <path d="M0,0 L6,3 L0,6 Z" fill="#444"/></marker></defs>
</svg>
<figcaption>Sculley-style contrast: the model file is a tiny box inside a much larger socio-technical system.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — why “systems,” not another classifier?",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Lecture 1 flashes recommendations, fraud checks, ETAs, and self-driving demos — then quietly says most ML projects never ship. "
                "I am not looking for a better loss function today. I want a story for <em>where time and failure actually go</em> once the notebook "
                "accuracy looks fine.</p>",
            )
            + p(
                "Core idea (hop 0): an <dfn>ML system</dfn> is the whole path from raw events and human labels through features, training, "
                "evaluation, serving, monitoring, and the people who own each piece — not just the <code>.pt</code> / <code>.pkl</code> file. "
                "You need this framing because every later deck (design, lifecycle, labeling, deploy) assumes you stopped treating the model "
                "as the product."
            )
            + box(
                "prereq",
                "Two-hop map for this module",
                "<ul><li><strong>Hop 1:</strong> model code is a small fraction; data/feature/monitoring/serving debt; maintainability over time.</li>"
                "<li><strong>Hop 2:</strong> technical debt as metaphor; training–serving skew preview; stakeholders beyond the notebook.</li></ul>",
            ),
            sources=[L1, SCULLEY, HUYEN],
        ),
        slide(
            "History — Sculley 2015 and the “tiny ML box”",
            p(
                "In 2015, Sculley and coauthors at Google published <em>Hidden Technical Debt in Machine Learning Systems</em> (NeurIPS). "
                "The memorable figure is almost rude: a huge constellation of data collection, verification, feature extraction, "
                "configuration, monitoring, serving infrastructure, and resource management — with a tiny box in the middle labeled "
                "<strong>ML code</strong>."
            )
            + box(
                "def",
                "Glossary — technical debt",
                "<p><dfn>Technical debt</dfn> is the cost of shortcuts that make tomorrow’s change harder: duplicated logic, undeclared "
                "dependencies, config sprawl. In ML the debt compounds because data and models change even when you “freeze” the code.</p>",
            )
            + p(
                "Chip Huyen’s <em>Designing Machine Learning Systems</em> later popularizes the same industrial lesson for students: "
                "reliability, scalability, and maintainability beat a one-shot SOTA table. Google’s <em>Rules of ML</em> Rule #4 says keep "
                "the first model simple and focus on infrastructure — same lineage."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m locating the idea historically so “systems design” stops sounding like HR fluff and starts sounding like a "
                "specific paper + engineering culture.</em></p>",
            ),
            sources=[SCULLEY, HUYEN, RULES, L1],
        ),
        slide(
            "Hop 2 — what “technical debt” buys us as a metaphor",
            p(
                "Before I can say “ML systems have debt,” I need the hop-2 idea of ordinary software debt. Suppose two services share a "
                "hand-copied threshold <code>0.73</code>. Shipping is fast today. Next quarter product changes the threshold in one place "
                "only; the other service silently drifts. That unpaid cleanup is debt interest."
            )
            + box(
                "example",
                "Warm-up numbers",
                "<p>Lab ships 1 model/week with copy-paste feature code. Each copy takes 30 minutes to keep in sync when a column renames. "
                "After 12 weeks there are 12 copies → about <strong>6 engineer-hours</strong> of rename toil per rename event, not counting "
                "the outages when one copy is missed.</p>",
            )
            + p(
                "Sculley maps ML-specific debt flavors: <dfn>glue code</dfn> (pipelines wrapping a small model), <dfn>pipeline jungles</dfn>, "
                "<dfn>dead experimental codepaths</dfn>, and <dfn>undeclared consumers</dfn> of a feature. You need this hop because later "
                "when we say “maintainability,” we mean reducing those interest payments — not polishing docstring tone."
            )
            + box(
                "whatif",
                "Corner / what if",
                "<p>What if the team “has no debt” because everything is one giant notebook? Then the debt is <em>invisible</em> until the "
                "author leaves — ownership debt.</p>",
            ),
            sources=[SCULLEY, HUYEN],
        ),
        slide(
            "Warm-up — 85% never ship, as a count",
            box(
                "example",
                "Warm-up",
                "<p>Lecture 1 cites a rough industry line: about <strong>85%</strong> of ML projects never reach production. Take a lab "
                "that trains <strong>20</strong> models this year. Then \\(0.15 \\times 20 = 3\\) might ship. Seventeen are not "
                "“bad SGD” stories — something else blocked them.</p>",
            )
            + p(
                "I force the statistic into a count so it stops being a vibe. For each of those seventeen, I ask: was it labels, a missing "
                "data contract, latency SLOs, privacy review, metric disagreement, or “nobody owned serving”? That list is the systems "
                "agenda."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>If I only optimize validation accuracy, I am optimizing a quantity that may be orthogonal to the blockers that "
                "killed the other seventeen.</em></p>",
            )
            + p(
                "Application outside class: pitch decks that claim “we’ll just train a model” without naming owners for data quality and "
                "monitoring are predicting themselves into the 85% bin."
            ),
            sources=[L1, RULES],
        ),
        slide(
            "Hop 1 — the tiny black box of ML code",
            p(
                "Hop 1 claim: the trainable model file is a <em>small fraction</em> of the production surface area. Around it sit feature "
                "join jobs, label stores, training launchers, offline eval suites, canary configs, dashboards, and on-call runbooks."
            )
            + SVG_NOTEBOOK_VS_PROD
            + box(
                "def",
                "Glossary — glue code",
                "<p><dfn>Glue code</dfn> is the adapter layer that shoves data into a general-purpose package and shoves predictions out. "
                "Sculley warns it can dominate the repo until the “ML” is a thin wrapper.</p>",
            )
            + p(
                "Lecture 1 even nods that many production failures live in non-ML components. Budget calendar time the way the diagram "
                "looks, not the way a Kaggle leaderboard looks."
            ),
            sources=[L1, SCULLEY],
        ),
        slide(
            "Hop 1 — data, features, monitoring, serving debt",
            p(
                "Four debt buckets I keep on a sticky note:"
            )
            + "<ol>"
            + "<li><strong>Data debt:</strong> schemas change; joins go silent-null; yesterday’s fraud labels are incomplete.</li>"
            + "<li><strong>Feature debt:</strong> training uses a slow join that serving approximates → <dfn>training–serving skew</dfn> "
            "(preview of hop 2): train-time features disagree with serve-time features.</li>"
            + "<li><strong>Monitoring debt:</strong> no alert on prediction volume collapse; you learn from Twitter.</li>"
            + "<li><strong>Serving debt:</strong> a batch job “deploy” that nobody can roll back at 2am.</li>"
            + "</ol>"
            + box(
                "example",
                "Numeric skew toy",
                "<p>Train fills missing <code>age</code> with mean 40. Serve drops missing as 0. On a slice with 20% missing ages, "
                "served inputs are systematically younger → accuracy on that slice can crater while global accuracy barely moves.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Each bucket invents failure modes that never show up in <code>model.fit</code> logs.</em></p>",
            ),
            sources=[SCULLEY, ML_MON, HUYEN],
        ),
        slide(
            "Hop 2 — stakeholders beyond the notebook",
            p(
                "Hop 2: systems fail socially as often as mathematically. A model has <dfn>stakeholders</dfn> — product managers owning "
                "a business metric, compliance reviewing features, ops owning latency SLOs, annotators living inside labeling guidelines, "
                "and users who experience false positives as real harm."
            )
            + box(
                "example",
                "Warm-up stakeholder map",
                "<p>Fraud model. Data scientist wants recall. Risk wants precision (fewer angry customers). Platform wants p99 latency "
                "&lt; 80ms. Compliance forbids a nationality feature. If I only report AUROC, I have not talked to three of four stakeholders.</p>",
            )
            + p(
                "Google Rules of ML push measuring what matters before chasing fancy models. Huyen frames design around business objectives "
                "and constraints, not architecture fashion. You need this hop because “why systems” is partly “why meetings.”"
            )
            + box(
                "whatif",
                "What if leadership celebrates staging accuracy?",
                "<p>Then the org metric is wrong: celebrating a model that never leaves staging trains the team to ignore compliance and "
                "serving ownership.</p>",
            ),
            sources=[RULES, HUYEN, L1],
        ),
        slide(
            "Fantasy pipeline vs the long reality list",
            p(
                "<strong>Fantasy:</strong> collect data → train → deploy → done. <strong>Reality (Lecture 1 montage):</strong> wrong labels "
                "→ relabel; one class fails → collect more; model stale on yesterday’s traffic; deploy; 2am bias complaint → revert; "
                "revenue falls → change metric → start over."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Each “train again” is not personal failure — it’s the default control loop when data and stakeholders move.</em></p>",
            )
            + p(
                "This list is why later decks obsess over lifecycle (02a), data-centric iteration (02b), and feedback loops (05). The "
                "“systems” course is really a course about that loop’s machinery."
            )
            + box(
                "practice",
                "Practice",
                "<p>Rewrite the fantasy pipeline with at least six boxes, including one explicit “who gets paged?” box and one "
                "“who can change the label guideline?” box.</p>",
            ),
            sources=[L1, SCULLEY],
        ),
        slide(
            "Applications — course + outside",
            p(
                "In MLSE, this framing is the entrance ticket to Lecture 2’s life cycle and every “inferred systems foundation” deck. "
                "Outside: ad ranking, content moderation, medical imaging triage, logistics ETAs — each has the tiny-model / huge-glue "
                "shape."
            )
            + box(
                "def",
                "How the idea showed up",
                "<p>Academic ML papers optimized leaderboards; production orgs accumulated Sculley-style debt; textbooks (Huyen) and "
                "company guides (Rules of ML) translated the postmortem language back into curricula.</p>",
            )
            + p(
                "When you read a paper that only reports a test-set number, ask the systems questions: Who labels? How is serve-time "
                "feature parity tested? What is monitored after launch? That habit is the application of 01a."
            ),
            sources=[HUYEN, RULES, L1],
        ),
        slide(
            "Playground — count the non-ML surface area",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I am counting non-ML blockers on a shipping checklist, not training a classifier. The snippet scores "
                "whether data/serving/monitoring owners exist beside a model metric. Edit the booleans — a perfect AUROC "
                "should still fail ship when systems gaps remain.</p>",
            )
            + box(
                "intuition",
                "Why a checklist playground",
                "<p><em>Why:</em> 01a’s claim that the model is a tiny box becomes concrete when <code>SHIP?</code> prints "
                "<code>no</code> despite <code>auroc_ok: True</code>.</p>",
            )
            + """<pre class="playground">
# Toy shipping gate: model quality is necessary, not sufficient.
checklist = {
    "auroc_ok": True,          # offline metric looks fine
    "label_guideline_versioned": False,
    "train_serve_parity_tested": False,
    "latency_slo_defined": True,
    "oncall_owner": False,
    "rollback_runbook": True,
    "monitoring_dashboard": False,
}

model_ready = checklist["auroc_ok"]
systems_ready = all(v for k, v in checklist.items() if k != "auroc_ok")
print("model_ready:", model_ready)
print("systems_ready:", systems_ready)
print("SHIP?" , "yes" if model_ready and systems_ready else "no — fix systems gaps")
print("gaps:", [k for k, v in checklist.items() if not v])
</pre>""",
            sources=[SCULLEY, RULES],
        ),
        slide(
            "Corner cases & what-ifs",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>Offline accuracy is great but one rare class is systematically mislabeled — users still hit that class daily.</li>"
                "<li>Leadership celebrates a model stuck in staging because compliance blocked a feature.</li>"
                "<li>We optimize the wrong metric for six months (clicks instead of long-term satisfaction).</li>"
                "<li>ε→0 latency budget: a heavier ensemble wins the bake-off but blows the p99 SLO.</li>"
                "<li>What if the only engineer who understands the feature join leaves? Undeclared bus factor.</li>"
                "</ul>",
            )
            + p(
                "Each what-if points at a component outside the loss function. That is the pedagogical punchline of “why systems.”"
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not answer “add dropout” when the failure mode is missing owners or skewed features.</p>",
            ),
            sources=[L1, SCULLEY],
        ),
        slide(
            "Practice + sample question",
            box(
                "practice",
                "Practice",
                "<p>List three <em>non-ML</em> blockers that could stop a fraud model from shipping. For each, say whether it is data, "
                "interface, infra, or process — and name one concrete artifact (guideline doc, dashboard, runbook) that would unblock it.</p>",
            )
            + box(
                "hwq",
                "Sample exam-style / HW scaffold",
                "<p>A teammate says: “Our ResNet is SOTA on the test set; systems work is optional.” Write a short rebuttal using the "
                "85% figure and the Sculley diagram. No buzzwords without a concrete component name.</p>",
            )
            + box(
                "hwsol",
                "Sketch (try first)",
                "<p>Most models don’t ship; the model is a small fraction of the system; name monitoring, labeling, serving latency, "
                "and metric ownership as concrete blockers. Cite glue-code risk if the ResNet is wrapped by brittle pipelines.</p>",
            ),
            sources=[L1, SCULLEY],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further study",
                "<p>Read Sculley §§ on glue code and feedback loops. Skim Google Rules of ML Phase I. Huyen Ch.1 framing. Next deck "
                "<strong>01b</strong> turns “why” into a design question list (interfaces, SLOs, ownership).</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Systems design exists because production is a loopy socio-technical system, not a single training run. Budget for "
                "data, features, monitoring, serving, and stakeholders — the tiny ML box is necessary and nowhere near sufficient.</p>",
            )
            + p(
                "If you remember one diagram from Lecture 1, remember the tiny box. Everything else in this course is naming the "
                "surrounding rectangles and learning how they fail."
            ),
            sources=[L1, SCULLEY, HUYEN, RULES],
        ),
        slide(
            "Micro-quiz — why ML systems?",
            micro_quiz_host(
                "These items mix the hop-0 claim from Lecture 1, a numeric warm-up on the eighty-five percent statistic, "
                "and a what-breaks-if story about debugging under the wrong lamp. I click only after I commit mentally.",
                "Without rereading slides, can I name why most lab models never ship, what the Sculley tiny-box picture "
                "implies for on-call time, and at least two non-ML blockers (labeling, serving, monitoring, process) that "
                "still kill a fraud classifier with strong offline AUROC?",
                "Quick numbers: twenty models trained, roughly fifteen percent ship → about three production paths. The "
                "other seventeen are not “SGD failed” stories — they are data contracts, metric fights, compliance, or "
                "monitoring gaps. I picture the huge glue diagram and the small rectangle labeled ML code in the middle.",
                "What breaks if we celebrate ImageNet accuracy while staging never got monitoring owners or labeling "
                "queue SLAs? Users still hit rare classes daily; leadership thinks we shipped; postmortems blame the "
                "architecture family instead of the missing rectangles around the model file.",
                "Tie each option to a named surrounding component — features, serve, monitor, stakeholders — not vibes. "
                "When a choice mentions only the model file, I ask whether Sculley’s diagram would redraw the failure "
                "there or in the glue.",
            ),
            sources=[SCULLEY, L1, RULES],
            quiz=[
                {
                    "q": "In the Sculley-style picture, why is focusing only on the model file usually the wrong debugging lamp?",
                    "choices": [
                        "Because neural nets cannot overfit",
                        "Because ML code is typically a small fraction of the surrounding data/feature/serving/monitoring system",
                        "Because accuracy metrics are illegal in production",
                        "Because GPUs make systems design unnecessary",
                    ],
                    "answer": "Because ML code is typically a small fraction of the surrounding data/feature/serving/monitoring system",
                    "why": "The canonical diagram puts a tiny ML-code box inside a large glue/data/config/monitor/serve graph.",
                },
                {
                    "q": "A lab trains 20 models; ~85% never ship. About how many might ship, and what does the gap emphasize?",
                    "choices": [
                        "17 ship; the gap is mostly bad optimizers",
                        "3 ship; the gap is mostly non-model blockers (data, process, infra, ownership)",
                        "20 ship if AUROC > 0.9",
                        "0 ship; production ML is impossible",
                    ],
                    "answer": "3 ship; the gap is mostly non-model blockers (data, process, infra, ownership)",
                    "why": "0.15×20=3. The pedagogical point is blockers outside pure training.",
                },
                {
                    "q": "Train imputes missing age with mean 40; serve uses 0. What systems issue is this?",
                    "choices": [
                        "A pure hyperparameter bug",
                        "Training–serving skew (feature parity failure)",
                        "Proof that AUROC is always invalid",
                        "An SRE error budget for CPU",
                    ],
                    "answer": "Training–serving skew (feature parity failure)",
                    "why": "Same logical feature, different implementations → skewed inputs at serve time.",
                },
                {
                    "q": "Which stakeholder conflict is a systems issue rather than an optimizer issue?",
                    "choices": [
                        "Adam vs SGD on the same loss",
                        "Risk wants higher precision while growth wants higher recall, with a shared latency SLO",
                        "ReLU vs GELU",
                        "Float32 vs float16 matmul",
                    ],
                    "answer": "Risk wants higher precision while growth wants higher recall, with a shared latency SLO",
                    "why": "Metric and constraint owners disagree — classic socio-technical systems design.",
                },
            ],
        ),
    ]
    return deck("01a-why-systems", "01a · Why ML systems?", slides)
