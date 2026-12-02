"""Deep deck: 01b-systems-design — What is ML systems design?"""

from __future__ import annotations

from ._lib import L1, RULES, SCULLEY, HUYEN, SRE_SLO, box, deck, micro_quiz_host, p, slide

SVG_FIVE_PIECE = """
<figure class="media"><svg viewBox="0 0 720 260" width="100%" role="img">
  <rect x="20" y="90" width="120" height="70" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="80" y="130" text-anchor="middle" font-size="12">Interface</text>
  <rect x="160" y="90" width="120" height="70" rx="6" fill="#f7f0e8" stroke="#8a4b2a"/><text x="220" y="130" text-anchor="middle" font-size="12">Data</text>
  <rect x="300" y="90" width="120" height="70" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="360" y="130" text-anchor="middle" font-size="12">Algorithms</text>
  <rect x="440" y="90" width="120" height="70" rx="6" fill="#f7f0e8" stroke="#8a4b2a"/><text x="500" y="130" text-anchor="middle" font-size="12">Infra</text>
  <rect x="580" y="90" width="120" height="70" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="640" y="130" text-anchor="middle" font-size="12">Hardware</text>
  <text x="360" y="40" text-anchor="middle" font-size="15" font-weight="700">Five design surfaces (Lecture 1 / Huyen-style)</text>
  <text x="360" y="230" text-anchor="middle" font-size="12" fill="#444">Maintainability ↔ adaptability cuts across all five</text>
</svg>
<figcaption>Design is choosing constraints and interfaces across these surfaces — not only picking an architecture.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — what questions is “systems design” answering?",
            box(
                "think",
                "What are we trying to understand?",
                "<p>01a argued the model is a tiny box. 01b asks: <em>what do we actually design</em> once we accept that? "
                "I need a question checklist that forces trade-offs into the open — latency vs accuracy, freshness vs cost, "
                "adaptability vs frozen correctness.</p>",
            )
            + p(
                "Hop 0: <dfn>ML systems design</dfn> is the craft of choosing requirements, interfaces, and ownership so a learning "
                "system stays <strong>maintainable</strong> and <strong>adaptable</strong> under shifting data and product goals. "
                "You need this before lifecycle decks, or CRISP phases become empty ceremony."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> requirements &amp; constraints; interfaces between data/model/serving; adaptability under shift.</li>"
                "<li><strong>Hop 2:</strong> SLIs/SLOs as design inputs; ownership boundaries; config as code.</li></ul>",
            ),
            sources=[L1, HUYEN, RULES],
        ),
        slide(
            "History — from architecture diagrams to design questions",
            p(
                "Classical software design talked about modules and APIs. ML forced a rewrite: the “module” consumes statistical "
                "assumptions about data that rot. Sculley’s entanglement and undeclared consumers are design anti-patterns. "
                "Google Rules of ML encode heuristics (“make sure your pipeline is solid end-to-end”). Huyen organizes textbooks "
                "around design decisions rather than model zoos."
            )
            + box(
                "def",
                "Glossary — maintainability vs adaptability",
                "<p><dfn>Maintainability</dfn>: can humans safely change the system next quarter? <dfn>Adaptability</dfn>: can the "
                "system track distribution shift / new products without a rewrite? They tension: extreme adaptability (always-on "
                "auto-retrain) can hurt maintainability if nobody understands what shipped.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m separating “design” from “architecture fashion” so we design for change, not for a conference poster.</em></p>",
            ),
            sources=[SCULLEY, RULES, HUYEN, L1],
        ),
        slide(
            "Hop 2 — SLIs and SLOs as design inputs",
            p(
                "Before picking a model, hop 2 asks: what does “good” mean operationally? An <dfn>SLI</dfn> (service level indicator) "
                "is a measurable signal — e.g. p99 latency, availability, prediction freshness. An <dfn>SLO</dfn> is a target on an "
                "SLI — e.g. p99 &lt; 80ms over 30 days. Google SRE treats SLOs as the contract that drives design and error budgets."
            )
            + box(
                "example",
                "Warm-up numbers",
                "<p>Traffic 100 QPS. Canary at 5% → 5 QPS. If SLO allows 0.1% error budget burn per day on 8.64M daily requests "
                "(100×86400), that’s ~8640 error-budget units/day. A bad model that doubles error rate on canary traffic burns "
                "budget fast — design must include kill switches, not only better training.</p>",
            )
            + p(
                "You need SLOs as hop 2 because “interface design” without latency/freshness targets is role-play."
            ),
            sources=[SRE_SLO, RULES],
        ),
        slide(
            "Hop 2 — ownership boundaries and config as code",
            p(
                "Hop 2 continued: who can change what? An <dfn>ownership boundary</dfn> says which team owns the feature join, which "
                "owns the model weights, which owns the canary. <dfn>Config as code</dfn> means thresholds, feature flags, and model "
                "IDs live in reviewed version control — not in a wiki cell edited at 2am."
            )
            + box(
                "example",
                "Warm-up",
                "<p>Three configs: <code>score_threshold=0.73</code> in a YAML repo (reviewed), in a dashboard text box (unreviewed), "
                "and hard-coded in a serving binary (needs redeploy). Same number; wildly different design quality.</p>",
            )
            + box(
                "whatif",
                "What if undeclared consumers?",
                "<p>Sculley: another team scrapes your predictions as features. You “improve” the model; they break silently. "
                "Design needs declared interfaces and versioned contracts.</p>",
            ),
            sources=[SCULLEY, HUYEN, SRE_SLO],
        ),
        slide(
            "Hop 1 — requirements, constraints, interfaces",
            p(
                "Ask/orient: before I pick an architecture family, can I write what “good” means as a measurable claim, what is "
                "hard-forbidden, and where data stops and the model begins? That is Hop 1 — requirements, constraints, and "
                "<dfn>interfaces</dfn> — because Sculley-style skew hides in unnamed arrows."
            )
            + box(
                "example",
                "Warm-up — chargeback toy",
                "<p>Requirement draft: “catch ≥90% of chargebacks above $50 with ≤2% false-positive rate at p99 ≤ 80ms.” "
                "Constraints: no raw PAN in features, EU region only, monthly serve cost ≤ $2.5k. Interfaces I draw next: "
                "warehouse events → feature service → model score → decision policy (block / step-up / allow) → user-visible "
                "action + audit log. If any arrow is missing an owner or schema version, I mark it red before modeling.</p>",
            )
            + SVG_FIVE_PIECE
            + p(
                "Steps I force myself through: (1) write the claim with units; (2) list hard constraints separately from soft "
                "wishes; (3) name each interface contract (fields, freshness, who may call whom); (4) only then discuss "
                "algorithms. <em>Why</em> this order: a prettier model cannot repair an untested train/serve feature join, and "
                "parity tests need the interface names to exist."
            )
            + box(
                "intuition",
                "Why interfaces are the hop, not decoration",
                "<p><em>If I cannot name the interface contract, I cannot test training–serving parity later — and undeclared "
                "consumers will scrape the score as a silent feature.</em></p>",
            )
            + box(
                "whatif",
                "What if requirements are only adjectives?",
                "<p>“Be accurate and fair” is not a requirement yet. What if PII rules arrive after features ship? Then redesign "
                "cost explodes. What if two teams share the score without a versioned API? Improving the model breaks them "
                "silently — Sculley’s undeclared consumers. Corner: a perfect offline metric with no decision-policy interface "
                "means the product still does not know what to <em>do</em> with the score.</p>",
            ),
            sources=[L1, HUYEN, RULES],
        ),
        slide(
            "Hop 1 — adaptability under distribution shift",
            p(
                "Data shifts: seasonality, new fraud tactics, UI changes that alter click features. Design choices that affect "
                "adaptability: online vs batch features, retraining cadence, monitoring for drift, human review queues."
            )
            + box(
                "example",
                "Numeric shift toy",
                "<p>Baseline fraud rate 1%. After a promo, rate becomes 2% with different feature means. A frozen threshold at "
                "0.73 now flags 1.6× more users. Design question: auto-recalibrate threshold weekly, or page a human?</p>",
            )
            + box(
                "def",
                "Glossary — distribution shift",
                "<p><dfn>Distribution shift</dfn> means the joint distribution of features/labels in production differs from "
                "training. Systems design allocates who detects it and what remediation is allowed.</p>",
            ),
            sources=[HUYEN, RULES, L1],
        ),
        slide(
            "Five-piece product worksheet",
            p(
                "Lecture 1-style surfaces. For a product idea, fill each cell with one decision and one risk."
            )
            + "<table style=\"width:100%;font-size:14px;border-collapse:collapse\">"
            + "<tr><th align=\"left\">Surface</th><th align=\"left\">Example decision</th><th align=\"left\">Risk if ignored</th></tr>"
            + "<tr><td>Interface</td><td>sync API vs async queue</td><td>timeouts / UX stalls</td></tr>"
            + "<tr><td>Data</td><td>label SLA 24h</td><td>stale training</td></tr>"
            + "<tr><td>Algorithms</td><td>logistic vs deep</td><td>debug cost</td></tr>"
            + "<tr><td>Infra</td><td>batch nightly vs streaming</td><td>freshness SLO miss</td></tr>"
            + "<tr><td>Hardware</td><td>CPU vs GPU serve</td><td>cost / latency</td></tr></table>"
            + box(
                "practice",
                "Practice",
                "<p>Pick ETA prediction for food delivery. Fill all five rows with concrete choices — not buzzwords.</p>",
            ),
            sources=[L1, HUYEN],
        ),
        slide(
            "Numerical design trade-off walkthrough",
            p(
                "Suppose two candidates. Model A: AUROC 0.91, p99 = 120ms, monthly cost $4k. Model B: AUROC 0.88, p99 = 45ms, "
                "cost $1.2k. SLO says p99 &lt; 80ms and false-positive rate ≤ 2% on a fixed eval set."
            )
            + box(
                "example",
                "Worked choice",
                "<p>A violates latency SLO → cannot ship without infra changes (quantization, caching, or more replicas — each with "
                "cost). B meets latency; check FPR on the eval gate. If B’s FPR is 1.7% and A’s is 1.1%, product may still prefer B "
                "plus a later distillation project — <em>design</em> sequenced the constraint order: hard SLO first, soft quality next.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m practicing constraint priority so “better model” stops automatically winning.</em></p>",
            ),
            sources=[SRE_SLO, RULES, HUYEN],
        ),
        slide(
            "Playground — score a design card",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I am not hunting a higher AUROC here. I am checking whether a design card with hard SLOs (latency, FPR, "
                "cost) plus ownership/config hygiene can <em>veto</em> a flashy metric. Edit the dict; watch which keys flip "
                "<code>hard_ok</code>.</p>",
            )
            + box(
                "intuition",
                "Why run the scorer",
                "<p><em>Why:</em> constraint priority only sticks when I feel a high AUROC still fail ship. The playground makes "
                "that visceral in one Run click.</p>",
            )
            + """<pre class="playground">
