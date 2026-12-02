"""Deep deck: 01c-genai-scale-cost — GenAI, scaling, and cost."""

from __future__ import annotations

from ._lib import DETTMERS, HUYEN, KAPLAN, L1, SRE_MLOPS, box, deck, micro_quiz_host, p, slide

SVG_COST_LEDGER = """
<figure class="media" aria-label="Training fixed cost vs inference variable cost">
<svg viewBox="0 0 720 240" width="100%" role="img">
  <rect x="40" y="50" width="200" height="140" rx="8" fill="#eef4fa" stroke="#3a5f7a"/>
  <text x="140" y="90" text-anchor="middle" font-size="14" font-weight="700">Training</text>
  <text x="140" y="120" text-anchor="middle" font-size="12">fixed ~ $2M once</text>
  <text x="140" y="145" text-anchor="middle" font-size="12">(plus retrain cycles)</text>
  <rect x="320" y="50" width="360" height="140" rx="8" fill="#f7f0e8" stroke="#8a4b2a"/>
  <text x="500" y="90" text-anchor="middle" font-size="14" font-weight="700">Inference</text>
  <text x="500" y="120" text-anchor="middle" font-size="12">variable: calls × $/call</text>
  <text x="500" y="145" text-anchor="middle" font-size="12">50M × $0.0002 = $10k/mo</text>
  <text x="500" y="170" text-anchor="middle" font-size="12">grows with users</text>
  <path d="M240 120 L320 120" stroke="#444" stroke-width="2"/>
  <text x="360" y="30" text-anchor="middle" font-size="14" font-weight="700">Cost ledger (Lecture 1 systems reading)</text>
</svg>
<figcaption>Separate fixed training from variable serving — “expensive model” is ambiguous until you say which term.</figcaption>
</figure>
"""


