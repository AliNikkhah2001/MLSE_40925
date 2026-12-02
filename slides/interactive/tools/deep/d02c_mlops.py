"""Deep deck: 02c-mlops — MLOps myths and tooling."""

from __future__ import annotations

from ._lib import L2, MLOPS, SRE_MLOPS, RULES, SCULLEY, HUYEN, box, deck, micro_quiz_host, p, slide

SVG_MATURITY = """
<figure class="media"><svg viewBox="0 0 720 200" width="100%" role="img">
  <rect x="20" y="60" width="200" height="80" rx="6" fill="#f7f0e8" stroke="#8a4b2a"/><text x="120" y="95" text-anchor="middle" font-size="12">Level 0</text><text x="120" y="115" text-anchor="middle" font-size="11">manual train/deploy</text>
  <rect x="260" y="60" width="200" height="80" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="360" y="95" text-anchor="middle" font-size="12">Level 1</text><text x="360" y="115" text-anchor="middle" font-size="11">pipeline automation</text>
  <rect x="500" y="60" width="200" height="80" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="600" y="95" text-anchor="middle" font-size="12">Level 2</text><text x="600" y="115" text-anchor="middle" font-size="11">CI/CD + CT</text>
  <text x="360" y="30" text-anchor="middle" font-size="14" font-weight="700">MLOps maturity (Google-style sketch)</text>
</svg>
<figcaption>Tooling follows failure modes — don’t buy Level 2 on day one.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — myths vs the 10%/90% reality",
            box(
                "think",
                "What are we trying to understand?",
                "<p>People say “we need MLOps” like it’s a product you install. I want myths named, automation levels "
                "understood, and a rule: tools after pain.</p>",
            )
            + p(
                "Hop 0: <dfn>MLOps</dfn> is the engineering discipline of building/operating ML systems reliably — Dev+Ops "
                "ideas applied to data/models (CI/CD plus continuous training, registries, monitoring). Not a single vendor "
                "checkbox. Needed after lifecycle (02a) so we automate a known loop."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> MLOps = Dev+Ops for ML; automation levels; tool map after failure modes.</li>"
                "<li><strong>Hop 2:</strong> CI/CD vs CT; feature stores/registries as concepts; toil reduction.</li></ul>",
            ),
            sources=[L2, MLOPS, RULES],
        ),
        slide(
            "History — why glue platforms appeared",
            p(
                "Sculley described glue-code platforms wrapping ML packages. As orgs scaled, Google and others published "
                "MLOps maturity / CD+CT guidance. SRE principles (toil, SLOs, freshness) got applied to ML pipelines "
                "(Google Cloud blog on SRE↔MLOps). Rules of ML pushed anti-hype engineering."
            )
            + box(
                "def",
                "Glossary — toil",
                "<p><dfn>Toil</dfn> (SRE): repetitive, automatable operational work that scales with service size. MLOps "
                "often starts by deleting training/deploy toil.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>MLOps grew from production pain, not from conference booths.</em></p>",
            ),
            sources=[SCULLEY, MLOPS, SRE_MLOPS, RULES],
        ),
        slide(
            "Hop 2 — CI/CD vs continuous training",
            p(
                "<dfn>CI</dfn> (continuous integration) tests/builds code frequently. <dfn>CD</dfn> (continuous delivery/"
                "deployment) ships artifacts safely. <dfn>CT</dfn> (continuous training) rebuilds models when data/code/"
                "schedules trigger — ML-specific."
            )
            + box(
                "example",
                "Warm-up",
                "<p>CI runs unit tests on feature code. CD canaries a new container. CT nightly retrains if fresh labels "
                "≥ 10k. Three different buttons; one “MLOps platform” marketing slide often blurs them.</p>",
            )
            + p(
                "You need the distinction or you’ll automate the wrong loop."
            ),
            sources=[MLOPS, SRE_MLOPS],
        ),
        slide(
            "Hop 2 — registries, feature stores, conceptual only",
            p(
                "A <dfn>model registry</dfn> stores versioned model artifacts + metadata (metrics, lineage). A "
                "<dfn>feature store</dfn> aims to serve consistent features for train and serve. Concepts first; products second."
            )
            + box(
                "whatif",
                "What if you buy a feature store before parity tests?",
                "<p>You may wrap skew in expensive infrastructure. Name the failure mode (skew) before the SKU.</p>",
            )
            + box(
                "def",
                "Glossary — lineage",
                "<p><dfn>Lineage</dfn>: trace from data version + code commit + config → model artifact → prediction batch.</p>",
            ),
            sources=[MLOPS, HUYEN, SCULLEY],
        ),
        slide(
            "Hop 1 — automation levels",
            p(
                "Ask/orient: MLOps maturity is not a badge to unlock by Friday — it is a ladder you climb when measured "
                "toil or incident rate justifies the cognitive load of new DAGs. Hop 1 is learning Google’s sketch from "
                "manual pipelines toward automated CD/CT <em>as a decision framework</em>, not as shopping advice."
            )
            + box(
                "example",
                "Warm-up — level 0 vs unearned level 2",
                "<p>Level-ish 0: train in a notebook, copy a pickle to a VM, hope. Pain: 3 engineer-hours × 8 deploys/month "
                "= 24h toil, plus irreproducible “what data built this?” Level 2 fantasy without gates: auto-retrain on a "
                "broken labeling pipe — automation scales harm. Earned step: pin datasets + CD with a canary kill rule "
                "before CT triggers. Rules of ML rhyme: solid pipeline before complexity.</p>",
            )
            + SVG_MATURITY
            + p(
                "I read each rung as: what failure mode disappears, what new failure mode appears, and what acceptance test "
                "proves the climb worked. <em>Why</em> go slow: buying a feature store before a parity test gives skew a "
                "nicer home. CI tests code; CD ships artifacts; CT rebuilds models — three loops marketing loves to glue."
            )
            + box(
                "intuition",
                "Why levels follow pain",
                "<p><em>Climb when toil or incidents justify cognitive load — unearned maturity is cosplay with YAML.</em></p>",
            )
            + box(
                "whatif",
                "What if leadership mandates “Level 2 by Friday”?",
                "<p>Translate the mandate into named pains and gates; refuse empty badges. What if deploys_per_month=1? "
                "Automation ROI may not pay yet — staying manual can be rational. Corner: CT without label QA is a "
                "maturity trap that looks advanced in a diagram.</p>",
            ),
            sources=[MLOPS, RULES, L2],
        ),
        slide(
            "Hop 1 — tool map after naming failure modes",
            p(
                "Failure → tool class: irreproducible training → registries + pinned datasets; slow releases → CD/canary; "
                "skew → parity tests / feature store; stale models → CT triggers; silent quality drop → monitoring + "
                "freshness SLOs (SRE↔MLOps)."
            )
            + box(
                "example",
                "Numeric toil",
                "<p>Manual deploy takes 3 engineer-hours × 8 deploys/month = 24h. Automation costing 40h pays back in "
                "~2 months — if deploys are actually the bottleneck (measure first).</p>",
            ),
            sources=[SRE_MLOPS, MLOPS, RULES],
        ),
        slide(
            "Myth → counterexample table",
            "<table style=\"width:100%;font-size:14px;border-collapse:collapse\">"
            "<tr><th align=\"left\">Myth</th><th align=\"left\">Counterexample</th></tr>"
            "<tr><td>MLOps = buy a platform</td><td>Level 0 team with clear gates can outperform tool-rich chaos</td></tr>"
            "<tr><td>More automation always safer</td><td>CT on bad labels scales harm</td></tr>"
            "<tr><td>MLOps replaces data science</td><td>Still need problem framing &amp; error analysis</td></tr>"
            "<tr><td>10% ML / 90% eng is insulting</td><td>Matches Sculley tiny-box reality for many products</td></tr>"
            "</table>"
            + box(
                "intuition",
                "Why this step",
                "<p><em>Myths waste budget; counterexamples keep Lecture 2 honest.</em></p>",
            ),
            sources=[L2, SCULLEY, MLOPS, RULES],
        ),
        slide(
            "Playground — toil vs automation ROI",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>Before I buy a platform, I want a crude ROI on deploy toil versus build cost. This playground does not "
                "deploy anything — it forces me to edit rates and see when automation is premature.</p>",
            )
            + box(
                "intuition",
                "Why ROI before YAML",
                "<p><em>Why:</em> maturity climbs should follow measured pain. If break-even is “never” at current deploy "
                "frequency, the honest design choice may be better gates, not more DAGs.</p>",
            )
            + """<pre class="playground">