design = {
    "auroc": 0.91,
    "p99_ms": 120,
    "fpr": 0.011,
    "monthly_cost_usd": 4000,
    "owner_for_rollback": True,
    "config_in_git": False,
}
SLO = {"p99_ms": 80, "fpr": 0.02, "max_cost": 2500}

hard_ok = (
    design["p99_ms"] <= SLO["p99_ms"]
    and design["fpr"] <= SLO["fpr"]
    and design["monthly_cost_usd"] <= SLO["max_cost"]
    and design["owner_for_rollback"]
    and design["config_in_git"]
)
print("hard_ok:", hard_ok)
print("violations:",
      [k for k, lim in [("p99_ms", SLO["p99_ms"]), ("fpr", SLO["fpr"]), ("monthly_cost_usd", SLO["max_cost"])]
       if design[k] > lim]
      + ([] if design["owner_for_rollback"] else ["owner_for_rollback"])
      + ([] if design["config_in_git"] else ["config_in_git"]))
</pre>""",
            sources=[SRE_SLO, RULES],
        ),
        slide(
            "Applications + how this shows up",
            p(
                "Course: every later module is a design surface — labeling contracts (03), eval gates (04), canaries (05). "
                "Outside: Rules of ML Phase I, SRE workbook release design, Huyen’s project-planning chapters."
            )
            + box(
                "def",
                "How the idea showed up",
                "<p>As ML moved from demos to products, teams borrowed SRE language (SLOs/error budgets) and software interface "
                "thinking, then specialized them for data/model drift.</p>",
            ),
            sources=[HUYEN, RULES, SRE_SLO, L1],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if product refuses to name an SLO? Then “design” has no acceptance test — expect endless bake-offs.</li>"
                "<li>What if adaptability means auto-retrain hourly but labels lag by a week? You adapt to noise.</li>"
                "<li>What if config-as-code is perfect but ownership is “everyone”? Reviews become theater.</li>"
                "<li>What if ε→0 latency forces a constant predictor? Still a valid design if the SLO is real.</li>"
                "</ul>",
            )
            + p(
                "Broken assumptions usually hide in unstated priorities among the five surfaces."
            ),
            sources=[SCULLEY, SRE_SLO],
        ),
        slide(
            "Practice + sample question",
            box(
                "practice",
                "Practice",
                "<p>Write five design questions for a content-moderation classifier (one per surface). Star the hard constraints.</p>",
            )
            + box(
                "hwq",
                "Sample exam-style",
                "<p>Compare two designs: nightly batch scoring vs online 50ms scoring for credit risk. Discuss maintainability, "
                "adaptability, and one SLO each. No architecture name-dropping without an interface sketch.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Batch: easier parity, worse freshness SLO; Online: harder skew control, better decision-time adaptability. "
                "Name owners + config store in both.</p>",
            ),
            sources=[L1, HUYEN, RULES],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further study",
                "<p>SRE SLO chapter; Rules of ML; Huyen design chapters; next: 02a iterative lifecycle / CRISP-ML(Q).</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>ML systems design = requirements + interfaces + ownership + SLOs across data/model/serve — trading "
                "maintainability against adaptability on purpose.</p>",
            ),
            sources=[L1, HUYEN, SRE_SLO, RULES],
        ),
        slide(
            "Micro-quiz — systems design",
            micro_quiz_host(
                "Commit before clicking. Items mix SLO vocabulary as a design input, a numeric latency–AUROC trade, "
                "and a what-breaks-if about undeclared consumers of model scores.",
                "Can I paraphrase Lecture 1’s five circles (interface, data, algorithms, infrastructure, hardware) "
                "and explain SLI versus SLO without conflating either with AUROC? Can I state which circle breaks "
                "when a batch team scrapes an online API meant for millisecond checkout fraud?",
                "Warm-up: smart compose — interface is suggestion plus accept or reject; data is typed prefixes with "
                "privacy constraints; infra is low-latency logging. Numeric trade: Model A higher AUROC but p99 one "
                "hundred twenty milliseconds; Model B lower AUROC but p99 forty-five; hard SLO eighty milliseconds.",
                "What breaks if we ship Model A because AUROC wins while product signed an eighty millisecond p99 "
                "contract? Conversion damage follows even though offline dashboards look elite. Undeclared CSV "
                "consumers of nightly batch scores can also violate freshness assumptions the interface never documented.",
                "Read numeric items as constraint-order problems: hard latency or slice floors before tie-breaking on "
                "global metrics. If an answer smuggles “highest AUROC always ships,” I mark it false before clicking.",
            ),
            sources=[SRE_SLO, SCULLEY, RULES],
            quiz=[
                {
                    "q": "What is an SLO in the SRE sense used as a design input?",
                    "choices": [
                        "A neural network layer type",
                        "A target on a measurable SLI (e.g. p99 latency &lt; 80ms)",
                        "A Git branching policy only",
                        "A synonym for AUROC",
                    ],
                    "answer": "A target on a measurable SLI (e.g. p99 latency &lt; 80ms)",
                    "why": "SLIs measure; SLOs set targets that constrain design.",
                },
                {
                    "q": "Model A: AUROC 0.91 p99=120ms; Model B: 0.88 p99=45ms; SLO p99&lt;80ms. Which ships first without infra work?",
                    "choices": [
                        "A, because AUROC is higher",
                        "B, because it meets the hard latency SLO",
                        "Neither, because AUROC &lt; 0.95",
                        "A after ignoring the SLO",
                    ],
                    "answer": "B, because it meets the hard latency SLO",
                    "why": "Hard constraints beat soft quality until infra redesign lands.",
                },
                {
                    "q": "Undeclared consumers of your predictions primarily hurt which design property?",
                    "choices": [
                        "GPU utilization only",
                        "Safe change / maintainability of interfaces",
                        "The mathematical definition of gradient descent",
                        "KaTeX rendering",
                    ],
                    "answer": "Safe change / maintainability of interfaces",
                    "why": "Sculley: hidden dependents break when you “improve” the model.",
                },
                {
                    "q": "Config-as-code mainly reduces which failure mode?",
                    "choices": [
                        "Unreviewed 2am threshold edits that cannot be audited or rolled back cleanly",
                        "Floating-point rounding in matmuls",
                        "Class imbalance",
                        "Batch norm at train time",
                    ],
                    "answer": "Unreviewed 2am threshold edits that cannot be audited or rolled back cleanly",
                    "why": "Versioned, reviewed config is a design control, not a fashion.",
                },
            ],
        ),
    ]
    return deck("01b-systems-design", "01b · What is ML systems design?", slides)
