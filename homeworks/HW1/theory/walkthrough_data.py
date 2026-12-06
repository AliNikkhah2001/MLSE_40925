# -*- coding: utf-8 -*-
"""Detailed walkthrough content for MLSE 40925 HW1 theory."""

COURSE = r'''MLSE 40925 — Machine Learning Systems Engineering'''
HW = r'''Homework 1'''
TERM = r'''Fall 1405 (2026)'''
INTRO = r'''This walkthrough is for the MLSE theory homework on **opportunity review** (Part I) and **analysis** (Part II). I write like I'm slightly behind in the course: restate each question, do a tiny numeric warm-up, then derive the answer with *why* notes, corner cases, and a boxed takeaway. Open the official PDF side by side: every assumption below is the one the problem lets us make.'''

PROBLEMS = [
    {
        'num': 1,
        'title': r'''New ranking model rollout''',
        'points': r'''17''',
        'setup': r'''A travel site tested a new hotel-ranking model. Offline replay on held-out data (not used in training) raised ROC AUC from $0.80$ to $0.84$. In an online experiment, each of $200{,}000$ visitors is randomized to group $A$, $B$, or $C$ ($100{,}000$ / $100{,}000$ / $100{,}000$). Everyone sees the same prices and hotel availability; only ranking latency and model differ. Group $A$ uses the production model with normal latency. Group $B$ keeps the production model but adds the same extra latency applied to $C$. Group $C$ runs the new model with that extra latency. North-star online metric: booking conversion = (guests who completed a booking in their arm) / (guests in that arm).''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Booking rates and paired differences''',
                'question': r'''Compute the booking rate in each arm. Write $B-A$, $C-B$, and $C-A$ in percentage points (pp). Say which arm change each difference measures. With the active delay in place, decide whether to roll out the new model and discuss experimental ambiguity and product impact.''',
                'asking': r'''I am not being asked for offline AUC again — I need the three online booking rates from completed bookings divided by arm size, then compare arms in pp and tie each gap to what actually changed between those arms.''',
                'example': r'''Warm-up: if $5{,}000$ bookings out of $100{,}000$ visitors, the rate is $5{,}000/100{,}000=5\%$. Percentage points subtract percents: $5.0\%-4.8\%=0.2$ pp, not a $4\%$ relative change.''',
                'steps': [
                    {
                        'text': r'''Booking rate in arm $g$ is $\widehat r_g=\dfrac{\#\text{bookings in }g}{\#\text{visitors in }g}$. Here $\widehat r_A=5{,}000/100{,}000=5.0\%$, $\widehat r_B=4{,}800/100{,}000=4.8\%$, $\widehat r_C=4{,}950/100{,}000=4.95\%$.''',
                        'why': r'''The table counts bookings and visitors in each arm — rate is a proportion, not the offline ranking score.''',
                    },
                    {
                        'text': r'''Paired differences in pp: $B-A=4.8-5.0=-0.2$ pp (production vs.\ production plus latency); $C-B=4.95-4.8=+0.15$ pp (new model vs.\ latency-matched production); $C-A=4.95-5.0=-0.05$ pp (new model with latency vs.\ baseline production).''',
                        'why': r'''Each difference isolates one change: $B-A$ is delay only on the old model; $C-B$ is model swap at equal latency; $C-A$ stacks model gain and delay hurt.''',
                    },
                    {
                        'text': r'''With current extra latency on $C$ and $B$, I would not full-roll the new model yet: $C$ still trails $A$ by $0.05$ pp overall, and $C-B=+0.15$ pp shows ranking helped but latency tax is material. Offline AUC $\uparrow$ does not license launch without an online win on the business metric.''',
                        'why': r'''Holding delay fixed is necessary to read $C-B$ as model quality; ignoring delay would confound ranking with UX friction.''',
                    },
                    {
                        'text': r'''Ambiguity: one split gives a point estimate, not a confidence interval — a few pp moves are routine noise at $10^5$ users unless tested. Multiple comparisons across three arms inflate false-discovery risk. Product owners may weigh revenue per booking, tail latency, and segment lift beyond this aggregate table.''',
                        'why': r'''A cautious rollout still needs guardrail stats, not just directional arrows on a single week.''',
                    },
                ],
                'corner': r'''If $B$ and $C$ had identical latency but $C$ still lost to $A$, I could blame model harm directly; here latency is deliberately woven in, so “launch” is not free even when offline AUC rose.''',
                'final': r'''Rates: $A=5.0\%$, $B=4.8\%$, $C=4.95\%$; gaps $B-A=-0.2$ pp, $C-B=+0.15$ pp, $C-A=-0.05$ pp. Recommendation with active delay: cautious — optimize latency or re-run at matched speed before full rollout.''',
            },
            {
                'id': r'''b''',
                'title': r'''Latency vs conversion and what to log''',
                'question': r'''A teammate blames conversion for waiting time. Which table comparison isolates delay? What events should be logged end-to-end and which arms compared? How much does offline AUC help choose the online experiment?''',
                'asking': r'''I need to separate “slow UI hurts bookings” from “better ranking helps bookings,” then design logging so I can rebuild funnels and compare apples-to-apples arms.''',
                'example': r'''Warm-up: if every arm were equally fast, only model weights differ; here $B$ is artificially slowed production, so $B$ vs $A$ is a pure latency experiment on the same ranker.''',
                'steps': [
                    {
                        'text': r'''Latency isolation uses $B$ vs $A$: same production model, added delay on $B$. Model isolation at matched delay uses $C$ vs $B$.''',
                        'why': r'''$C$ vs $A$ mixes both effects — fine as a net product read, wrong for blaming only the ranker.''',
                    },
                    {
                        'text': r'''Better overall ranking prediction does not automatically lift booking rate once users wait — $B-A=-0.2$ pp shows delay alone can move the north star. So blaming “conversion” without fixing latency stacks two levers.''',
                        'why': r'''Offline AUC measures ranking quality on fixed impressions; online conversion includes search abandonment driven by delay.''',
                    },
                    {
                        'text': r'''Log per visitor (or session): arm id, experiment exposure timestamp, rank request start/end, server and client latency percentiles, impression list, click/hold/booking funnel events, and completion within the arm’s cookie window. Compare $B$ vs $A$ on time-to-first-action and booking; compare $C$ vs $B$ on ranking-driven clicks holding delay distribution similar.''',
                        'why': r'''Without timestamps aligned to exposure, I cannot attribute a booking to the ranking path that produced the impression.''',
                    },
                    {
                        'text': r'''Offline AUC on historical logs is a screen for which model enters the online test — it is weak alone because of position bias, support shift, and missing latency. Use it to shortlist, not to sign off launch.''',
                        'why': r'''The problem statement already moved from $0.80\to0.84$ offline; the online table is where the business signs off.''',
                    },
                ],
                'corner': r'''If $C$ matched $A$ latency in production, I would rerun this analysis — the homework forces extra delay on $B$ and $C$, so logging must capture queue depth, not just model scores.''',
                'final': r'''Use $B-A$ for latency; $C-B$ for model at matched delay. Log full funnel plus latency. Treat offline AUC as pre-filter only.''',
            },
            {
                'id': r'''c''',
                'title': r'''Counterfactual: new model as fast as group $A$''',
                'question': r'''Suppose engineering speeds the new model to group-$A$ latency without changing result order. Redesign the experiment (arms and sizes). Which headline difference becomes meaningful? Why is ranking uplift harder to measure with less latency change?''',
                'asking': r'''I am imagining a clean A/B: fast production vs fast new model, so the estimand is model effect without the engineered delay confounder.''',
                'example': r'''Warm-up: shrink latency on $C$ toward $A$ and drop the artificial slow arm $B$ if the product question is only “ship new ranker?”''',
                'steps': [
                    {
                        'text': r'''New design: randomize visitors $50/50$ between $A$ (production, current latency) and $C'$ (new model, latency engineered to match $A$). Optionally keep a small $B$ holdout only if latency SLAs are still in doubt.''',
                        'why': r'''Removing the slow-production arm simplifies the story if leadership only needs ship/no-ship.''',
                    },
                    {
                        'text': r'''The headline contrast becomes $C'-A$: new vs old at matched speed — analogous to the old $C-B$ piece but without paying the $B$ latency tax in the same run.''',
                        'why': r'''Under the homework’s hypothetic, $C-A$ would shrink toward the true ranking lift if delay on $C$ were removed.''',
                    },
                    {
                        'text': r'''With little latency spread across arms, booking-rate differences shrink toward statistical noise; detecting a $0.1$–$0.2$ pp lift needs more users or longer run than when delay creates a large negative lever on $B$.''',
                        'why': r'''Smaller effect size $\Rightarrow$ larger sample for power — ranking-only uplifts are often subtle compared with multi-second slowdowns.''',
                    },
                ],
                'corner': r'''If order is truly unchanged while latency drops, conversion should move along the latency gradient ($C$ toward $A$), not reveal a new ranking story — that’s why the thought experiment matters.''',
                'final': r'''Two-arm fast test: primary estimand $C'-A$. Less latency contrast $\Rightarrow$ need bigger $N$ or richer metrics to see ranking wins.''',
            },
        ],
    },
    {
        'num': 2,
        'title': r'''Post-deployment quality (parcel processing)''',
        'points': r'''17''',
        'setup': r'''A parcel system may flag shipments delayed more than one day. One model input is processing time at the sort center, interpreted in hours. After a deploy at one center, stored processing times jump from $\approx0.5$–$3.0$ to $0.5$–$30$, and the flag share at that center rises from $4\%$ to $18\%$; other centers look stable. Labels arrive about a week later. Engineers wonder whether the center started reporting minutes as hours, or congestion truly increased. Same-day independent samples of parcel entry/exit times exist, keyed to model inputs. A fallback model uses three tested features and ignores processing duration.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''CRISP-ML(Q) test for the unit hypothesis''',
                'question': r'''In CRISP-ML(Q), design a same-day independent test comparing raw model input to ground-truth duration. How big is the gap between the two measurement stories? What would reject “unit change” vs “real congestion”? What do rising false alarms imply, and what labels are needed to score alerts fairly?''',
                'asking': r'''I need a check that does not wait a week for labels — compare two independent ways to measure the same elapsed time on the same parcels.''',
                'example': r'''Warm-up: if $40$ minutes is stored as $40$ “hours,” the ratio to truth is $\approx60\times$; if congestion doubled, I might see $2\times$, not $10\times$.''',
                'steps': [
                    {
                        'text': r'''Business understanding / data understanding: define duration $T$ as wall-clock processing from inbound scan to outbound scan. Model field $x$ is whatever the center feeds the model.''',
                        'why': r'''CRISP-ML(Q) wants the metric tied to a decision — here whether $x$ is trustworthy.''',
                    },
                    {
                        'text': r'''Same day, join parcels on id. Compute $r=x/T$ (or $\log x-\log T$). Unit bug $\Rightarrow$ $r$ clusters near $60$ (minutes$\to$hours) or $1/60$ (hours$\to$minutes); congestion $\Rightarrow$ $T$ shifts modestly, $r\approx1$ with higher $T$ variance, not a fixed scale factor.''',
                        'why': r'''A multiplicative scale error is the signature of unit swap; operational slowdown spreads $T$ without constant ratio.''',
                    },
                    {
                        'text': r'''Reject unit change if $r$ is tight around $60$ on flagged records; reject pure congestion if $T$ itself is normal while $x$ spikes. Both can coexist but the homework steers us to test unit first because of the magnitude band jump to $30$.''',
                        'why': r'''$30$ “hours” in the feature with sane physical exits would be absurd for one-day SLA context.''',
                    },
                    {
                        'text': r'''Rising false alarms without more true delays means precision collapsed — track alert precision/recall once week-old labels land, stratified by center and feature version. Need ground-truth delay label per parcel and whether the alert fired.''',
                        'why': r'''You cannot tune thresholds on unlabeled alarms during the incident week.''',
                    },
                ],
                'corner': r'''If only a subset of scanners changed units, $r$ might be bimodal — still fits “unit” more than uniform congestion.''',
                'final': r'''Same-day ratio test on joined parcels; constant $\sim60\times$ favors unit bug; label precision after 7 days audits alerts.''',
            },
            {
                'id': r'''b''',
                'title': r'''Mitigations before labels arrive''',
                'question': r'''Under “unit change” and under “real congestion,” what do you do until labels exist? If you patch input, how do you know the patch worked? What evidence might force retraining anyway?''',
                'asking': r'''Two different root causes share symptoms (more flags) but need different playbooks — I should list actions and validation for each.''',
                'example': r'''Warm-up: if I divide $x$ by $60$ and flags drop to baseline instantly, unit hypothesis wins without waiting.''',
                'steps': [
                    {
                        'text': r'''Unit path: freeze model version if safe, hotfix feature transform ($x/60$ if minutes were coded as hours), backfill bad rows, compare flag rate to pre-deploy baseline same hour-of-week.''',
                        'why': r'''Feature fix is faster than retraining when weights still make sense on correct units.''',
                    },
                    {
                        'text': r'''Congestion path: keep model, add ops playbooks (staffing), raise alert threshold temporarily, cap duplicate alerts per truck; validate via ground-truth $T$ from independent samples trending up.''',
                        'why': r'''Real delay shows up in both $T$ and eventually labels, not only in miscoded $x$.''',
                    },
                    {
                        'text': r'''Patch success: same-day $r\approx1$, flag rate at center returns toward $4\%$, shadow fallback agrees with corrected primary on sample.''',
                        'why': r'''Use fallback triage on a holdout stream while watching disagreement rate.''',
                    },
                    {
                        'text': r'''Retrain justification: if after unit fix the score calibration at fixed threshold still drifts, or fallback consistently beats primary on shadow precision — implies model surface changed, not only units.''',
                        'why': r'''Do not retrain blindly on contaminated $x$ — fix measurement first.''',
                    },
                ],
                'corner': r'''If patch fixes flags but misses night-shift rows still in minutes, a partial fix shows lingering high-$x$ tail — keep monitoring per scanner.''',
                'final': r'''Unit: transform + backfill; congestion: ops + threshold; validate with $r$ and flag rate; retrain only if needed after clean data.''',
            },
            {
                'id': r'''c''',
                'title': r'''Fallback vs primary after labels''',
                'question': r'''Once labels exist, compare primary (corrected input) vs support fallback on the same center shipments. Which metrics? How do you account for alert handling capacity?''',
                'asking': r'''I need paired comparison on the same parcels with delay labels, not just alert counts.''',
                'example': r'''Warm-up: on $100$ parcels with $10$ truly late, a model firing $50$ alerts has high workload even if recall is good.''',
                'steps': [
                    {
                        'text': r'''Metrics: precision, recall, F1, PR-AUC at operational threshold; calibration of predicted delay risk; alert rate per 1{,}000 parcels; time-to-detect for true delays.''',
                        'why': r'''Capacity enters through alert rate and expected human reviews, not only accuracy.''',
                    },
                    {
                        'text': r'''Score capacity by max reviews/day at the center — if fallback fires half the alerts at same recall, it saves operator hours.''',
                        'why': r'''A better model that doubles alerts can be worse operationally.''',
                    },
                    {
                        'text': r'''Compare models on identical post-correction feature pipeline so differences are model scores, not lingering unit bugs.''',
                        'why': r'''Fair comparison conditions on the same labeled cohort.''',
                    },
                ],
                'corner': r'''If operators ignore alerts when volume spikes, realized precision drops — include human compliance in postmortem.''',
                'final': r'''Use precision/recall and alert rate vs capacity; paired labeled comparison after input correction.''',
            },
        ],
    },
    {
        'num': 3,
        'title': r'''Feedback loop and observed labels''',
        'points': r'''16''',
        'setup': r'''A classifieds site can review $100$ of $1{,}000$ live ads per day. Moderators only log expiry labels for reviewed ads. Production ranks $100$ ads/day for review; alternate model ranks all $1{,}000$ and proposes the top-$100$ by predicted expiry. Today: production queue found $30$ expired among $100$ reviewed; $900$ ads were never reviewed. Alternate list differs — those ads were not reviewed, so production has no labels for them.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Is the manager's $30\%$ claim right?''',
                'question': r'''The manager says “$30\%$ of site ads expired today.” Compute that $30\%$, give min/max plausible expired share among all $1{,}000$ ads, and describe unreviewed ads in each extremal case.''',
                'asking': r'''The $30\%$ might be a numerator/denominator mismatch — I must separate “among reviewed” from “among all listings.”''',
                'example': r'''Warm-up: $30/100=30\%$ reviewed; $30/1000=3\%$ of inventory if nothing else expired elsewhere.''',
                'steps': [
                    {
                        'text': r'''Manager’s $30\%$ likely means $30$ expired among $100$ reviewed $\Rightarrow 30\%$ reviewed-only rate, not site-wide unless all ads were reviewed.''',
                        'why': r'''Selection bias: the $100$ were production’s choice, not a random sample of $1{,}000$.''',
                    },
                    {
                        'text': r'''Among all $1{,}000$ ads: minimum expired share $30/1000=3\%$ if the other $900$ are all non-expired; maximum $(30+900)/1000=93\%$ if every unreviewed ad is also expired.''',
                        'why': r'''Bounds come from assigning all unknown labels to best/worst case — no data breaks ties.''',
                    },
                    {
                        'text': r'''Min case: $900$ active ads sit outside review; max case: production caught the only $70$ survivors and missed $900$ expired ads in the tail.''',
                        'why': r'''Heavy-tailed expiry risk makes the upper bound scary — motivates better review policy.''',
                    },
                ],
                'corner': r'''If production prioritizes likely-expired ads, $30/100$ overstates true site prevalence vs random sample — bounds remain valid but realistic truth is below $93\%$.''',
                'final': r'''$30\%$ is reviewed-only; site-wide expired share $\in[3\%,93\%]$ under extreme labeling of the $900$ unknowns.''',
            },
            {
                'id': r'''b''',
                'title': r'''Extra 100 reviews and two retrain paths''',
                'question': r'''You may review another $100$ ads once, logging production and alternate queues the same day. Train two models: labels only from production top-$100$ vs only from alternate top-$100$. Can you tell which ranks expired off-list better? What selection bias does each queue inject, and what data is needed for a fair compare?''',
                'asking': r'''Two training sets see different implied prevalences and different negative examples — I need to say what is identifiable.''',
                'example': r'''Warm-up: if alternate queue is random among high-risk, its $30/100$ might differ from production’s — that’s the signal.''',
                'steps': [
                    {
                        'text': r'''Procedure: snapshot both ranked lists; review production $100$ plus alternate $100$ (overlap allowed — log it); train model $M_p$ on production labels only, $M_a$ on alternate labels only; evaluate on a held-out uniform sample or time-shifted slice with full review.''',
                        'why': r'''Without a common evaluation set with full labels, offline compare on training lists recycles bias.''',
                    },
                    {
                        'text': r'''Production labels overweight whatever rule the legacy ranker liked — reinforces feedback loop $4$. Alternate labels tilt toward its risk scores — may better cover high-risk unreviewed mass if scores generalize.''',
                        'why': r'''Neither training set is a census of $1{,}000$ ads.''',
                    },
                    {
                        'text': r'''Fair compare needs double-blind review of a random $100$ (or all $1{,}000$ in staging) with expiry adjudication independent of either ranker, then compare precision@100 for each model’s ranking on that set.''',
                        'why': r'''Also log which list placed each reviewed ad so you can measure overlap and conflict cases.''',
                    },
                ],
                'corner': r'''If the extra $100$ only retrains on easier ads, both models look better without fixing tail risk on the $900$.''',
                'final': r'''Train separate on each queue; judge on held-out fully reviewed sample; report overlap and selection bias explicitly.''',
            },
        ],
    },
    {
        'num': 4,
        'title': r'''Training cost and language-model loss''',
        'points': r'''8''',
        'setup': r'''Kaplan et al.\ scaling-law plot: test loss vs compute with equal log-spaced budgets. Three runs share data source and token draw; equal compute per run; shared val/test. Rows: Base ($50$M params, $100$M train tokens, $200$M processed, test loss $3.50$); MoreData ($100$M / $200$M / $400$M, $3.45$); Bigger ($200$M / $200$M / $400$M, $3.20$). Assume compute $\propto$ processed tokens with fixed architecture recipe.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Equal log-spacing and budget meaning''',
                'question': r'''On the left plot, equal horizontal spacing is what change in compute? How does test loss move on the orange dashed line? With fixed cost per FLOP, what does this mean for training budget? Explain using the paper’s trend.''',
                'asking': r'''I am reading a log-scale axis — equal steps multiply compute, not add it.''',
                'example': r'''Warm-up: if compute doubles each tick, $200$M $\to$ $400$M processed tokens is one tick when params fixed.''',
                'steps': [
                    {
                        'text': r'''Equal spacing on a log-compute axis means multiplicative compute steps (e.g.\ $\times2$ per tick), not equal token increments.''',
                        'why': r'''Log axes turn exponential spending into linear distance.''',
                    },
                    {
                        'text': r'''Along the envelope, each step buys a predictable loss drop — here MoreData and Bigger both sit below Base with $\approx2\times$ compute each vs Base’s $200$M processed tokens.''',
                        'why': r'''Orange curve is best achievable loss at that compute — a Pareto frontier.''',
                    },
                    {
                        'text': r'''Fixed \$/FLOP $\Rightarrow$ moving right is spending more money; diminishing returns show as shrinking vertical drops for the same horizontal step — budget buys sqrt-like loss improvements per Kaplan trend.''',
                        'why': r'''Paper argues large models + data can be compute-optimal — table rows are anchor points.''',
                    },
                ],
                'corner': r'''If you misread linear spacing, you underestimate how expensive the last bit of loss reduction is.''',
                'final': r'''Log spacing = multiplicative compute; loss drops along scaling law; budget trades \$/FLOP for incremental test-loss gains with diminishing returns.''',
            },
            {
                'id': r'''b''',
                'title': r'''Double the Base compute budget''',
                'question': r'''With at most $2\times$ Base compute, anchor on MoreData and design experiments on whether extra epochs on the same tokens beat wider data draws. Is this budget enough for “many extra tokens”? What must stay fixed and why pick longer training?''',
                'asking': r'''Base processed $200$M tokens; double budget $\approx400$M processed — already what MoreData used.''',
                'example': r'''Warm-up: MoreData doubles dataset draw ($100\to200$M unique) and doubles epochs ($200\to400$M processed).''',
                'steps': [
                    {
                        'text': r'''Hold architecture recipe, tokenizer, val/test split, and data mixture fixed; vary only epochs vs unique tokens under $400$M processed cap.''',
                        'why': r'''Otherwise you cannot attribute loss change to training duration.''',
                    },
                    {
                        'text': r'''Compare: (i) MoreData-style — $200$M unique, $2$ passes; (ii) repeat Base data — $100$M unique, $4$ passes; (iii) smaller model with more passes if compute allows — to see if loss follows tokens-seen vs unique tokens.''',
                        'why': r'''Anchoring on MoreData isolates data scaling holding param size at $100$M.''',
                    },
                    {
                        'text': r'''$2\times$ Base compute is exactly one MoreData point — enough for a modest loss tick ($3.50\to3.45$), not for exploring very long training; “many extra tokens” in the billion-token sense needs far larger budgets per scaling laws.''',
                        'why': r'''Paper emphasizes simultaneous data+model growth for large gains — $2\times$ is a lab step.''',
                    },
                ],
                'corner': r'''If regularization or early-stop hooks differ across runs, apparent epoch gains might be checkpoint selection, not compute.''',
                'final': r'''Fix splits/recipe; sweep passes vs unique tokens at $400$M processed; $2\times$ budget is small — tests one scaling hop, not huge token piles.''',
            },
            {
                'id': r'''c''',
                'title': r'''Deployment metrics beyond test loss''',
                'question': r'''Propose one quality and one operational metric for production. Why isn’t lower test loss enough? If training scales 10$\times$, what limits extrapolating loss from these curves?''',
                'asking': r'''Serving cares about latency, safety, and task KPIs — perplexity is proxy.''',
                'example': r'''Warm-up: a model $0.05$ nats better on test can still hallucinate more on long prompts.''',
                'steps': [
                    {
                        'text': r'''Quality: task-specific success (human rating on product prompts, exact match on internal benchmarks). Operations: p95 latency tokens/s, memory footprint, \$ inference per 1M tokens.''',
                        'why': r'''Loss improvements must map to user-visible wins and fit hardware.''',
                    },
                    {
                        'text': r'''Test loss misses toxicity, tool-use reliability, and domain shift; ops miss if the bigger checkpoint cannot meet SLA.''',
                        'why': r'''Deployment gate needs both sides.''',
                    },
                    {
                        'text': r'''Extrapolation limits: small-$N$ runs fit power laws with error; data runs out or repeats; architecture changes break constants; inference costs superlinear in width.''',
                        'why': r'''Ten$\times$ compute outside the fitted band is hypothesis, not guaranteed $3.2\to3.0$.''',
                    },
                ],
                'corner': r'''If eval set is narrow, loss can overfit benchmark while failing open-ended queries.''',
                'final': r'''Pair task metric + latency/cost; loss alone insufficient; large-scale extrapolation needs fresh runs, not blind curve stretch.''',
            },
        ],
    },
    {
        'num': 5,
        'title': r'''Audit sampling with model scores''',
        'points': r'''4''',
        'setup': r'''Support model flags $100$ of $600$ tickets for audit; $70$ of $100$ flagged tickets carry rare label $A$ (low-sample); $30$ of $500$ unflagged also have $A$. Recorded label $A$ overlaps but does not equal the “low-sample” definition. Budget $30$ reviews. Ranking uses $p_{\text{model}}(A\mid\cdot)$; prioritization favors tickets where model thinks $A$ is likely but recorded label differs. Self-confidence scores out-of-sample rarity.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Which single ticket to audit''',
                'question': r'''Two tickets with label $A$: probs $(0.35,0.40,0.25)$ vs $(0.34,0.33,0.33)$. If only one audit, which policy wins? If only tickets where top class $\neq$ recorded label, which ticket is chosen?''',
                'asking': r'''I compare confidence in the recorded label vs alternatives under each policy.''',
                'example': r'''Warm-up: for ticket 1, $p(A)=0.35$ beats $B,C$ — model agrees with label; ticket 2 is nearly uniform — disagreement weaker.''',
                'steps': [
                    {
                        'text': r'''Policy “audit low $p(\text{recorded})$”: ticket 1 has $p(A)=0.35$, ticket 2 has $0.34$ — essentially tie; tie-break toward ticket 2 slightly lower agreement.''',
                        'why': r'''Lower probability on the logged label means reviewer time more likely to find mislabel.''',
                    },
                    {
                        'text': r'''Policy “top $\neq$ recorded”: ticket 1’s top is $B$ ($0.40\neq A$) — eligible; ticket 2 top is $A$ — skip. Pick ticket 1.''',
                        'why': r'''Second policy targets inconsistency, not raw low confidence on $A$.''',
                    },
                ],
                'corner': r'''If recorded label were $B$ on ticket 1, policies could swap — always state which label is logged.''',
                'final': r'''Low-$p(\text{recorded})$: slight favor ticket 2; mismatch policy: audit ticket 1 only.''',
            },
            {
                'id': r'''b''',
                'title': r'''Flag rates and four-way audit strata''',
                'question': r'''Compare flagged vs unflagged $A$-rate. What does that say about the model? Design $30$ audits in four strata from label$\times$flag; how to label tickets that are rare under both definitions?''',
                'asking': r'''I need two conditional rates and a stratified sample plan.''',
                'example': r'''Warm-up: $70/100=70\%$ flagged rare vs $30/500=6\%$ unflagged rare — huge enrichment.''',
                'steps': [
                    {
                        'text': r'''$\widehat P(A\mid\text{flag})=70/100=0.70$; $\widehat P(A\mid\text{unflag})=30/500=0.06$. Flagging enriches rare label — model scores align with hidden structure beyond volume.''',
                        'why': r'''Does not prove label errors — could be definitional overlap.''',
                    },
                    {
                        'text': r'''Four strata: (1) flagged & recorded $A$; (2) flagged & not $A$; (3) unflagged & $A$; (4) unflagged & not $A$. Allocate $30$ proportional or square-root-$n$ across strata to test supervisor’s “more label error in rare bucket.”''',
                        'why': r'''Strata isolate whether errors concentrate where model disagrees with taxonomy.''',
                    },
                    {
                        'text': r'''Tickets rare under both definitions: assign audit label for ground-truth low-sample status via expert rubric; compare to recorded $A$ and model top class.''',
                        'why': r'''Dual definition requires adjudication sheet, not automatic field.''',
                    },
                ],
                'corner': r'''If flag rule is precision-optimized, stratum (2) may be mostly false positives — still worth auditing.''',
                'final': r'''Flag enriches $A$; audit $30$ across four flag$\times$label cells; expert-resolve dual-definition rare tickets.''',
            },
        ],
    },
    {
        'num': 6,
        'title': r'''Display bias and exploration''',
        'points': r'''6''',
        'setup': r'''Food delivery shows predicted order probability; only actual displays with clicks are logged. Model retrains weekly on logs. Overall click calibration improved, but eligible new restaurants get fewer impressions than established ones. Team may change display policy on at most $5\%$ of requests.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Synthetic positives for unseen restaurants''',
                'question': r'''Proposal: add training rows with label “positive” for eligible restaurants that were never shown. Effect on predicted scores and future share of impressions for new places? Why is better calibration on logged displays insufficient to judge this?''',
                'asking': r'''Synthetic rows fight selection bias — but may distort probabilities if done naively.''',
                'example': r'''Warm-up: if a restaurant never appears, empirical CTR is undefined; imputing positive labels pushes mass onto hidden items.''',
                'steps': [
                    {
                        'text': r'''Injecting positives for unseen eligible restaurants inflates their estimated CTR/calibration, raising scores and exploration pressure — may increase their impression share after retrain if the ranker uses those scores.''',
                        'why': r'''This is inverse-propensity-style optimism — can help cold start or over-correct.''',
                    },
                    {
                        'text': r'''Logged-display metrics ignore counterfactual “what if we had shown them”; improvement on shown restaurants can coexist with unfair suppression of new ones.''',
                        'why': r'''Need off-policy eval or experiments touching the $5\%$ exploration bucket.''',
                    },
                ],
                'corner': r'''If synthetic weight is too high, model may over-promote low-quality new venues — monitor post-click outcomes.''',
                'final': r'''Synthetic positives lift hidden-eligible scores and future share; logged metrics alone miss unseen-arm bias.''',
            },
            {
                'id': r'''b''',
                'title': r'''$5\%$ exploration experiment''',
                'question': r'''Design a $\le5\%$ display policy change to estimate effect of training with synthetic labels on new-restaurant scores vs overall calibration. How pick request/restaurant/slot, what to log, compare two models to real CTR, and what product metric for launch with geographic reporting?''',
                'asking': r'''I need randomization unit, logging for off-policy evaluation, and guardrails.''',
                'example': r'''Warm-up: epsilon-greedy on $5\%$ traffic showing a random eligible restaurant measures true CTR unbiasedly at cost.''',
                'steps': [
                    {
                        'text': r'''Randomize $5\%$ of sessions to exploration slots: sample restaurant from eligible pool (stratified by new vs old), force display, log propensity, position, features, click. Rest $95\%$ production ranking.''',
                        'why': r'''Exploration must be randomized, not deterministic bias toward synthetic-labeled model only.''',
                    },
                    {
                        'text': r'''Train $M_0$ on vanilla logs, $M_1$ with synthetic positives; score same held-out exploration impressions; compare predicted $p$ vs empirical CTR and Brier on exploration slice for new restaurants.''',
                        'why': r'''Exploration slice supplies unbiased labels for hidden arms.''',
                    },
                    {
                        'text': r'''Product metric: incremental orders per 1k users with LTV guardrails; report by city/region on exploration traffic. Launch if new-restaurant calibration and order rate improve without harming incumbents beyond tolerance.''',
                        'why': r'''Geo slices catch localized supply effects.''',
                    },
                ],
                'corner': r'''If exploration slots are bottom-of-list, CTR underestimates true appeal — fix position in design.''',
                'final': r'''$5\%$ randomized displays; log propensities; compare models on exploration; launch on orders/LTV with geo breakdown.''',
            },
        ],
    },
    {
        'num': 7,
        'title': r'''Data quality before training''',
        'points': r'''6''',
        'setup': r'''Shipment table (calendar dates as 1–10 within a month). Train at end of day $6$; test orders registered after day $6$. Late flag if actual delivery day $>$ promised day. Label file available at registration; promised delivery day known at delivery.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Row-level fixes''',
                'question': r'''List rows needing review/fix with actions and assumptions.''',
                'asking': r'''I scan each order id for timeline, cost, and label sanity.''',
                'example': r'''Warm-up: promised day $3$, actual $3$ $\Rightarrow$ not late.''',
                'steps': [
                    {
                        'text': r'''$O101$: file flag $0$ — verify encoding; if means “unknown,” impute or drop from supervised set with reason.''',
                        'why': r'''Do not silently coerce unknown to negative.''',
                    },
                    {
                        'text': r'''$O102$ duplicate rows (days $2$ and $6$ actual) — dedupe to one registration; pick earliest registration or latest correction per business rule; one row leaked if both kept.''',
                        'why': r'''Duplicates inflate weight and can straddle train/test.''',
                    },
                    {
                        'text': r'''$O103$: negative cost $-20$ — data entry sign error; flip sign or null and audit carrier credit notes.''',
                        'why': r'''Negative shipping breaks cost-sensitive models.''',
                    },
                    {
                        'text': r'''$O105,O106$: register after day $6$ — fine for test; ensure training snapshot on day $6$ excludes them.''',
                        'why': r'''Temporal cutoff is part of feature/label contract.''',
                    },
                ],
                'corner': r'''If month wraps year boundary, calendar ints need month context — state assumption “same month.”''',
                'final': r'''Fix $O102$ dup, $O103$ cost sign, clarify $O101$ flag; hold out post-day-$6$ registrations for test.''',
            },
            {
                'id': r'''b''',
                'title': r'''Leak paths from table columns''',
                'question': r'''How can table columns leak the late label or inflate test scores? Tie to prediction time and available columns.''',
                'asking': r'''Leakage uses information not known at the decision time you claim to simulate.''',
                'example': r'''Warm-up: actual delivery day after registration is unknown at cart time — cannot be a feature for early prediction.''',
                'steps': [
                    {
                        'text': r'''Using actual delivery day as input at registration time leaks the target (late $\Leftrightarrow$ actual$>$promised).''',
                        'why': r'''Target-derived fields are direct leakage.''',
                    },
                    {
                        'text': r'''Promised day at delivery is OK for post-hoc audit but not for “at registration” prediction unless promised day is fixed at registration — here promised column may update at delivery ($O104$ actual $8$, promised $6$).''',
                        'why': r'''If promise moves after registration, training on final promise mismatches deployment.''',
                    },
                    {
                        'text': r'''File flag “Yes” on $O102$ might be entered after outcome — if training includes post-outcome edits, AUC inflates.''',
                        'why': r'''Version features by as-of registration timestamp.''',
                    },
                ],
                'corner': r'''Random train/test row split without time would put $O105$ in train and leak future ops patterns.''',
                'final': r'''Ban post-outcome fields; freeze promised-day policy at prediction time; time-based split.''',
            },
            {
                'id': r'''c''',
                'title': r'''Train day $6$, test after; groups''',
                'question': r'''Train through end of day $6$ on orders registered $\le6$; test on later registrations. Flag fixed at delivery available; $O103$ recovered. Which ids train vs test vs neither? Risk of shuffled file split?''',
                'asking': r'''Registration day defines eligibility; label uses delivery-time knowledge appropriately scoped.''',
                'example': r'''Warm-up: register day $7$ $\Rightarrow$ test only.''',
                'steps': [
                    {
                        'text': r'''Train: $O101$–$O104$ (register $\le6$). Test: $O105,O106$. Neither if duplicate $O102$ row discarded or $O103$ quarantined until fixed.''',
                        'why': r'''$O102$ duplicate must not land in both splits.''',
                    },
                    {
                        'text': r'''Shuffled row split could put high-register-day orders in train and leak future seasonality; also duplicates cross-split.''',
                        'why': r'''Temporal split mimics deployment after day $6$.''',
                    },
                ],
                'corner': r'''If training uses label file available only at delivery, fit only on orders delivered before snapshot end — else soft leakage.''',
                'final': r'''Train $\{O101,O104\}$ plus one cleaned $O102$; test $\{O105,O106\}$; avoid random row split.''',
            },
        ],
    },
    {
        'num': 8,
        'title': r'''Reproducibility and release forensics''',
        'points': r'''6''',
        'setup': r'''A new speech model shipped alongside changed input preprocessing. Week two: share of cancelled orders without alert rises. Data unversioned; cannot reconstruct exact training/eval sets. Both model weight files exist; training config and matching preprocessing unknown.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Why forensics fail and what to log''',
                'question': r'''Why is root-cause hard with current artifacts? For future runs, what to record per experiment and how to link to the served version?''',
                'asking': r'''Without lineage, “which data + which code built this checkpoint?” is unanswerable.''',
                'example': r'''Warm-up: same weights with different tokenizer $\Rightarrow$ different live behavior.''',
                'steps': [
                    {
                        'text': r'''Hard because: unversioned data, unknown preprocessor tied to each checkpoint, missing random seeds and data snapshot hashes, no join key from serving traffic to build id.''',
                        'why': r'''Ops metric moved but experiment graph is disconnected.''',
                    },
                    {
                        'text': r'''Log per training run: git SHA, dependency lockfile, data manifest (paths, hashes, row counts), feature/preprocess graph version, hyperparameters, eval set id, metrics, artifact URI, promotion decision.''',
                        'why': r'''Manifests must be immutable objects, not mutable folders.''',
                    },
                    {
                        'text': r'''Serving link: model registry id, canary percentage timeline, request-level `model_version` + `preprocess_version` in logs for shadow replay.''',
                        'why': r'''Enables diffing week-two traffic against known builds.''',
                    },
                ],
                'corner': r'''If only weights are saved, you can offline-score a small replay set but cannot prove training parity.''',
                'final': r'''Log code+data+preprocess hashes and bind registry ids to traffic for every release.''',
            },
            {
                'id': r'''b''',
                'title': r'''Pre-deploy gate and per-prediction audit''',
                'question': r'''Define shared holdout, quality metric, acceptance rule for CI, and per-prediction fields to score each version after orders finalize.''',
                'asking': r'''Gate stops bad releases; post-hoc fields attribute outcomes to builds.''',
                'example': r'''Warm-up: acceptance might require cancellation-without-alert rate not rise $>x\%$ on holdout.''',
                'steps': [
                    {
                        'text': r'''Holdout: frozen labeled orders from last month, stratified by region/channel. Metric: precision on alert-worthy cancels + calibration of risk score. Accept if $\Delta$ metric within CI vs production baseline and latency within SLA.''',
                        'why': r'''Same set for every candidate build — comparable apples.''',
                    },
                    {
                        'text': r'''Per prediction log: `request_id`, `model_version`, `preprocess_version`, timestamp, features hash, score, alert fired, eventual outcome label when order completes.''',
                        'why': r'''Outcome joins days later — store keys for delayed label attachment.''',
                    },
                ],
                'corner': r'''If holdout drifts seasonally, refresh quarterly but version the holdout id.''',
                'final': r'''CI on frozen holdout; log versioned scores + join keys for delayed outcome evaluation.''',
            },
        ],
    },
    {
        'num': 9,
        'title': r'''Geographic reporting after a center move''',
        'points': r'''6''',
        'setup': r'''Support reports misroute rate = wrong sorts / total requests per region. Center $A$ is North through end of day $1$, moves South from day $2$. Center $B$ stays North both days. Eight day$\times$center$\times$shift rows with counts provided.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Two definitions of North rate''',
                'question': r'''Compute North misroute rate for each day two ways: (1) region at request time; (2) use day-$2$ center geography for both days. Report pp change day $1\to2$ each way and which operational question each answers.''',
                'asking': r'''Mixing migrating centers with fixed regions creates Simpson-style effects — I must show arithmetic.''',
                'example': r'''Warm-up: day $1$ North includes all of $A$ and $B$; day $2$ North is only $B$ if geography follows current map.''',
                'steps': [
                    {
                        'text': r'''Method 1 (at request): Day $1$ North totals $28$ wrong / $100$ requests $=28\%$. Day $2$ North (only $B$) $8/40=20\%$. Change $-8$ pp — looks like improvement.''',
                        'why': r'''North shrinks when $A$ leaves — denominator composition shifts.''',
                    },
                    {
                        'text': r'''Method 2 (freeze day-$2$ map on both days): North is always $B$ only. Day $1$: $4/40=10\%$; Day $2$: $8/40=20\%$. Change $+10$ pp — deterioration.''',
                        'why': r'''Holds geography fixed so $A$’s day-$1$ errors leave the North bucket.''',
                    },
                    {
                        'text': r'''Method $1$ answers “how is the North region doing as defined today?” Method $2$ answers “how did the stable North footprint perform, holding boundaries constant?”''',
                        'why': r'''Executive slides pick different stories — declare definition.''',
                    },
                ],
                'corner': r'''Partial-day moves need hour-level keys — table uses day shifts only.''',
                'final': r'''Request-time: $28\%\to20\%$ ($-8$ pp); fixed map: $10\%\to20\%$ ($+10$ pp); questions differ.''',
            },
            {
                'id': r'''b''',
                'title': r'''After-noon slot only''',
                'question': r'''Using request-time geography, compute North misroute for each day on after-noon rows only; extract center $B$ rate; explain how center mix drives gap vs part (a).''',
                'asking': r'''Afternoon slice removes morning $A$ traffic on day $1$.''',
                'example': r'''Warm-up: day $1$ pm North = $A$ pm + $B$ pm requests.''',
                'steps': [
                    {
                        'text': r'''Day $1$ after noon (North): $(8+1)/(20+10)=9/30=30\%$. Day $2$ after noon (North = $B$ pm only): $7/30\approx23.3\%$.''',
                        'why': r'''$A$ still North on day $1$ pm; absent day $2$ pm North.''',
                    },
                    {
                        'text': r'''Center $B$ alone: day $1$ pm $1/10=10\%$; day $2$ pm $7/30\approx23.3\%$.''',
                        'why': r'''$B$ worsened while blended North pm moved $30\%\to23.3\%$ because $A$ left the pool.''',
                    },
                    {
                        'text': r'''Composition: day $1$ pm North blended a mediocre $A$ with good $B$; day $2$ pm North is only worse $B$ — Simpson/migration mixes centers.''',
                        'why': r'''Aggregate pm rate is not center $B$ rate.''',
                    },
                ],
                'corner': r'''If after-noon volume differs, prefer rate not counts when comparing.''',
                'final': r'''North pm: $30\%\to23.3\%$; $B$ pm: $10\%\to23.3\%$; mix explains gap vs headline.''',
            },
            {
                'id': r'''c''',
                'title': r'''Star schema with center versions''',
                'question': r'''Propose versioned center dimension, fact grain, keys, and slow-changing handling. Where to attach day-$1$ $A$ after-noon facts once day-$2$ geography loads?''',
                'asking': r'''SCD Type 2 captures moves without rewriting history.''',
                'example': r'''Warm-up: fact row should carry `center_sk` valid at event time, not today’s region label only.''',
                'steps': [
                    {
                        'text': r'''`dim_center` Type 2: `center_sk`, `center_id`, `region`, `valid_from`, `valid_to`, `is_current`. Fact `fact_request`: `request_id`, `event_ts`, `center_sk` (at request), `misroute_flag`, shift.''',
                        'why': r'''Join picks region active when request happened.''',
                    },
                    {
                        'text': r'''Late-arriving day-$1$ $A$ pm rows on day $2$ load with `event_ts` on day $1$ $\Rightarrow$ join to `center_sk` where region=North for $A$.''',
                        'why': r'''Do not attach to South version — event-time integrity.''',
                    },
                ],
                'corner': r'''Backfills must not mutate closed `valid_to` on old rows — insert new versions instead.''',
                'final': r'''Type-2 `dim_center`; facts carry `center_sk` at request time; late day-$1$ $A$ rows bind to North version.''',
            },
            {
                'id': r'''d''',
                'title': r'''OLTP vs OLAP here''',
                'question': r'''Define OLTP and OLAP; where each fits recording a ticket update vs multi-month regional misroute reporting.''',
                'asking': r'''Writes vs analytical scans have different engines.''',
                'example': r'''Warm-up: single-row insert/update $\approx$ OLTP; scan billions for BI $\approx$ OLAP.''',
                'steps': [
                    {
                        'text': r'''OLTP: row-oriented, ACID, low-latency CRUD on live requests — route ticket status changes. OLAP: columnar, scan-heavy aggregates — monthly misroute dashboards.''',
                        'why': r'''Latency and consistency targets differ.''',
                    },
                    {
                        'text': r'''Ticket updates land in OLTP (`fact_request` staging); ETL to warehouse star schema powers OLAP reports.''',
                        'why': r'''Do not run BI scans on primary OLTP if it starves inserts.''',
                    },
                ],
                'corner': r'''Hybrid HTAP exists but homework wants classical split.''',
                'final': r'''OLTP for live request writes; OLAP/warehouse for regional history reports.''',
            },
        ],
    },
    {
        'num': 10,
        'title': r'''Availability from change logs''',
        'points': r'''6''',
        'setup': r'''SLA: prediction service available $\ge90\%$ of each 09:00–09:30 window. Ops polls a status row every 15 minutes (09:00, 09:15, 09:30) showing current status and `last_change_time`. Status flips only on whole minutes; between polls at most one complete outage may start and end; polls happen same minute as a change if any.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Polling ambiguity on the sample window''',
                'question': r'''Min/max downtime minutes compatible with the three polls; list outage intervals for each extremum; compute availability bounds; can you certify $90\%$ SLA?''',
                'asking': r'''Last-change timestamps bound hidden gaps between “Up” readings.''',
                'example': r'''Warm-up: 09:00 Up (changed 08:55); 09:15 Up (changed 09:12) $\Rightarrow$ at least one down stretch ended at 09:12.''',
                'steps': [
                    {
                        'text': r'''Between 09:00 and 09:15: change at 09:12 to Up $\Rightarrow$ outage length $\in(0,12]$ minutes (down after 09:00 poll, up at 09:12). Between 09:15 and 09:30: change 09:27 $\Rightarrow$ another $(0,12]$ minutes.''',
                        'why': r'''At most one outage per inter-poll segment caps count, not duration.''',
                    },
                    {
                        'text': r'''Minimum total down $\approx0$ (infinitesimal blips). Maximum $12+12=24$ minutes down in 30 $\Rightarrow$ availability $\in[20\%,100\%]$.''',
                        'why': r'''Cannot place point estimate — only bounds.''',
                    },
                    {
                        'text': r'''Cannot certify $90\%$ SLA from polls alone: worst case $20\%$ availability violates SLA; best case passes.''',
                        'why': r'''Certification needs event logs, not sparse snapshots.''',
                    },
                ],
                'corner': r'''If an outage spans three polls with no change record, assumptions break — problem states otherwise.''',
                'final': r'''Downtime $[0,24]$ min; availability $[20\%,100\%]$; SLA decision impossible on polls alone.''',
            },
            {
                'id': r'''b''',
                'title': r'''Event log with start times''',
                'question': r'''Outages logged down at 09:10 and 09:25, up at 09:12 and 09:27. True availability? What ambiguity does this fix vs polling? Fields needed per event for many services?''',
                'asking': r'''Interval events identify starts, not just recovery timestamps.''',
                'example': r'''Warm-up: $(09:10,09:12)$ and $(09:25,09:27)$ total 4 minutes down.''',
                'steps': [
                    {
                        'text': r'''Down $2+2=4$ minutes of 30 $\Rightarrow$ availability $26/30\approx86.7\%$ — fails $90\%$ SLA.''',
                        'why': r'''Point estimate replaces interval bounds.''',
                    },
                    {
                        'text': r'''Logs remove ambiguity about when failure started; polls only showed recoveries at 09:12 and 09:27.''',
                        'why': r'''`last_change` alone is insufficient for start times.''',
                    },
                    {
                        'text': r'''Per event: `service_id`, `state`, `event_type` (down/up), `event_ts`, `source`, `incident_id`; derive overlaps for multi-service dashboards.''',
                        'why': r'''Enables automated SLA per service.''',
                    },
                ],
                'corner': r'''Clock skew across hosts can reorder events — use monotonic server time.''',
                'final': r'''True availability $\approx86.7\%$ (fail SLA); log down/up pairs; store service-scoped event stream.''',
            },
            {
                'id': r'''c''',
                'title': r'''240 services: poll vs log ingest''',
                'question': r'''Option 1: poll all 240 every 5 min. Option 2: push logs, max 1 min delay, $\le960$ rows/hour ingested. Warehouse accepts 1000 rows/hour; status must refresh within 5 min; short outages must appear. One hour load? If we keep 15-min full table poll for 240 services, what breaks? Pick option.''',
                'asking': r'''Compare offered load to 1000 rows/hour and freshness SLA.''',
                'example': r'''Warm-up: $240$ services $\times$ $12$ polls/hour $=2880$ readings/hour for 5-min polling.''',
                'steps': [
                    {
                        'text': r'''Option 1 hour load: $240\times12=2880$ poll rows $>1000$ cap — exceeds ingest unless compressed or sampled.''',
                        'why': r'''Naive 5-min full poll overloads pipe.''',
                    },
                    {
                        'text': r'''Option 2: $\le960$ event rows/hour within cap; 1-min delay meets 5-min freshness if processor keeps up; captures short outages via down events.''',
                        'why': r'''Events are sparse relative to polls.''',
                    },
                    {
                        'text': r'''15-min full poll of 240 rows per wave $=960$/hour if once per 15 min? Actually $240\times4=960$/hour — fits cap but 15-min granularity hides sub-15-min outages, violating “short outages visible.”''',
                        'why': r'''Coarse polls miss brief failures needed in report.''',
                    },
                    {
                        'text': r'''Choose Option 2 (event log pipeline with aggregation), possibly with light heartbeat polls as backup.''',
                        'why': r'''Meets capacity + fidelity tradeoff.''',
                    },
                ],
                'corner': r'''If every service chatsters state, 960 cap could still overflow — need aggregation at edge.''',
                'final': r'''Pick event ingest ($\le960$/hr); 5-min poll-all exceeds 1000/hr; 15-min poll misses short outages.''',
            },
        ],
    },
    {
        'num': 11,
        'title': r'''OLAP slice, dice, pivot, aggregates''',
        'points': r'''8''',
        'setup': r'''Two-day fact table of GPU minutes by day$\times$region$\times$model version (other combos zero). Larger warehouse: $20$ centers in $4$ regions, $5$ versions, base fact one row per day$\times$center$\times$version with 30-day rolling minute series. Build aggregates $T1$ (day+region) and $T2$ (day+region+version). Dashboard runs $100$ reports/day: $x$ version-specific, $100-x$ all-version; each report scans smallest sufficient table covering full 30-day window.''',
        'parts': [
            {
                'id': r'''a''',
                'title': r'''Slice day 2 + pivot''',
                'question': r'''Slice to day $2$, pivot regions on rows and versions on columns; row/column totals.''',
                'asking': r'''Slice filters; pivot reshapes without changing filtered total.''',
                'example': r'''Warm-up: day $2$ spend sums to $165$ minutes in the published two-day table.''',
                'steps': [
                    {
                        'text': r'''Pivot day $2$ ($\text{minutes}$): North $A=20,B=40$; South $A=10,B=20$; East $A=40,B=35$ (other day$\times$region combos are zero). Row sums: $60,30,75$. Column sums: $A=70$, $B=95$. Grand total $165$.''',
                        'why': r'''Slice to day $2$ first; empty cells are zero GPU minutes, not “missing region.”''',
                    },
                ],
                'corner': r'''If an empty cell prints blank in a BI tool, treat it as $0$ before row/column totals.''',
                'final': r'''Day-$2$ pivot: row totals $60,30,75$; column totals $70,95$; grand total $165$.''',
            },
            {
                'id': r'''b''',
                'title': r'''Dice version $B$ in South+East; percent change''',
                'question': r'''Dice to version $B$ in regions South and East; daily totals and $\%$ change day $1\to2$. Repeat for all three regions with $B$; explain why the two $\%$ changes differ.''',
                'asking': r'''Dice is slice on two dimensions; percent change depends on which regions included.''',
                'example': r'''Warm-up: day $1$ South $B$ used $30$ minutes while East $B$ was $0$; day $2$ adds East load.''',
                'steps': [
                    {
                        'text': r'''Dice South$\cup$East, version $B$ only: day $1$ total $30+0=30$; day $2$ $20+35=55$; percent change $(55-30)/30\approx83.3\%$.''',
                        'why': r'''East appears on day $2$ in the homework table, so the dice subset is not stationary across days.''',
                    },
                    {
                        'text': r'''All three regions, version $B$: day $1$ $10+30+0=40$ (North+South+East); day $2$ $40+20+35=95$; change $(95-40)/40=137.5\%$.''',
                        'why': r'''North’s large day-$2$ $B$ block ($40$) enters the wider filter but was already nonzero day $1$ ($10$).''',
                    },
                    {
                        'text': r'''The two percentages differ because the numerators/denominators integrate different regions: South+East emphasizes East coming online; all-region averages in North’s $B$ trajectory ($10\to40$).''',
                        'why': r'''Always state the dice filter when quoting $\%$ change — aggregation is part of the question.''',
                    },
                ],
                'corner': r'''If day $1$ East $B$ were missing vs zero, define zero; here East $B=0$ on day $1$.''',
                'final': r'''South+East $B$: $\approx+83.3\%$; all three regions $B$: $+137.5\%$; filter choice changes the headline.''',
            },
            {
                'id': r'''c''',
                'title': r'''Row counts $T1$, $T2$''',
                'question': r'''Count rows in $T1$ and $T2$ for the scaled warehouse; which reports each aggregate serves.''',
                'asking': r'''User-scale convention uses $20$ center-groups: $T1=20\times30=600$, $T2=20\times5\times30=3000$ (vs $4$ regions $\Rightarrow$ $120$ / $600$ if region grain).''',
                'example': r'''Warm-up: 30-day window $\Rightarrow$ multiply day buckets.''',
                'steps': [
                    {
                        'text': r'''Base detailed table rows $\approx20\times4\times5\times30=12{,}000$ per daily refresh grain (one series row per day-center-version).''',
                        'why': r'''Largest table — avoid for dashboard if possible.''',
                    },
                    {
                        'text': r'''$T1$ (day+region center rollup per homework scale): $20\times30=600$ rows. Serves all-version regional rollups for $100-x$ reports.''',
                        'why': r'''Coarser grain drops version dimension.''',
                    },
                    {
                        'text': r'''$T2$ (day+region+version): $20\times5\times30=3{,}000$ rows. Serves version-specific reports needing 30-day version splits.''',
                        'why': r'''Finer than $T1$, coarser than base center grain if centers rolled to $20$ buckets.''',
                    },
                ],
                'corner': r'''If dashboards need center-level drill, aggregates must be rebuilt — $T1$ hides center.''',
                'final': r'''$T1=600$, $T2=3000$ at stated rollup; base $\approx12{,}000$; match table to report grain.''',
            },
            {
                'id': r'''d''',
                'title': r'''Daily rows read vs $x$''',
                'question': r'''For each day, total rows read using $T1$ vs $T2$ given $x$ version-specific reports; why $T2$ helps version reports; minimal $x$ where $T2$ beats raw base reads; if $x=20$, percent row reduction vs base-only.''',
                'asking': r'''Compare $100-x$ reads on $T1$ plus $x$ reads on $T2$ to $100$ reads on base ($12{,}000$ rows each).''',
                'example': r'''Warm-up: one all-version report on $T1$ touches $600$ rows, not $12{,}000$.''',
                'steps': [
                    {
                        'text': r'''Daily reads: $(100-x)\cdot|T1|+x\cdot|T2|=600(100-x)+3000x=60{,}000+2400x$ rows (with $|T1|=600$, $|T2|=3000$). Base-only $=100\cdot12{,}000=1{,}200{,}000$.''',
                        'why': r'''Version reports need $T2$ grain; aggregate reports stop at $T1$.''',
                    },
                    {
                        'text': r'''$T2$ better than base for version-specific pulls when $3000<12{,}000$ — always per report; break-even on total workload depends on $x$: savings when $60{,}000+2400x<1{,}200{,}000$ $\Rightarrow x<475$ — here any $x\le100$ benefits vs raw scans.''',
                        'why': r'''Minimal $x$ for any version-specific need is $x\ge1$ to justify building $T2$.''',
                    },
                    {
                        'text': r'''At $x=20$: reads $=60{,}000+48{,}000=108{,}000$ vs $1.2$M base $\Rightarrow$ reduction $(1.2\text{M}-108\text{k})/1.2\text{M}\approx91\%$ fewer rows/day.''',
                        'why': r'''Still pay storage for multiple tables — trade precompute for scan cost.''',
                    },
                ],
                'corner': r'''If reports need fresh minute-level spikes, aggregates may hide extrema — scope is rollups only.''',
                'final': r'''Daily rows $=600(100-x)+3000x$; at $x=20$, $\approx91\%$ fewer rows than scanning base for all $100$ reports.''',
            },
        ],
    },
]
