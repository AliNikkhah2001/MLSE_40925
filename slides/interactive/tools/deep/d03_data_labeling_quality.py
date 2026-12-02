"""Deep deck: 03-data-labeling-quality — Data, labeling & quality."""

from __future__ import annotations

from ._lib import L2, CRISP, HUYEN, RULES, SCULLEY, box, deck, micro_quiz_host, p, slide

SVG_AGREE = """
<figure class="media"><svg viewBox="0 0 640 220" width="100%" role="img">
  <text x="320" y="30" text-anchor="middle" font-size="14" font-weight="700">Agreement ≠ truth</text>
  <circle cx="200" cy="120" r="70" fill="#eef4fa" stroke="#3a5f7a"/><text x="200" y="125" text-anchor="middle" font-size="12">Annotators</text>
  <circle cx="440" cy="120" r="70" fill="#f7f0e8" stroke="#8a4b2a"/><text x="440" y="125" text-anchor="middle" font-size="12">Gold / reality</text>
  <text x="320" y="200" text-anchor="middle" font-size="12">High agreement can share the same systematic bias</text>
</svg>
<figcaption>Measure agreement and gold/honeypot accuracy separately.</figcaption></figure>
"""


def build():
    slides = [
        slide(
            "Orient — when labels lie politely",
            box(
                "think",
                "What are we trying to understand?",
                "<p>We say “labeled data” as if labels were ground truth. I need agreement metrics, gold items, and "
                "guideline versioning so quality is engineered.</p>",
            )
            + p(
                "Hop 0: <dfn>Label quality</dfn> is the degree to which annotations match the intended task definition "
                "under a versioned guideline — not merely how often annotators agree. Required bridge from data-centric "
                "(02b) into train/eval (04)."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> inter-annotator agreement; gold/honeypot items; guideline versioning.</li>"
                "<li><strong>Hop 2:</strong> bias in labels; active learning skim; quality tests as CI.</li></ul>",
            ),
            sources=[HUYEN, RULES, CRISP],
        ),
        slide(
            "History — industrial labeling & QA",
            p(
                "Crowdsourcing and vendor labeling scaled datasets; quality crises followed (spam labels, underspecified "
                "guidelines). Huyen documents human-label workflows; Rules of ML urge measuring training data; CRISP-ML(Q) "
                "puts QA in the process; Sculley notes config/data issues as debt."
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Label QA is old ops knowledge; courses under-teach it relative to optimizers.</em></p>",
            ),
            sources=[HUYEN, RULES, CRISP, SCULLEY],
        ),
        slide(
            "Hop 2 — bias in labels",
            p(
                "Ask/orient: if two annotators agree, am I safe? Hop 2 says no — labels carry <dfn>annotator bias</dfn>, "
                "systematic tendencies from culture, incentives, or mushy guidelines. Agreement measures consistency; it can "
                "be high while both raters share a bias relative to the product goal or expert panel."
            )
            + box(
                "example",
                "Warm-up — toxicity dialect trap",
                "<p>Both annotators mark dialect speech as toxic 80% of the time; a gold expert panel marks 20% on the same "
                "items. Raw agreement / κ between the two workers looks fine; product harm (over-blocking a community) is "
                "large. Another toy: paid workers incentivized for speed systematically pick the majority class on ambiguous "
                "items — agreement rises, truth falls.</p>",
            )
            + SVG_AGREE
            + p(
                "I treat the SVG as a warning sticker: overlapping worker blobs ≠ overlap with “intended task.” <em>Why</em> "
                "this hop under labeling quality: without bias language, teams ship honeypots that only check consistency with "
                "a biased teacher. Gold panels need diversity of expertise; guideline examples must cover contested edge cases, "
                "not only adjectives like “be fair.”"
            )
            + box(
                "intuition",
                "Why agreement can lie politely",
                "<p><em>Shared bias is invisible to pairwise agreement — you need gold (or a thoughtfully composed panel) "
                "to see it.</em></p>",
            )
            + box(
                "whatif",
                "What if the gold panel shares the same bias?",
                "<p>Then you need contestability: appeals, multi-disciplinary review, slice audits on impacted groups. What "
                "if generative models label at scale? Teachers can share bias too — audits still apply. Corner: ε→0 ambiguous "
                "items → IAA collapses unless guidelines grow concrete examples; forcing agreement without clarity encodes "
                "whoever is loudest.</p>",
            ),
            sources=[HUYEN, RULES],
        ),
        slide(
            "Hop 2 — active learning skim + quality as CI",
            p(
                "<dfn>Active learning</dfn> (skim): choose which examples to label next (e.g. model uncertainty) to save "
                "budget — still needs quality controls. <dfn>Quality tests as CI</dfn>: honeypot accuracy thresholds block "
                "dataset merges like unit tests block code merges."
            )
            + box(
                "whatif",
                "What if active learning queries only one cluster?",
                "<p>Label budget concentrates; slices starve. Diversity constraints belong in the policy.</p>",
            ),
            sources=[HUYEN, CRISP, RULES],
        ),
        slide(
            "Hop 1 — inter-annotator agreement",
            p(
                "<dfn>Inter-annotator agreement</dfn> (IAA) measures how often annotators match (percent agreement, Cohen’s "
                "κ, etc.). High IAA ≠ correctness; low IAA signals ambiguous guidelines or hard items."
            )
            + box(
                "example",
                "Numeric toy",
                "<p>Two annotators, 100 items. Agree on 90. Raw agreement=0.90. If class balance is 90/10 and both always "
                "predict majority, chance agreement is high — κ adjusts for chance. For class: remember raw agreement can "
                "mislead; still compute both.</p>",
            )
            + box(
                "def",
                "Glossary — Cohen’s κ (intuition)",
                "<p><dfn>Cohen’s κ</dfn> ≈ (agreement − chance agreement)/(1 − chance agreement). κ=1 perfect; κ≈0 chance-level.</p>",
            ),
            sources=[HUYEN, RULES],
        ),
        slide(
            "Hop 1 — gold / honeypot items + guideline versions",
            p(
                "<dfn>Gold items</dfn>: expert-labeled probes. <dfn>Honeypots</dfn>: hidden gold mixed into queues to score "
                "workers. Guideline versions pin semantics."
            )
            + box(
                "example",
                "Changelog toy",
                "<p>v1.2: “sarcasm about a group ≠ hate.” v1.3 flips. Dataset notes must record which rows used which "
                "version; otherwise training mixes tasks.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Gold measures truthfulness; agreement measures consistency; versions measure time.</em></p>",
            ),
            sources=[HUYEN, CRISP, SCULLEY],
        ),
        slide(
            "Numerical — agreement vs gold accuracy",
            p(
                "100 honeypots. Worker A: 92/100 gold correct, agrees with B on 88/100. Worker B: 70/100 gold, agrees with "
                "A on 88/100. Pair agreement looks OK; B fails gold QA."
            )
            + box(
                "example",
                "Decision rule",
                "<p>Ship filter: gold ≥ 85% and pairwise agreement ≥ 80% on overlap. A passes; B rejected/retrained. "
                "Using agreement alone would keep B.</p>",
            ),
            sources=[HUYEN, RULES],
        ),
        slide(
            "Playground — raw agreement and a caution flag",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>I want to feel how raw agreement can look “great” when both annotators always pick the majority class. "
                "This is not a full κ library — it is a caution flag before I trust agreement-alone QA.</p>",
            )
            + box(
                "intuition",
                "Why print agreement next to gold",
                "<p><em>Why:</em> the module’s punchline is agreement≠truth. Watching 1.00 agreement with awful gold accuracy "
                "makes that stick harder than a definition box.</p>",
            )
            + """<pre class="playground">
import random
random.seed(0)
n = 100
# Majority-class annotators on 90/10 data
truth = [1]*10 + [0]*90
a = [0]*100  # always majority
b = [0]*100
agree = sum(x==y for x,y in zip(a,b))/n
print("raw agreement always-majority:", agree)
# Gold accuracy vs truth
print("A gold acc:", sum(x==y for x,y in zip(a,truth))/n)

# More realistic: correlate with truth + noise
def noisy(p_correct=0.9):
    out=[]
    for t in truth:
        out.append(t if random.random()<p_correct else 1-t)
    return out
A, B = noisy(0.92), noisy(0.70)
print("A gold", sum(x==y for x,y in zip(A,truth))/n, "B gold", sum(x==y for x,y in zip(B,truth))/n)
print("A↔B agree", sum(x==y for x,y in zip(A,B))/n)
</pre>"""
            + box(
                "whatif",
                "Try / what-if",
                "<p>Compare always-majority agreement to the noisy A/B pair. What if you only gated on A↔B agree? Worker B "
                "could slip through — that is why gold belongs in CI.</p>",
            ),
            sources=[HUYEN],
        ),
        slide(
            "Applications",
            p(
                "Moderation, medical imaging second reads, map features, speech transcription — all live/die on label QA. "
                "Course: systems foundation inferred from Lecture 2 / Huyen; feeds eval gates."
            )
            + box(
                "def",
                "How this showed up",
                "<p>At-scale annotation industry + model sensitivity to noise → QA tooling and guideline engineering.</p>",
            ),
            sources=[HUYEN, L2, CRISP],
        ),
        slide(
            "Corner / what-if",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if experts disagree on gold? Task underspecified — fix guideline before hiring more raters.</li>"
                "<li>What if honeypots leak to workers? Scores inflate; rotate/refresh gold.</li>"
                "<li>What if ε→0 disagreement but product still fails? Bias shared across annotators.</li>"
                "</ul>",
            ),
            sources=[HUYEN, RULES, SCULLEY],
        ),
        slide(
            "Practice + sample",
            box(
                "practice",
                "Practice",
                "<p>Draft a 5-line guideline changelog entry and a honeypot policy for spam vs ham.</p>",
            )
            + box(
                "hwq",
                "Sample",
                "<p>Why can 90% agreement coexist with unacceptable label bias? Give a numeric sketch.</p>",
            )
            + box(
                "hwsol",
                "Sketch",
                "<p>Shared bias vs gold (e.g. both 88% agree, gold 60%); report gold separately.</p>",
            ),
            sources=[HUYEN, RULES],
        ),
        slide(
            "Further + takeaway",
            box(
                "sources",
                "Further",
                "<p>Huyen labeling chapters; Rules of ML; CRISP QA; next 04 train/eval/monitor.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Engineer label quality with guidelines-as-versions, gold/honeypots, and agreement — never equate "
                "agreement with truth.</p>",
            ),
            sources=[HUYEN, CRISP, RULES, L2],
        ),
        slide(
            "Micro-quiz — labeling quality",
            micro_quiz_host(
                "Agreement versus gold truth, worker quality gates, and guideline version pins — module 03 "
                "operationalizes Lecture 2’s labeling loop. Majority vote is not oracle.",
                "Can I explain why high inter-annotator agreement might still miss product truth — shared bias, "
                "ambiguous rules? Can I read a gold-panel table and say who fails an eighty-five percent gold gate "
                "even when pairwise agreement looks decent?",
                "Warm-up: seventy agreements, thirty disagreements, twenty senior-marked ambiguous — blind majority "
                "vote invents false certainty. Schema tests catch age two fifty and negative fares; guideline vNext "
                "mid-week without relabel queues mixes semantics in one snapshot.",
                "What breaks if we optimize agreement percentage while never auditing against gold? We train to "
                "crowd folklore. Tossing all hard examples removes the production difficulty distribution the monitor "
                "will later scream about.",
                "Quality items want contract vocabulary — guideline_id, gold set, affected-row query. If a choice "
                "equates agreement with truth, I say why out loud, then click. One breath on chargeback-delayed fraud "
                "labels: immediate deploy gates need proxies because the gold score arrives weeks later.",
            ),
            sources=[HUYEN, RULES],
            quiz=[
                {
                    "q": "High inter-annotator agreement primarily indicates…",
                    "choices": [
                        "Labels match product truth",
                        "Annotators are consistent with each other (possibly shared bias)",
                        "Model AUROC is high",
                        "Guidelines are unnecessary",
                    ],
                    "answer": "Annotators are consistent with each other (possibly shared bias)",
                    "why": "Agreement ≠ gold truth.",
                },
                {
                    "q": "Worker A gold 92%, B gold 70%, A↔B agree 88%. Who fails a 85% gold gate?",
                    "choices": ["Only A", "Only B", "Both", "Neither"],
                    "answer": "Only B",
                    "why": "Gold gate catches B despite decent agreement.",
                },
                {
                    "q": "Why pin guideline versions on dataset rows?",
                    "choices": [
                        "Decorative PDF metadata",
                        "So semantics don’t silently mix across instruction changes",
                        "To improve GPU utilization",
                        "Because κ requires Git",
                    ],
                    "answer": "So semantics don’t silently mix across instruction changes",
                    "why": "Versioned contracts keep tasks identifiable.",
                },
                {
                    "q": "Honeypots in a labeling queue are mainly for…",
                    "choices": [
                        "Decorating dashboards",
                        "Hidden quality probes scoring workers/vendors",
                        "Replacing training data",
                        "Training the model directly",
                    ],
                    "answer": "Hidden quality probes scoring workers/vendors",
                    "why": "QA instrumentation.",
                },
            ],
        ),
    ]
    return deck("03-data-labeling-quality", "03 · Data, labeling & quality what-ifs", slides)