def build():
    slides = [
        slide(
            "Orient — GenAI progress as a systems story",
            box(
                "think",
                "What are we trying to understand?",
                "<p>Lecture 1 shifts into LLMs: they keep getting bigger; capabilities like few-shot and "
                "chain-of-thought show up at scale; training is expensive upfront; inference is cheap per call "
                "but huge in aggregate. I am not hunting for Kaplan exponents to memorize. I need the systems "
                "reading: cost, latency, capacity, and when a smaller model wins.</p>",
            )
            + p(
                "Core idea (hop 0): <dfn>GenAI scale &amp; cost</dfn> means treating compute, data, and parameters "
                "as coupled knobs whose bill appears in both training and serving — with emergent behaviors that "
                "become product requirements (longer context, higher $/request). You need this because later "
                "design decks assume cost and latency are first-class constraints, not footnotes."
            )
            + box(
                "prereq",
                "Two-hop map",
                "<ul><li><strong>Hop 1:</strong> compute/data/parameters scaling; train vs inference cost; "
                "emergent behavior as ops headache.</li>"
                "<li><strong>Hop 2:</strong> FLOPs/tokens as billable units; capacity planning; when distilled "
                "models win.</li></ul>",
            ),
            sources=[L1, KAPLAN, HUYEN],
        ),
        slide(
            "History — scaling laws enter the curriculum",
            p(
                "Kaplan et al. (2020) popularized empirical <dfn>scaling laws</dfn>: loss improves predictably as "
                "parameters, data, and compute grow (within regimes). Industry then lived the other half: GPT-3-era "
                "few-shot demos, chain-of-thought prompting papers, and OctoML-style cartoons that inference spend "
                "can dominate. Chip Huyen’s systems book and cloud SRE-on-MLOps writing treat serving efficiency "
                "as capacity planning, not a research afterthought."
            )
            + box(
                "intuition",
                "Why history here",
                "<p><em>I’m locating “bigger is better” as an empirical culture with a bill — so cost levers "
                "(quantize, distill, cache) stop sounding like anti-ML heresy.</em></p>",
            )
            + box(
                "def",
                "Glossary — distill / distillation",
                "<p>To <dfn>distill</dfn> is to train a smaller student to mimic a larger teacher "
                "(<dfn>distillation</dfn>) so serving costs and latency drop. As a systems lever it trades some "
                "capability risk for OpEx/latency headroom — measure what survives compression.</p>",
            )
            + box(
                "def",
                "Glossary — scaling law (systems reading)",
                "<p>A <dfn>scaling law</dfn> here is an empirical curve relating resources to quality. For systems "
                "design we care that the curve implies trade-offs among tokens, parameters, and serving budget — "
                "not that we re-derive exponents on an exam.</p>",
            )
            + p(
                "Lecture 1 uses that arc to motivate systems thinking across education, SE, law, healthcare: "
                "everyone hits training vs inference economics."
            ),
            sources=[KAPLAN, L1, HUYEN, SRE_MLOPS],
        ),
        slide(
            "Hop 2 — FLOPs and tokens as billable units",
            p(
                "Hop 2: before “cost,” I need units. Training bills roughly track <dfn>FLOPs</dfn> (floating-point "
                "operations) and wall-clock GPU-hours — CapEx-ish lump sums plus cluster rent. Inference bills "
                "often track <dfn>tokens</dfn> processed (prompt + generation) × price per million tokens, or "
                "GPU-seconds per request — OpEx that scales with traffic. Same hardware pool; different metering. "
                "If I mix the units, “the model is expensive” stays mushy and I optimize the wrong term."
            )
            + box(
                "example",
                "Warm-up arithmetic",
                "<p>Suppose a request uses 1.5k prompt tokens + 0.5k output = 2k tokens. At $1 / 1M tokens, "
                "one call costs $0.002. At 5M calls/month → $10,000/month — before retries, tool calls, or "
                "long-context spikes. If average tokens double, the bill doubles without any “model upgrade.” "
                "A UX change that adds a 4k system prompt is therefore a cost incident, not just a product win.</p>",
            )
            + box(
                "whatif",
                "What if we only count GPU purchase price?",
                "<p>Then we miss utilization, idle capacity, and the fact that product growth moves the inference "
                "term. CapEx ≠ OpEx story. A purchased H100 sitting at 15% utilization is still a FLOPs story "
                "you are not metering honestly.</p>",
            )
            + box(
                "intuition",
                "Why units before ledgers",
                "<p><em>Batching and caching attack GPU-seconds; prompt slimming attacks tokens; smaller models "
                "attack both. Without naming the unit, “optimize cost” is a slogan.</em></p>",
            )
            + p(
                "You need this hop because later levers (batching, caching, distillation, quantization) attack "
                "different meters — and Exam-style questions expect you to say which meter moved."
            ),
            sources=[L1, HUYEN, KAPLAN],
        ),
        slide(
            "Hop 2 — capacity planning & when smaller models win",
            p(
                "Hop 2 continued: <dfn>capacity planning</dfn> asks how many replicas, what batch size, and what "
                "p99 latency you can hold under peak QPS. A frontier model that wins a bake-off can still lose "
                "if it burns the latency SLO or the monthly budget. Distilled or specialized smaller models win "
                "when the utility function includes latency, cost, and operational complexity — not only offline "
                "quality."
            )
            + box(
                "def",
                "Glossary — distillation",
                "<p><dfn>Distillation</dfn> (verb: <dfn>distill</dfn>) trains a smaller student model to mimic a "
                "larger teacher’s outputs or internals so you keep much of the behavior at lower latency/$ per "
                "request. As a systems lever it is not free: you trade training effort and possible capability "
                "loss (especially “emergent” tool use) for serving headroom.</p>",
            )
            + box(
                "example",
                "Constraint order toy",
                "<p>Model A: quality 0.91, p99 400ms, $40k/mo. Model B: 0.87, p99 90ms, $8k/mo. Product SLO "
                "p99 &lt; 100ms and budget $15k. A is illegal before the quality debate starts. Planning says "
                "ship B (or distill A) first.</p>",
            )
            + box(
                "intuition",
                "Why this is hop-2 under GenAI",
                "<p><em>Without capacity language, “use the biggest model” is not a design — it is a wish.</em></p>",
            )
            + p(
                "Quantization (Dettmers et al. LLM.int8()) is one lever inside that planning story: fit more "
                "throughput into the same memory envelope without pretending bits are free."
            ),
            sources=[HUYEN, DETTMERS, SRE_MLOPS, L1],
        ),
        slide(
            "Warm-up — a toy cost ledger",
            box(
                "example",
                "Warm-up ledger",
                "<p>Pretend training costs <strong>$2M</strong> once. Each inference costs <strong>$0.0002</strong>. "
                "At 50M calls/month: \\(50\\times10^6 \\times 0.0002 = \\$10{,}000\\)/month. Naively, matching "
                "training spend takes on the order of \\(2\\times10^6 / 10^4 = 200\\) months (~17 years) — but "
                "real products grow users, add retries, and lengthen prompts, so inference often dominates much "
                "sooner (Lecture’s OctoML-style cartoon).</p>",
            )
            + SVG_COST_LEDGER
            + box(
                "intuition",
                "Why this step",
                "<p><em>I’m separating fixed training cost from variable serving cost so “the model is expensive” "
                "becomes a precise claim about which term.</em></p>",
            ),
            sources=[L1, HUYEN],
        ),
        slide(
            "Hop 1 — scaling intuition (without fake-deriving Kaplan)",
            p(
                "Hop 1: performance tends to improve with compute, dataset size, and parameters. I remember the "
                "shape, not memorized exponents:"
            )
            + r"\[ L \approx a N^{-\alpha} + b D^{-\beta} + \cdots \]"
            + p(
                "For systems, the point is trade-offs: more tokens vs more parameters vs more serving budget. "
                "Prompting strategy and context windows become first-class design choices when abilities appear "
                "mainly at large scale (GPT-3 few-shot; chain-of-thought figures in Lecture 1)."
            )
            + box(
                "def",
                "Glossary — emergent (operational sense)",
                "<p><dfn>Emergent behavior</dfn> here means a capability that is weak or absent at small scale and "
                "noticeably useful above some size/data regime. Operationally it becomes a product dependency: "
                "if you sell few-shot tool use, you inherited a size and latency bill.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Scaling talk without serving talk is incomplete systems literacy.</em></p>",
            ),
            sources=[L1, KAPLAN],
        ),
        slide(
            "Hop 1 — train cost vs inference cost",
            p(
                "Hop 1 claim: training is a lumpy fixed (or periodic) cost; inference is a variable cost tied to "
                "traffic. Teams that only celebrate a successful pretrain miss the monthly integral of serving. "
                "Teams that only obsess over $/token may underinvest in data/quality that would let a smaller "
                "model suffice. The systems reading is not “pick one” — it is knowing which term dominates "
                "<em>this quarter</em> and which lever moves it."
            )
            + box(
                "example",
                "Warm-up numbers — retrain + serve",
                "<p>Year-1: $2M train + 12×$10k serve = $2.12M (serve is ~5% of the year). Year-2 with 4× "
                "traffic and a $0.5M fine-tune: serve $40k/mo → $480k + fine-tune $0.5M → serve+tune ≈ $0.98M "
                "while the original pretrain is sunk. Growth flips the dominant term; “we already paid for "
                "training” stops being a strategy.</p>",
            )
            + box(
                "intuition",
                "Why the split matters",
                "<p><em>Fixed vs variable is why a demo that looks cheap at 10k calls/day becomes a budget "
                "incident at 10M. I need both axes on the same ledger.</em></p>",
            )
            + box(
                "whatif",
                "What if traffic is bursty?",
                "<p>Then capacity must cover peaks (or degrade gracefully). Average $/month hides p99 GPU "
                "saturation — classic SRE saturation signal applied to LLM serving. What if traffic is flat but "
                "prompts get 3× longer? Token metering rises with no QPS change — still an inference-cost "
                "incident.</p>",
            )
            + p(
                "Huyen’s serving chapters and SRE-on-MLOps efficiency notes are the reading bridge: treat "
                "inference like a production service with SLIs, not like a notebook cell. Distillation and "
                "caching are then judged by how they bend the variable term without deleting sold capabilities."
            ),
            sources=[L1, HUYEN, SRE_MLOPS],
        ),
        slide(
            "Hop 1 — emergent behavior as an ops headache",
            p(
                "Few-shot and chain-of-thought are cool demos — and also product requirements: longer contexts, "
                "tool use, higher latency, higher $ per request. If a capability only appears above a size "
                "threshold, “just distill everything” may delete the behavior you sold to users."
            )
            + box(
                "example",
                "Product dependency toy",
                "<p>Support bot marketed as “reasons with tools.” Distilled 1B model loses reliable tool "
                "selection; ticket deflection falls 12%. Finance loves the GPU bill; CS hates the regression. "
                "That conflict is an ops/product incident, not a leaderboard footnote.</p>",
            )
            + box(
                "intuition",
                "Why this step",
                "<p><em>Emergent demos become undeclared SLOs the moment marketing ships them.</em></p>",
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not equate “smaller is always better” with systems maturity — measure which capabilities "
                "survive compression.</p>",
            ),
            sources=[L1, KAPLAN, HUYEN],
        ),
        slide(
            "Applications — course + outside",
            p(
                "In MLSE, this deck motivates why 01b design worksheets include cost/latency, why 01d contrasts "
                "research vs production compute priorities, and why 01e talks quantization. Outside: rate limits, "
                "caching, RAG, speculative decoding, and specialist models exist because the ledger is real — "
                "education tutors, legal summarizers, clinical scribes all hit the same train/serve fork."
            )
            + box(
                "def",
                "How the idea showed up",
                "<p>Academic scaling papers → industry serving bills → curriculum that treats GenAI economics as "
                "systems design inputs (Lecture 1 arc).</p>",
            )
            + p(
                "When a stakeholder says “just call the API,” translate: which token estimate, which latency SLO, "
                "which failure mode when the vendor rate-limits, which cache key. That translation is the "
                "application of 01c."
            ),
            sources=[L1, HUYEN, SRE_MLOPS],
        ),
        slide(
            "Playground — inference ledger vs training",
            box(
                "think",
                "Orient — what this toy is asking",
                "<p>Edit traffic and prices. Watch when cumulative inference crosses training cost. Growth "
                "beats static “17-year” folklore.</p>",
            )
            + box(
                "intuition",
                "Why a ledger playground",
                "<p><em>Why:</em> 01c’s claim becomes muscle memory when a printout shows month_index where "
                "serve_cum &gt; train_cost under growth.</p>",
            )
            + """<pre class="playground">
train_cost = 2_000_000.0
price_per_call = 0.0002
calls = 50_000_000  # per month at t=0
monthly_growth = 0.08  # 8% MoM traffic growth

serve_cum = 0.0
cross = None
ledger = []
for m in range(1, 37):
    bill = calls * price_per_call
    serve_cum += bill
    ledger.append((m, bill, serve_cum))
    if cross is None and serve_cum >= train_cost:
        cross = m
    calls *= (1 + monthly_growth)
print("month | month_bill | serve_cum")
for m, bill, cum in ledger[::3]:
    print(f"{m:5d} | ${bill:10,.0f} | ${cum:12,.0f}")
print("months until serve_cum >= train:", cross)
</pre>""",
            sources=[L1, HUYEN],
        ),
        slide(
            "Corner cases & what-ifs",
            box(
                "whatif",
                "Corner / what if",
                "<ul>"
                "<li>What if you cannot spend millions on training? Shift to fine-tune / distill / RAG / vendor APIs "
                "with explicit rate-limit budgets.</li>"
                "<li>What if latency SLO is 100 ms and the big model needs 400 ms? Lecture 1 cites conversion "
                "damage from delay — you may ship a smaller model.</li>"
                "<li>What if batching raises throughput but kills p99 latency?</li>"
                "<li>What if long-context prompts 10× token bills overnight after a UX change?</li>"
                "<li>What if distillation deletes the emergent tool-use you marketed?</li>"
                "</ul>",
            )
            + p(
                "Each what-if forces a lever other than “train a better frontier model from scratch.” That is "
                "the exam skill this module is building."
            )
            + box(
                "watch",
                "Watch for",
                "<p>Do not answer cost incidents with only architecture fashion. Name units, SLOs, and which "
                "term of the ledger moved.</p>",
            ),
            sources=[L1, DETTMERS, HUYEN],
        ),
        slide(
            "Practice + sample question",
            box(
                "practice",
                "Practice",
                "<p>Name one capability that is “emergent” in the lecture sense and one that is mostly "
                "engineering (caching, rate limits, prompt templates). Say how you’d measure each — quality "
                "proxy vs latency/$ telemetry.</p>",
            )
            + box(
                "hwq",
                "Sample exam-style / HW scaffold",
                "<p>Your LLM feature blows a 100 ms latency budget. List three systems levers "
                "<em>other than</em> “train a better frontier model from scratch,” and state the trade-off "
                "each buys.</p>",
            )
            + box(
                "hwsol",
                "Sketch (try first)",
                "<p>Distill/smaller model (quality vs latency); quantize with calibration (memory/throughput vs "
                "edge-case quality); cache/RAG (freshness/complexity vs repeat-cost); speculative decoding or "
                "edge split. Each trades quality, freshness, or operational complexity.</p>",
            ),
            sources=[L1, DETTMERS, KAPLAN],
        ),
        slide(
            "Further study + takeaway",
            box(
                "sources",
                "Further study",
                "<p>Kaplan arXiv abstract; Brown GPT-3 / Wei CoT figures in Lecture 1; Dettmers LLM.int8() for "
                "efficiency; Huyen serving/cost chapters; Google SRE-on-MLOps efficiency notes. Next "
                "<strong>01d</strong>: research vs production objectives (stakeholders, latency, fairness).</p>",
            )
            + box(
                "result",
                "Takeaway",
                "<p>Cost = training + Σ inference; scale changes both capabilities and the serving bill. Design "
                "with billable units, capacity/SLOs, and explicit trades when smaller or quantized models win.</p>",
            )
            + p(
                "Portable sentence: if you cannot say which term of the ledger dominates this quarter, you do "
                "not yet have a GenAI systems plan."
            ),
            sources=[L1, KAPLAN, DETTMERS, HUYEN, SRE_MLOPS],
        ),
        slide(
            "Micro-quiz — scale & cost",
            micro_quiz_host(
                "Conceptual, numeric, and what-breaks items on GenAI economics. I separate capex training from "
                "variable inference before I click — Lecture 1’s ledger story, not slogan math.",
                "Can I restate Kaplan’s systems reading (more compute, data, parameters shift the loss curve) without "
                "pretending I memorized exponents? Can I explain why emergent few-shot or chain-of-thought can become "
                "a product requirement that distillation might delete?",
                "Mental ledger: training two million dollars once; inference zero point zero zero zero two per call; "
                "fifty million calls per month → about ten thousand dollars monthly serve — not zero because training "
                "already happened. Tokens and context windows are billing units, not decoration.",
                "What breaks if we optimize only frontier training FLOPs while p99 latency violates a hundred "
                "millisecond conversion budget? Sales promised capabilities that only appear at large scale; shrinking "
                "the model for speed without measuring those prompts silently removes the demo we sold.",
                "Separate accounting nouns — train, serve, rate limits, cache — before clicking. Numeric items want "
                "multiplication, not vibes. Any answer that treats inference as free after training gets a mental red flag.",
            ),
            sources=[L1, KAPLAN, HUYEN],
            quiz=[
                {
                    "q": "Training costs $2M once; inference is $0.0002/call at 50M calls/mo. About how much is monthly inference?",
                    "choices": [
                        "$100",
                        "$10,000",
                        "$2,000,000",
                        "$0 because training already paid",
                    ],
                    "answer": "$10,000",
                    "why": "50e6 × 0.0002 = 10,000. Serving is a separate variable term.",
                },
                {
                    "q": "Why can “just distill the frontier model” fail as a systems plan?",
                    "choices": [
                        "Distillation is illegal",
                        "Emergent capabilities you sold may disappear below a size/data regime",
                        "Smaller models cannot run on GPUs",
                        "Kaplan proved distillation always increases loss by 10×",
                    ],
                    "answer": "Emergent capabilities you sold may disappear below a size/data regime",
                    "why": "Lecture/systems reading: emergent demos become product dependencies.",
                },
                {
                    "q": "Model A wins AUROC but misses p99 latency SLO; Model B is slightly worse but in SLO. What should constraint order say?",
                    "choices": [
                        "Always ship A for science",
                        "Hard latency/budget constraints veto A until a plan recovers quality under the ceiling",
                        "Ignore SLOs for GenAI",
                        "Average latency is enough if AUROC is higher",
                    ],
                    "answer": "Hard latency/budget constraints veto A until a plan recovers quality under the ceiling",
                    "why": "Capacity planning: illegal under SLO before soft quality debate.",
                },
                {
                    "q": "A UX change doubles average tokens/request at fixed $/token and QPS. What happens to inference OpEx?",
                    "choices": [
                        "Unchanged",
                        "Roughly doubles",
                        "Goes to zero",
                        "Only training costs change",
                    ],
                    "answer": "Roughly doubles",
                    "why": "Token metering: bill tracks tokens × price; UX is a cost incident.",
                },
            ],
        ),
    ]
    return deck("01c-genai-scale-cost", "01c · GenAI, scaling, and cost", slides)
