"""Deep deck: 01e-code-data-efficiency — Code↔data coupling & efficiency."""

from __future__ import annotations

from ._lib import DETTMERS, HUYEN, L1, ML_MON, SCULLEY, box, deck, micro_quiz_host, p, slide

SVG_COUPLING = """
<figure class="media" aria-label="Code and data co-evolve">
<svg viewBox="0 0 720 240" width="100%" role="img">
  <rect x="60" y="60" width="220" height="120" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="170" y="110" text-anchor="middle" font-size="14" font-weight="700">Code / features</text>
  <text x="170" y="140" text-anchor="middle" font-size="12">last_N_days = 7 → 14</text>
  <rect x="440" y="60" width="220" height="120" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="550" y="110" text-anchor="middle" font-size="14" font-weight="700">Data / snapshots</text>
  <text x="550" y="140" text-anchor="middle" font-size="12">train still on 7-day semantics</text>
  <path d="M280 120 L440 120" stroke="#a33" stroke-width="3"/>
  <text x="360" y="100" text-anchor="middle" font-size="12" fill="#a33">skew</text>
  <text x="360" y="210" text-anchor="middle" font-size="13">Git diff on code ≠ versioned meaning of data</text>
</svg>
<figcaption>Feature definition drift without snapshot rebuild → training–serving skew without a crash.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — code and data refuse to separate",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Traditional software separates code and data. Lecture 1 says ML systems couple them: we must "
                "test and version data too. Separately: quantization is how SysML fits big models into "
                "memory/latency — naive INT8 can wreck accuracy. I need both stories as one operability theme.</p>",
            )
            + p(
                "Core idea (hop 0): <dfn>code↔data coupling</dfn> means feature logic and datasets co-evolve; "
                "Git diffs alone cannot validate meaning. Efficiency levers like <dfn>quantization</dfn> change "
                "representation under the same coupling constraints. You need this before MLOps tools or poisoning "
                "talk becomes concrete."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> data deps harder than code deps; feature/code co-evolution; "
                "quantization for efficiency.</li>"
                "<li><strong>Hop 2:</strong> training–serving skew; schema/versioning; poisoning as integrity threat.</li></ul>",
            ),
            sources=[L1, SCULLEY, DETTMERS, HUYEN],
        ),
        slide(
            "History — Sculley deps, skew docs, int8 papers",
            p(
                "Sculley et al. (2015) argued unstable data dependencies cost more than many code dependencies: "
                "entanglement, underchecked inputs, and silent changes. Google’s production ML monitoring material "
                "names training–serving skew types (including feature-engineering mismatch). Dettmers et al. "
                "LLM.int8() (2022) made mixed-precision outlier-aware quantization a practical serving story for "
                "large Transformers. Lecture 1 places coupling slides next to efficiency slides on purpose."
            )
            + box(
                "intuition",
                "Why history binds the two halves",
                "<p><em>Coupling is about correctness under change; quantization is about fitting under "
                "constraints — both are operability, not fashion.</em></p>",
            )
            + box(
                "def",
                "Glossary — data dependency",
                "<p>A <dfn>data dependency</dfn> is a reliance on an external table, stream, label source, or "
                "feature definition whose silent change alters model behavior without a failing unit test.</p>",
            )
            + p(
                "Huyen’s lifecycle chapters treat versioned data/features as first-class artifacts beside code."
            ),
            sources=[SCULLEY, ML_MON, DETTMERS, HUYEN, L1],
        ),
        slide(
            "Hop 2 — training–serving skew",
            p(
                "Hop 2: <dfn>training–serving skew</dfn> happens when the features (or labels) used at training "
                "time disagree with what production computes at serve time — different code paths, different "
                "default fills, different clocks, or different feature definitions. Nothing crashes; predictions "
                "quietly rot."
            )
            + box(
                "example",
                "Warm-up skew",
                "<p>Train fills missing <code>age</code> with mean 40. Serve drops missing as 0. On a slice with "
                "20% missing ages, served inputs are systematically younger → slice accuracy craters while global "
                "metrics barely move.</p>",
            )
            + box(
                "whatif",
                "What if train and serve share one library?",
                "<p>Better — still version the library with the model and test parity on fixtures. Shared code "
                "with divergent configs can reintroduce skew.</p>",
            )
            + p(
                "You need this hop because “version data” talk is really “prevent skew and unreproducible "
                "meaning.”"
            ),
            sources=[ML_MON, SCULLEY, L1, HUYEN],
        ),
        slide(
            "Hop 2 — schema/versioning & poisoning integrity",
            p(
                "Hop 2 continued: <dfn>schema/versioning</dfn> means pinning dataset IDs, feature definitions, "
                "and guideline versions so “what trained this model?” is answerable. <dfn>Data poisoning</dfn> "
                "is an integrity threat: adversaries (or careless pipelines) insert points that steer models or "
                "plant backdoors. Schema-valid rows can still be malicious — validation is not only types."
            )
            + box(
                "example",
                "Version pin vignette",
                "<p>Label batch <code>labels@2024-11-02</code> + guideline <code>v1.3</code> + feature set "
                "<code>fs@7d</code> → model <code>m-184</code>. Without pins, a 14-day feature “improvement” "
                "rebuilds nothing and serving skews against m-184’s expectations.</p>",
            )
            + box(
                "intuition",
                "Why poisoning sits under hop-2",
                "<p><em>Integrity is a prerequisite for trusting versioned data; otherwise versions record the "
                "poisoned world faithfully.</em></p>",
            )
            + p(
                "Lecture 1’s poisoning/backdoor sketches are the security boundary reminder beside DVC-style "
                "tooling motivations."
            ),
            sources=[L1, SCULLEY, HUYEN],
        ),
        slide(
            "Warm-up — a one-line feature change",
            box(
                "example",
                "Warm-up",
                "<p>Feature: <code>active_user = last_7_days</code>. Someone “improves” it to 14 days in the "
                "pipeline but doesn’t rebuild training snapshots. Yesterday’s model still expects 7-day semantics; "
                "today’s traffic uses 14-day. Nothing crashes. Predictions quietly rot — the time-travel / "
                "training–serving skew story Lecture 1 points at (Tecton “Back to the Future” theme).</p>",
            )
            + SVG_COUPLING
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m making coupling visceral: a one-line semantic change is a data event, not only a "
                "code review comment.</em></p>",
            ),
            sources=[L1, ML_MON, SCULLEY],
        ),
        slide(
            "Hop 1 — data dependencies harder than code deps",
            p(
                "Hop 1 (Sculley): unstable data dependencies are often costlier than code dependencies because "
                "they fail silently, entangle consumers, and lack the cultural tooling Git gave source. Lecture "
                "questions: how do we validate data? test feature usefulness? detect distribution change? detect "
                "bad changes without labels? detect malicious data?"
            )
            + box(
                "example",
                "Silent null join",
                "<p>A warehouse join starts dropping 8% of keys after an upstream key format change. Unit tests "
                "on the trainer still pass on a cached sample. Production scores a biased subpopulation. Diff "
                "tools on Python files show nothing relevant.</p>",
            )
            + box(
                "def",
                "Glossary — entanglement",
                "<p><dfn>Entanglement</dfn> (Sculley) is when improving or changing one signal unexpectedly "
                "changes others because models and features are statistically coupled — correction cascades.</p>",
            )
            + box(
                "intuition",
                "Why this hop-1 claim",
                "<p><em>Line diffs don’t scale to huge datasets; naive copies are expensive; merges are messy — "
                "hence later DVC/feature-store talk.</em></p>",
            ),
            sources=[SCULLEY, L1, HUYEN],
        ),
        slide(
            "Hop 1 — feature/code co-evolution",
            p(
                "Features are code that manufactures data. When feature code evolves, datasets and models must "
                "co-evolve or skew appears. That is why “config as code” and feature registries exist: to make "
                "the co-evolution reviewable. Undeclared consumers of a feature (Sculley) make co-evolution "
                "politically hard — someone scrapes your score with yesterday’s meaning."
            )
            + box(
                "example",
                "Co-evolution checklist",
                "<p>Change N: 7→14. Required artifacts: updated definition doc; rebuilt training snapshot; parity "
                "test; model retrain or explicit “old model incompatible” flag; consumer notification. Missing "
                "any one → partial rollout landmine.</p>",
            )
            + box(
                "whatif",
                "What if PII cannot be versioned in the clear?",
                "<p>Version hashes, aggregates, access-controlled snapshots — still version meaning, not only "
                "rows in a laptop folder.</p>",
            )
            + p(
                "Google monitoring docs’ feature-engineering mismatch is exactly this co-evolution failure mode."
            ),
            sources=[SCULLEY, ML_MON, HUYEN, L1],
        ),
        slide(
            "Hop 1 — quantization without magic",
            p(
                "FP32 is comfortable; INT8 is smaller/faster. Naive min-max scaling with outliers wastes bins: "
                "bulk weights get coarse steps. Outlier-aware mixed precision (LLM.int8() in Lecture 1 / Dettmers) "
                "keeps sensitive channels in higher precision. The OOM meme (new weights → rent A100s → still OOM) "
                "is the systems punchline: efficiency work is part of design, not a homework afterthought."
            )
            + box(
                "example",
                "Toy numeric",
                "<p>Most weights in \\([-10,10]\\), a few at \\(\\pm 60\\). One global 8-bit scale dominated by "
                "outliers → step size ~120/255 ≈ 0.47 on the bulk range that “wanted” ~20/255 ≈ 0.08. Mixed "
                "precision isolates outliers so the bulk keeps finer steps.</p>",
            )
            + box(
                "def",
                "Glossary — quantization",
                "<p><dfn>Quantization</dfn> maps higher-precision tensors to fewer bits for memory/bandwidth/speed, "
                "with calibration so accuracy loss stays acceptable on realistic inputs.</p>",
            )
            + box(
                "intuition",
                "Why quantization is hop-1 here",
                "<p><em>It is an efficiency lever under the same operability theme as coupling — making the "
                "system fit constraints without silent correctness loss.</em></p>",
            ),
            sources=[DETTMERS, L1, HUYEN],
        ),
        slide(
            "Applications — contracts, stores, serving stacks",
            p(
                "Course bridge: 02c feature stores / parity tests; 03 labeling contracts; 04 monitoring for skew; "
                "05 versioned deploys. Industry: data contracts, canaries, quantization-aware serving. Coupling "
                "slides sit next to efficiency slides in Lecture 1 because both make the whole system operable "
                "under change and resource limits."
            )
            + box(
                "practice",
                "Application drill",
                "<p>Name one coupling control (parity test, dataset ID pin) and one efficiency control "
                "(int8 calibration set) for a system you know — or invent a plausible fraud scorer.</p>",
            )
            + p(
                "When someone says “we’ll just retrain,” ask whether feature semantics and snapshots are pinned — "
                "retrain on skewed semantics amplifies the bug."
            ),
            sources=[L1, HUYEN, ML_MON, DETTMERS],
        ),
        slide(
            "Playground — int8 scale vs outliers",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>Compare uniform 8-bit step size with vs without outlier isolation. See how outliers coarsen "
                "the bulk grid — the Dettmers intuition in arithmetic.</p>",
            )
            + box(
                "intuition",
                "Why this playground",
                "<p><em>Why:</em> quantization stops being magic when step sizes print as numbers you can argue "
                "about in a design review.</p>",
            )
            + """<pre class="playground">
