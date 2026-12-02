"""Deep deck: 02b-data-centric — Data-centric AI."""

from __future__ import annotations

from ._lib import L2, CRISP, HUYEN, RULES, SCULLEY, box, deck, micro_quiz_host, p, slide

SVG_DATA_LOOP = """
<figure class="media"><svg viewBox="0 0 700 220" width="100%" role="img">
  <rect x="30" y="80" width="140" height="60" rx="6" fill="#f7f0e8" stroke="#8a4b2a"/><text x="100" y="115" text-anchor="middle" font-size="12">Find slice bugs</text>
  <rect x="210" y="80" width="140" height="60" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="280" y="115" text-anchor="middle" font-size="12">Fix labels/data</text>
  <rect x="390" y="80" width="140" height="60" rx="6" fill="#f7f0e8" stroke="#8a4b2a"/><text x="460" y="115" text-anchor="middle" font-size="12">Retrain same model</text>
  <rect x="570" y="80" width="110" height="60" rx="6" fill="#eef4fa" stroke="#3a5f7a"/><text x="625" y="115" text-anchor="middle" font-size="12">Measure</text>
  <text x="350" y="40" text-anchor="middle" font-size="14" font-weight="700">Data-centric iteration (architecture held mostly fixed)</text>
</svg>
<figcaption>Commodity model + unique data mess → prefer data iteration.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — fix data before chasing architecture?",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Lecture 2 pushes data-centric AI. I want a crisp contrast with model-centric habits, and a workflow "
                "for when to relabel vs swap architectures.</p>",
            )
            + p(
                "Hop 0: <dfn>Data-centric AI</dfn> means systematically improving datasets/labels/features while holding "
                "the learning algorithm relatively fixed — because many production gains hide in data quality, not new "
                "layers. Needed before labeling quality (03) and eval (04)."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> commodity models vs unique data mess; label/slice bugs; data iteration loop.</li>"
                "<li><strong>Hop 2:</strong> guidelines as contracts; evaluation sets as product; versioned datasets.</li></ul>",
            ),
            sources=[L2, HUYEN, RULES],
        ),
        slide(
            "History — from model zoos to data discipline",
            p(
                "2010s culture rewarded new architectures. Teams then noticed identical architectures behaving differently "
                "across companies because <em>data</em> differed. Andrew Ng and others popularized “data-centric AI” as a "
                "slogan; Huyen’s book spends serious pages on creating/processing training data; Google Rules of ML Phase I "
                "says get the data and pipeline right before fancy models; Sculley warned about data dependency debt earlier."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m situating the slogan so it doesn’t sound like anti-intellectualism about models — it’s about ROI order.</em></p>",
            ),
            sources=[HUYEN, RULES, SCULLEY, L2],
        ),
        slide(
            "Hop 2 — guidelines as contracts",
            p(
                "Hop 2: a <dfn>labeling guideline</dfn> is a versioned contract describing how humans (or teachers) assign "
                "targets. If “sarcasm” is positive in v1 and negative in v2 without version pins, the dataset is a silent mixture."
            )
            + box(
                "example",
                "Warm-up",
                "<p>1 000 tweets. Midway, guideline flips sarcasm handling for 400 tweets. Apparent “model progress” after "
                "retrain may be guideline drift. Contract versioning makes the change visible.</p>",
            )
            + p(
                "You need contracts before shouting “more data.”"
            ),
            sources=[HUYEN, CRISP, RULES],
        ),
        slide(
            "Hop 2 — eval sets as product + versioned datasets",
            p(
                "An <dfn>evaluation set</dfn> is a product artifact: curated slices, frozen for fair comparisons, with "
                "ownership. A <dfn>versioned dataset</dfn> (hashes, manifests, feature snapshots) lets you reproduce training."
            )
            + box(
                "example",
                "Numeric",
                "<p>Train set grows from 100k→120k. Eval accidentally includes 5k near-duplicates of train → offline AUROC "
                "+0.03 illusion. Versioned manifests + leakage checks catch it.</p>",
            )
            + box(
                "def",
                "Glossary — data dependency debt",
                "<p>Sculley: fragile chains of data inputs that break consumers when schemas/semantics change — ML-specific debt.</p>",
            ),
            sources=[SCULLEY, HUYEN, CRISP],
        ),
        slide(
            "Hop 1 — commodity models vs unique mess",
            p(
                "Ask/orient: when calendar time is scarce, should this week’s experiment swap architectures or interrogate "
                "labels and slices? Hop 1 says off-the-shelf models are often <dfn>commodity</dfn> — interchangeable enough — "
                "while your spam patterns, sensors, locales, and label noise are the unique mess that sets the ceiling."
            )
            + box(
                "example",
                "Warm-up — two budgets",
                "<p>Team A spends two weeks trying a larger encoder: global accuracy 86.0% → 86.8%, low-light slice 71% → 72%. "
                "Team B freezes the encoder, relabels 3k low-light and adds 2k new: global 86.5%, low-light 81%. If night UX "
                "is the product promise, B’s unique-mess work wins despite a smaller global tick. ROI favored data iteration.</p>",
            )
            + SVG_DATA_LOOP
            + p(
                "I read the SVG as a priority rule under scarce time: hold architecture still long enough to learn whether "
                "labels, slices, or leakage are the wall. <em>Why</em> “commodity”: not because models never matter, but because "
                "leaderboard culture over-weights architecture novelty relative to production ceilings. Rules of ML’s early "
                "phases rhyme — solid data/pipeline before complexity."
            )
            + box(
                "intuition",
                "Why unique mess is the moat and the bug",
                "<p><em>Your mess is hard for competitors to copy — and hard for you to see if you only watch global metrics.</em></p>",
            )
            + box(
                "whatif",
                "What if the architecture really is the bottleneck?",
                "<p>After an honest data audit (noise estimate, slice table, leakage check), model work is justified — audit "
                "order, not dogma. What if synthetic data looks cleaner than reality? Cleanliness ≠ representativeness. Corner: "
                "global metrics rise while a safety slice falls — model-centric celebration, data-centric alarm; gate on slices.</p>",
            ),
            sources=[L2, RULES, HUYEN],
        ),
        slide(
            "Hop 1 — label errors and slice bugs",
            p(
                "A <dfn>slice bug</dfn> is a failure concentrated on a subpopulation (night photos, dialect, rare SKU) while "
                "global metrics look fine. Label errors create false ceilings: the model matches noise."
            )
            + box(
                "example",
                "Titanic-style checklist toy",
                "<p>Binary survival labels. 8% of train labels flipped at random. A perfect model caps near 92% accuracy. "
                "Swapping from logistic regression to a huge net cannot beat the label ceiling — data fix required.</p>",
            )
            + box(
                "whatif",
                "What if global accuracy rises while a safety slice drops?",
                "<p>Model-centric celebration; data-centric alarm. Gate on slices.</p>",
            ),
            sources=[HUYEN, RULES, L2],
        ),
        slide(
            "Numerical end-to-end — data iteration vs model swap",
            p(
                "Baseline ResNet-ish encoder: accuracy 86.0%. Slice “low-light” = 71%. Path A: bigger model → 86.8% global, "
                "low-light 72%. Path B: relabel 3k low-light + add 2k new → same architecture 86.5% global, low-light 81%."
            )
            + box(
                "example",
                "Decision",
                "<p>If product cares about night UX, Path B wins despite smaller global tick. Data-centric is a priority rule, "
                "not a claim that models never matter.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m comparing counterfactuals with numbers so the philosophy becomes an engineering choice.</em></p>",
            ),
            sources=[L2, HUYEN, RULES],
        ),
        slide(
            "Playground — label ceiling calculator",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>Before I propose a bigger net, I want a back-of-envelope <em>label ceiling</em> under symmetric flip noise. "
                "This playground is not training anything — it is checking whether a reported accuracy is even plausible.</p>",
            )
            + box(
                "intuition",
                "Why a ceiling calculator",
                "<p><em>Why:</em> if noise is 8%, dreaming of 95% accuracy is usually leakage or a wrong noise story — the "
                "calculator makes that argument numeric instead of vibes.</p>",
            )
            + """<pre class="playground">