manual_hours_per_deploy = 3.0
deploys_per_month = 8
automate_build_hours = 40
months = 6
manual = manual_hours_per_deploy * deploys_per_month * months
saved = manual - automate_build_hours
print(f"manual {months}mo hours:", manual)
print("net hours saved if automation perfect:", saved)
print("break-even months:", automate_build_hours / (manual_hours_per_deploy * deploys_per_month))
# Edit rates — if deploys_per_month=1, automation may not pay off yet.
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Set <code>deploys_per_month=1</code> and re-read break-even. What if automation is imperfect (rework)? "
                "Shrink <code>saved</code> mentally — still demand an acceptance test for the climb.</p>",
            ),
            sources=[SRE_MLOPS, RULES],
        ),
        slide(
            "Applications + freshness SLOs",
            p(
                "SRE-on-MLOps: treat data/model freshness as SLOs — e.g. “features updated ≤ 1h.” Applications: ads, "
                "recommendations, fraud. Course: Lecture 2 myths section; bridges to deploy/monitor decks."
            )
            + box(
                "def",
                "How this showed up",
                "<p>DevOps culture + ML debt papers + cloud reference architectures → “MLOps” as shared jargon.</p>",
            ),
            sources=[SRE_MLOPS, MLOPS, L2],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if CI is green but data schema drifted? Need data tests in the pipeline.</li>"
                "<li>What if registry exists but nobody checks lineage in incidents?</li>"
                "<li>What if ε→0 toil via automation but on-call cognitive load explodes from opaque DAGs?</li>"
                "</ul>",
            ),
            sources=[SCULLEY, MLOPS, SRE_MLOPS],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>List three failure modes for your course project and the cheapest control before buying a platform.</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>“We need MLOps” — rewrite as a proposal with one maturity level, two failure modes, one SLO, and one "
                "non-goal.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Level 1 pipelines; failures=skew &amp; manual deploys; freshness SLO; non-goal=auto neural arch search.</p>",
            ),
            sources=[MLOPS, RULES, L2],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>Google MLOps CD/CT; SRE↔MLOps freshness; Rules of ML; next 03 labeling quality.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>MLOps is discipline + staged automation; distinguish CI/CD/CT; tools follow named pains; reduce toil "
                "without scaling bad data.</p>",
            ),
            sources=[MLOPS, SRE_MLOPS, RULES, L2],
        ),
        slide(
            "Micro-quiz — MLOps",
            micro_quiz_host(
                "Myths from Lecture 2 Part 3, continuous training versus “how often should I update,” and whether "
                "tool logos without named pain count as MLOps. Capability before cadence.",
                "Can I refute deploying is easy in plain language — reliable, versioned, observable — and cite "
                "Booking or Uber model counts without pretending exact numbers matter more than the magnitude? "
                "Can I define continuous training as triggers on data signals, not only container continuous delivery?",
                "Warm-up: five myths translated — hard means reliable; many models; updates are normal; overnight "
                "business transformation is fantasy; scale is everyone’s problem in larger orgs. Tool map only after "
                "naming which failure DVC, MLflow, or Evidently prevents.",
                "What breaks if we install five platforms without standardizing handoffs? YAML chaos pages humans "
                "but nobody owns the relabel loop when drift fires. Monitoring without a ticket into data-centric work "
                "is alert theater.",
                "Myth answers should name a delivery failure, not a vendor. If an option equates MLOps with buying "
                "Vertex or SageMaker, I slow down and ask what pain was never written down.",
            ),
            sources=[MLOPS, SRE_MLOPS, SCULLEY],
            quiz=[
                {
                    "q": "CT in Google MLOps language primarily means…",
                    "choices": [
                        "Continuous typing",
                        "Continuous training of models from triggers/schedules/data signals",
                        "Only container CD",
                        "Code formatting",
                    ],
                    "answer": "Continuous training of models from triggers/schedules/data signals",
                    "why": "CT extends automation to model rebuilds.",
                },
                {
                    "q": "Best first step when someone says “buy an MLOps platform”?",
                    "choices": [
                        "Buy the most expensive one",
                        "Name failure modes / toil and pick maturity controls that address them",
                        "Ban monitoring",
                        "Delete CI",
                    ],
                    "answer": "Name failure modes / toil and pick maturity controls that address them",
                    "why": "Tools after pain.",
                },
                {
                    "q": "3h×8 deploys/month; 40h to automate. Break-even months ≈",
                    "choices": ["1.67", "8", "40", "0"],
                    "answer": "1.67",
                    "why": "40 / (3×8) ≈ 1.67 months.",
                },
                {
                    "q": "Automating CT on poisoned labels mainly…",
                    "choices": [
                        "Removes all risk",
                        "Can scale data bugs into production faster",
                        "Fixes skew automatically",
                        "Replaces SLOs",
                    ],
                    "answer": "Can scale data bugs into production faster",
                    "why": "Automation amplifies whatever you feed it.",
                },
            ],
        ),
    ]
    return deck("02c-mlops", "02c · MLOps myths and tooling", slides)