import statistics as stats
weights = [-8, -3, -1, 0.5, 2, 4, 7, 9, 60, -55]  # two outliers
lo, hi = min(weights), max(weights)
step_naive = (hi - lo) / 255
bulk = [w for w in weights if abs(w) < 20]
lo_b, hi_b = min(bulk), max(bulk)
step_bulk = (hi_b - lo_b) / 255
print(f"naive range [{lo}, {hi}] step≈{step_naive:.3f}")
print(f"bulk  range [{lo_b}, {hi_b}] step≈{step_bulk:.3f}")
print(f"coarsening factor≈{step_naive/step_bulk:.1f}× on bulk")
# pretend mixed: outliers kept fp16, bulk int8
print("mixed policy: outliers→hi-prec, bulk→int8 with step", round(step_bulk, 3))
print("mean |w| bulk:", round(stats.mean(abs(x) for x in bulk), 2))
</pre>""",
            sources=[DETTMERS, L1],
        ),
        slide(
            "Corner cases & what-ifs",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if you quantize without calibrating on realistic prompts?</li>"
                "<li>What if PII cannot be versioned in the clear — hashes/aggregates?</li>"
                "<li>What if poisoned rows look schema-valid?</li>"
                "<li>What if feature stores exist but parity tests were never written?</li>"
                "<li>What if undeclared consumers keep calling a deprecated 7-day feature?</li>"
                "</ul>",
            )
            + p(
                "Corners connect integrity, skew, and efficiency: each is a silent failure mode that unit tests "
                "on model code alone will miss."
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not treat “passed CI on trainer” as evidence of serve-time feature parity or calibrated "
                "quantization.</p>",
            ),
            sources=[L1, SCULLEY, ML_MON, DETTMERS],
        ),
        slide(
            "Practice + sample question",
            box(
                "practice",
                "Practice",
                "<p>(1) Write two checks before merging a new labeling batch. (2) Write one parity assertion for "
                "a feature shared by train and serve. (3) Name one quantization calibration mistake.</p>",
            )
            + box(
                "hwq",
                "Sample exam-style / HW scaffold",
                "<p>Why isn’t Git enough for ML data/features? Give a time-travel vignette and name two "
                "artifacts you would version beside code. Then explain how naive INT8 can hurt accuracy using "
                "the outlier story.</p>",
            )
            + box(
                "hwsol",
                "Sketch (try first)",
                "<p>Semantic feature change without snapshot → skew; version dataset IDs + feature defs + "
                "guideline versions; naive global scale wastes bins on outliers → use outlier-aware / calibrated "
                "quantization (Dettmers).</p>",
            ),
            sources=[L1, SCULLEY, DETTMERS, HUYEN],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further study",
                "<p>Sculley § data dependencies; Google production ML monitoring (skew); Dettmers LLM.int8(); "
                "Huyen data/feature lifecycle; Lecture 1 coupling + efficiency slides. Next lifecycle modules "
                "<strong>02a–02c</strong> turn coupling into process and tooling maturity.</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Code and data co-evolve — pin meaning, test parity, treat poisoning as integrity. Efficiency "
                "levers like quantization need calibration; silent skew is the default failure without contracts.</p>",
            )
            + p(
                "Portable sentence: if feature semantics can change without a dataset/model version bump, you "
                "are volunteering for skew."
            ),
            sources=[L1, SCULLEY, ML_MON, DETTMERS, HUYEN],
        ),
        slide(
            "Micro-quiz — coupling & efficiency",
            micro_quiz_host(
                "Skew, versioning, poisoning, and quantization arithmetic — the Lecture 1 coupling thread plus "
                "efficiency under memory pressure. Silent failures count as much as crashes here.",
                "Can I tell the last-seven-days versus fourteen-days feature vignette without saying “skew” until "
                "I explain the semantic mismatch? Can I paraphrase why Sculley-style data dependencies hurt more than "
                "code deps — silent drift, entangled consumers, weak cultural tooling?",
                "Warm-up: pipeline quietly changes active_user from seven-day to fourteen-day windows; training "
                "snapshots still encode seven-day meaning; nothing exceptions. Outlier weights at plus or minus sixty "
                "dominate a naive eight-bit scale — bulk weights get coarse bins.",
                "What breaks if we cast a seventy-billion parameter model to int8 without calibration on realistic "
                "prompts? Accuracy collapses on tail tokens while benchmarks on cherry-picked sentences still look fine. "
                "Poisoned rows that pass schema checks still steer the decision boundary.",
                "Coupling questions want stories where the service stays up but predictions rot. Quantization items "
                "want outlier-aware mixed precision intuition, not “smaller equals free.” I picture the OOM meme: "
                "new weights, rent accelerators, still OOM — efficiency belongs in the design card, not a Friday panic.",
            ),
            sources=[L1, SCULLEY, ML_MON, DETTMERS],
            quiz=[
                {
                    "q": "Feature last_7_days “improved” to 14 days in serve without rebuilding train snapshots. Main issue?",
                    "choices": [
                        "Git merge conflict",
                        "Training–serving skew / semantic drift without crash",
                        "Proof that INT8 is required",
                        "AUROC becomes undefined",
                    ],
                    "answer": "Training–serving skew / semantic drift without crash",
                    "why": "Classic coupling vignette from Lecture 1 / monitoring skew docs.",
                },
                {
                    "q": "Why do Sculley-style arguments say data dependencies can cost more than code deps?",
                    "choices": [
                        "Because SQL is slower than Python",
                        "Because they often fail silently, entangle consumers, and lack Git-like cultural tooling",
                        "Because GPUs ignore data",
                        "Because benchmarks forbid data versioning",
                    ],
                    "answer": "Because they often fail silently, entangle consumers, and lack Git-like cultural tooling",
                    "why": "Hidden Technical Debt — unstable data deps.",
                },
                {
                    "q": "Naive global INT8 scaling with large outliers mainly hurts how?",
                    "choices": [
                        "It deletes the Git repo",
                        "Outliers stretch the scale so bulk weights get coarse quantization steps",
                        "It always improves accuracy",
                        "It removes the need for calibration forever",
                    ],
                    "answer": "Outliers stretch the scale so bulk weights get coarse quantization steps",
                    "why": "Dettmers/Lecture toy: outlier-aware mixed precision motivation.",
                },
                {
                    "q": "Schema-valid labeling rows can still be a systems threat when…",
                    "choices": [
                        "They use UTF-8",
                        "They are poisoned / backdoored while looking well-typed",
                        "They are versioned",
                        "They are small",
                    ],
                    "answer": "They are poisoned / backdoored while looking well-typed",
                    "why": "Poisoning as integrity threat beyond schema checks.",
                },
            ],
        ),
    ]
    return deck("01e-code-data-efficiency", "01e · Code↔data coupling & efficiency", slides)