def accuracy_ceiling(noise_rate):
    # Binary labels flipped with probability noise_rate (symmetric).
    # Best expected accuracy if features are perfect ≈ 1 - noise_rate.
    return 1 - noise_rate

for noise in [0.0, 0.05, 0.08, 0.2]:
    print(f"noise={noise:.2f} -> ceiling≈{accuracy_ceiling(noise):.2f}")

# Suppose model hits 0.90 with noise 0.08 — impossible if ceiling is 0.92? wait 0.90 < 0.92 OK
# If reports 0.95 with noise 0.08, suspect leakage or wrong noise estimate.
print("reported 0.95 with noise 0.08 plausible?", 0.95 <= accuracy_ceiling(0.08) + 1e-9)
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Increase noise to 0.12 and watch “SOTA” claims squash. What if noise is asymmetric? The toy ceiling "
                "changes — still audit labels before architectures.</p>",
            ),
            sources=[HUYEN, RULES],
        ),
        slide(
            "Applications",
            p(
                "Speech, medical imaging, content moderation, autonomous driving — progress often tracks better datasets "
                "and guidelines. Course bridge: Lecture 2 data-centric section → deck 03 labeling quality."
            )
            + box(
                "def",
                "How this showed up",
                "<p>Industrial ML realized model-zoo chasing hit diminishing returns; curricula absorbed data iteration.</p>",
            ),
            sources=[L2, HUYEN, CRISP],
        ),
        slide(
            "Corner / what-if",
            p(
                "I pause after the Titanic-style table and the noise ceiling arithmetic to ask which corners flip "
                "the data-versus-model priority rule — not to declare data-centric religion, but to name when the "
                "next dollar should go to guidelines instead of a new backbone."
            )
            + box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if the architecture truly is the bottleneck (new modality)? Then a temporary model-centric push "
                "is honest — still version data and pin guidelines so the experiment is comparable.</li>"
                "<li>What if the eval set is secretly used for training decisions a hundred times? That is data-centric "
                "theater; you need a locked eval and an audit trail.</li>"
                "<li>What if label noise approaches zero but schema drift is weekly? Versioning and contracts beat "
                "another relabel campaign that mixes semantics.</li>"
                "<li>What if global accuracy rises while a safety slice falls? Leadership sees green; users on that slice "
                "see harm — slice floors belong in the data iteration card, not only in deployment gates.</li>"
                "</ul>",
            )
            + box(
                "think",
                "Walking the corners slowly",
                "<p>Warm-up: active learning collapses to one easy cluster — the loop looks busy but never samples "
                "production difficulty. Vendor taxonomy changes without a guideline version bump — agreement scores "
                "stay high while semantics drift. I write which corner would falsify my current data story before I "
                "approve architecture budget.</p>",
            )
            + box(
                "intuition",
                "Why corners sit after numeric ceilings",
                "<p><em>Happy-path data narratives hide where eval leakage and slice neglect live.</em> Corners are how "
                "I turn Lecture 2’s tips into gates: if the corner fires, the next sprint is data, not GPU.</p>",
            ),
            sources=[SCULLEY, RULES],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>Write a data-centric bug checklist for a toxicity classifier (guidelines, slices, leakage, version pins).</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>Team wants a new Transformer because accuracy stalled at 91% with ~9% estimated label noise. Argue for "
                "or against using the ceiling argument.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Ceiling ≈91% — stalled near noise limit → audit labels/slices before architecture; if noise estimate wrong, measure agreement first.</p>",
            ),
            sources=[HUYEN, L2, RULES],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>Huyen data chapters; Rules of ML Phase I; CRISP data phases; next 02c MLOps myths / tooling after pain.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Prefer systematic data/label/slice iteration with versioned contracts and eval sets; models still matter "
                "but often second.</p>",
            ),
            sources=[L2, HUYEN, RULES],
        ),
        slide(
            "Micro-quiz — data-centric",
            micro_quiz_host(
                "Ceiling arithmetic, labeling contracts, and slice thinking from Lecture 2’s data-centric thread. "
                "I hold architecture relatively fixed in my head while I answer.",
                "Can I derive the roughly ninety-two percent ceiling under eight percent symmetric label noise without "
                "invoking a bigger Transformer? Can I explain versioning guidelines as preventing silent semantic mix "
                "across training runs?",
                "Warm-up: Lifeboat feature in the Titanic exercise — post-outcome leakage. Pill inspection guideline "
                "disagreement on dust versus scratch. Nine percent estimated noise with accuracy stalled near ninety-one "
                "— suspect labels before backbone shopping.",
                "What breaks if we toss every ambiguous toxicity example? Production traffic is mostly borderline; the "
                "model never learns the region users actually hit. Eval refreshed into training decisions without lock "
                "inflates every data-centric chart.",
                "Ceiling questions want one-minus-noise intuition first. Contract questions want guideline IDs on rows. "
                "If an option promises accuracy gains only from a new architecture, I check whether the ceiling story "
                "already explains the plateau. I reread one Titanic-style bug aloud — duplicate passenger, sex encoded "
                "two ways — before I touch any quiz item about leakage.",
            ),
            sources=[HUYEN, RULES, SCULLEY],
            quiz=[
                {
                    "q": "With 8% symmetric label noise and perfect features, approx accuracy ceiling is…",
                    "choices": ["100%", "92%", "8%", "50%"],
                    "answer": "92%",
                    "why": "You cannot exceed 1 − noise if labels are wrong that often.",
                },
                {
                    "q": "Data-centric iteration primarily holds what fixed while improving datasets?",
                    "choices": [
                        "The business metric definition always",
                        "The learning algorithm / architecture (relatively)",
                        "The number of GPUs",
                        "The SLO latency",
                    ],
                    "answer": "The learning algorithm / architecture (relatively)",
                    "why": "That’s the operational meaning of data-centric loops.",
                },
                {
                    "q": "Why version labeling guidelines?",
                    "choices": [
                        "To make PDFs prettier",
                        "So dataset semantics don’t silently mix across guideline changes",
                        "Because Git forbids unversioned text",
                        "To avoid using eval sets",
                    ],
                    "answer": "So dataset semantics don’t silently mix across guideline changes",
                    "why": "Guidelines are contracts; versions make drift auditable.",
                },
                {
                    "q": "Global accuracy up, safety slice down — data-centric response?",
                    "choices": [
                        "Ship immediately",
                        "Treat as alarm; analyze slice labels/features before celebrating",
                        "Only buy more GPUs",
                        "Delete the slice from eval",
                    ],
                    "answer": "Treat as alarm; analyze slice labels/features before celebrating",
                    "why": "Slice bugs are a core data-centric concern.",
                },
            ],
        ),
    ]
    return deck("02b-data-centric", "02b · Data-centric AI", slides)
