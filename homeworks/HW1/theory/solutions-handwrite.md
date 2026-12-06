# MLSE 40925 — Machine Learning Systems Engineering — Homework 1 · handwriting sheet

*Fall 1405 (2026)*

Handwriting sheet for Homework 1 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. New ranking model rollout (17)

A travel site tested a new hotel-ranking model. Offline replay on held-out data (not used in training) raised ROC AUC from $0.80$ to $0.84$. In an online experiment, each of $200{,}000$ visitors is randomized to group $A$, $B$, or $C$ ($100{,}000$ / $100{,}000$ / $100{,}000$). Everyone sees the same prices and hotel availability; only ranking latency and model differ. Group $A$ uses the production model with normal latency. Group $B$ keeps the production model but adds the same extra latency applied to $C$. Group $C$ runs the new model with that extra latency. North-star online metric: booking conversion = (guests who completed a booking in their arm) / (guests in that arm).

### (a) Booking rates and paired differences

**Question.** Compute the booking rate in each arm. Write $B-A$, $C-B$, and $C-A$ in percentage points (pp). Say which arm change each difference measures. With the active delay in place, decide whether to roll out the new model and discuss experimental ambiguity and product impact.

**Write.**

1. Booking rate in arm $g$ is $\widehat r_g=\dfrac{\#\text{bookings in }g}{\#\text{visitors in }g}$. Here $\widehat r_A=5{,}000/100{,}000=5.0\%$, $\widehat r_B=4{,}800/100{,}000=4.8\%$, $\widehat r_C=4{,}950/100{,}000=4.95\%$.

2. Paired differences in pp: $B-A=4.8-5.0=-0.2$ pp (production vs.\ production plus latency); $C-B=4.95-4.8=+0.15$ pp (new model vs.\ latency-matched production); $C-A=4.95-5.0=-0.05$ pp (new model with latency vs.\ baseline production).

3. With current extra latency on $C$ and $B$, I would not full-roll the new model yet: $C$ still trails $A$ by $0.05$ pp overall, and $C-B=+0.15$ pp shows ranking helped but latency tax is material. Offline AUC $\uparrow$ does not license launch without an online win on the business metric.

4. Ambiguity: one split gives a point estimate, not a confidence interval — a few pp moves are routine noise at $10^5$ users unless tested. Multiple comparisons across three arms inflate false-discovery risk. Product owners may weigh revenue per booking, tail latency, and segment lift beyond this aggregate table.

**Answer.** Rates: $A=5.0\%$, $B=4.8\%$, $C=4.95\%$; gaps $B-A=-0.2$ pp, $C-B=+0.15$ pp, $C-A=-0.05$ pp. Recommendation with active delay: cautious — optimize latency or re-run at matched speed before full rollout.

### (b) Latency vs conversion and what to log

**Question.** A teammate blames conversion for waiting time. Which table comparison isolates delay? What events should be logged end-to-end and which arms compared? How much does offline AUC help choose the online experiment?

**Write.**

1. Latency isolation uses $B$ vs $A$: same production model, added delay on $B$. Model isolation at matched delay uses $C$ vs $B$.

2. Better overall ranking prediction does not automatically lift booking rate once users wait — $B-A=-0.2$ pp shows delay alone can move the north star. So blaming “conversion” without fixing latency stacks two levers.

3. Log per visitor (or session): arm id, experiment exposure timestamp, rank request start/end, server and client latency percentiles, impression list, click/hold/booking funnel events, and completion within the arm’s cookie window. Compare $B$ vs $A$ on time-to-first-action and booking; compare $C$ vs $B$ on ranking-driven clicks holding delay distribution similar.

4. Offline AUC on historical logs is a screen for which model enters the online test — it is weak alone because of position bias, support shift, and missing latency. Use it to shortlist, not to sign off launch.

**Answer.** Use $B-A$ for latency; $C-B$ for model at matched delay. Log full funnel plus latency. Treat offline AUC as pre-filter only.

### (c) Counterfactual: new model as fast as group $A$

**Question.** Suppose engineering speeds the new model to group-$A$ latency without changing result order. Redesign the experiment (arms and sizes). Which headline difference becomes meaningful? Why is ranking uplift harder to measure with less latency change?

**Write.**

1. New design: randomize visitors $50/50$ between $A$ (production, current latency) and $C'$ (new model, latency engineered to match $A$). Optionally keep a small $B$ holdout only if latency SLAs are still in doubt.

2. The headline contrast becomes $C'-A$: new vs old at matched speed — analogous to the old $C-B$ piece but without paying the $B$ latency tax in the same run.

3. With little latency spread across arms, booking-rate differences shrink toward statistical noise; detecting a $0.1$–$0.2$ pp lift needs more users or longer run than when delay creates a large negative lever on $B$.

**Answer.** Two-arm fast test: primary estimand $C'-A$. Less latency contrast $\Rightarrow$ need bigger $N$ or richer metrics to see ranking wins.

## Problem 2. Post-deployment quality (parcel processing) (17)

A parcel system may flag shipments delayed more than one day. One model input is processing time at the sort center, interpreted in hours. After a deploy at one center, stored processing times jump from $\approx0.5$–$3.0$ to $0.5$–$30$, and the flag share at that center rises from $4\%$ to $18\%$; other centers look stable. Labels arrive about a week later. Engineers wonder whether the center started reporting minutes as hours, or congestion truly increased. Same-day independent samples of parcel entry/exit times exist, keyed to model inputs. A fallback model uses three tested features and ignores processing duration.

### (a) CRISP-ML(Q) test for the unit hypothesis

**Question.** In CRISP-ML(Q), design a same-day independent test comparing raw model input to ground-truth duration. How big is the gap between the two measurement stories? What would reject “unit change” vs “real congestion”? What do rising false alarms imply, and what labels are needed to score alerts fairly?

**Write.**

1. Business understanding / data understanding: define duration $T$ as wall-clock processing from inbound scan to outbound scan. Model field $x$ is whatever the center feeds the model.

2. Same day, join parcels on id. Compute $r=x/T$ (or $\log x-\log T$). Unit bug $\Rightarrow$ $r$ clusters near $60$ (minutes$\to$hours) or $1/60$ (hours$\to$minutes); congestion $\Rightarrow$ $T$ shifts modestly, $r\approx1$ with higher $T$ variance, not a fixed scale factor.

3. Reject unit change if $r$ is tight around $60$ on flagged records; reject pure congestion if $T$ itself is normal while $x$ spikes. Both can coexist but the homework steers us to test unit first because of the magnitude band jump to $30$.

4. Rising false alarms without more true delays means precision collapsed — track alert precision/recall once week-old labels land, stratified by center and feature version. Need ground-truth delay label per parcel and whether the alert fired.

**Answer.** Same-day ratio test on joined parcels; constant $\sim60\times$ favors unit bug; label precision after 7 days audits alerts.

### (b) Mitigations before labels arrive

**Question.** Under “unit change” and under “real congestion,” what do you do until labels exist? If you patch input, how do you know the patch worked? What evidence might force retraining anyway?

**Write.**

1. Unit path: freeze model version if safe, hotfix feature transform ($x/60$ if minutes were coded as hours), backfill bad rows, compare flag rate to pre-deploy baseline same hour-of-week.

2. Congestion path: keep model, add ops playbooks (staffing), raise alert threshold temporarily, cap duplicate alerts per truck; validate via ground-truth $T$ from independent samples trending up.

3. Patch success: same-day $r\approx1$, flag rate at center returns toward $4\%$, shadow fallback agrees with corrected primary on sample.

4. Retrain justification: if after unit fix the score calibration at fixed threshold still drifts, or fallback consistently beats primary on shadow precision — implies model surface changed, not only units.

**Answer.** Unit: transform + backfill; congestion: ops + threshold; validate with $r$ and flag rate; retrain only if needed after clean data.

### (c) Fallback vs primary after labels

**Question.** Once labels exist, compare primary (corrected input) vs support fallback on the same center shipments. Which metrics? How do you account for alert handling capacity?

**Write.**

1. Metrics: precision, recall, F1, PR-AUC at operational threshold; calibration of predicted delay risk; alert rate per 1{,}000 parcels; time-to-detect for true delays.

2. Score capacity by max reviews/day at the center — if fallback fires half the alerts at same recall, it saves operator hours.

3. Compare models on identical post-correction feature pipeline so differences are model scores, not lingering unit bugs.

**Answer.** Use precision/recall and alert rate vs capacity; paired labeled comparison after input correction.

## Problem 3. Feedback loop and observed labels (16)

A classifieds site can review $100$ of $1{,}000$ live ads per day. Moderators only log expiry labels for reviewed ads. Production ranks $100$ ads/day for review; alternate model ranks all $1{,}000$ and proposes the top-$100$ by predicted expiry. Today: production queue found $30$ expired among $100$ reviewed; $900$ ads were never reviewed. Alternate list differs — those ads were not reviewed, so production has no labels for them.

### (a) Is the manager's $30\%$ claim right?

**Question.** The manager says “$30\%$ of site ads expired today.” Compute that $30\%$, give min/max plausible expired share among all $1{,}000$ ads, and describe unreviewed ads in each extremal case.

**Write.**

1. Manager’s $30\%$ likely means $30$ expired among $100$ reviewed $\Rightarrow 30\%$ reviewed-only rate, not site-wide unless all ads were reviewed.

2. Among all $1{,}000$ ads: minimum expired share $30/1000=3\%$ if the other $900$ are all non-expired; maximum $(30+900)/1000=93\%$ if every unreviewed ad is also expired.

3. Min case: $900$ active ads sit outside review; max case: production caught the only $70$ survivors and missed $900$ expired ads in the tail.

**Answer.** $30\%$ is reviewed-only; site-wide expired share $\in[3\%,93\%]$ under extreme labeling of the $900$ unknowns.

### (b) Extra 100 reviews and two retrain paths

**Question.** You may review another $100$ ads once, logging production and alternate queues the same day. Train two models: labels only from production top-$100$ vs only from alternate top-$100$. Can you tell which ranks expired off-list better? What selection bias does each queue inject, and what data is needed for a fair compare?

**Write.**

1. Procedure: snapshot both ranked lists; review production $100$ plus alternate $100$ (overlap allowed — log it); train model $M_p$ on production labels only, $M_a$ on alternate labels only; evaluate on a held-out uniform sample or time-shifted slice with full review.

2. Production labels overweight whatever rule the legacy ranker liked — reinforces feedback loop $4$. Alternate labels tilt toward its risk scores — may better cover high-risk unreviewed mass if scores generalize.

3. Fair compare needs double-blind review of a random $100$ (or all $1{,}000$ in staging) with expiry adjudication independent of either ranker, then compare precision@100 for each model’s ranking on that set.

**Answer.** Train separate on each queue; judge on held-out fully reviewed sample; report overlap and selection bias explicitly.

## Problem 4. Training cost and language-model loss (8)

Kaplan et al.\ scaling-law plot: test loss vs compute with equal log-spaced budgets. Three runs share data source and token draw; equal compute per run; shared val/test. Rows: Base ($50$M params, $100$M train tokens, $200$M processed, test loss $3.50$); MoreData ($100$M / $200$M / $400$M, $3.45$); Bigger ($200$M / $200$M / $400$M, $3.20$). Assume compute $\propto$ processed tokens with fixed architecture recipe.

### (a) Equal log-spacing and budget meaning

**Question.** On the left plot, equal horizontal spacing is what change in compute? How does test loss move on the orange dashed line? With fixed cost per FLOP, what does this mean for training budget? Explain using the paper’s trend.

**Write.**

1. Equal spacing on a log-compute axis means multiplicative compute steps (e.g.\ $\times2$ per tick), not equal token increments.

2. Along the envelope, each step buys a predictable loss drop — here MoreData and Bigger both sit below Base with $\approx2\times$ compute each vs Base’s $200$M processed tokens.

3. Fixed \$/FLOP $\Rightarrow$ moving right is spending more money; diminishing returns show as shrinking vertical drops for the same horizontal step — budget buys sqrt-like loss improvements per Kaplan trend.

**Answer.** Log spacing = multiplicative compute; loss drops along scaling law; budget trades \$/FLOP for incremental test-loss gains with diminishing returns.

### (b) Double the Base compute budget

**Question.** With at most $2\times$ Base compute, anchor on MoreData and design experiments on whether extra epochs on the same tokens beat wider data draws. Is this budget enough for “many extra tokens”? What must stay fixed and why pick longer training?

**Write.**

1. Hold architecture recipe, tokenizer, val/test split, and data mixture fixed; vary only epochs vs unique tokens under $400$M processed cap.

2. Compare: (i) MoreData-style — $200$M unique, $2$ passes; (ii) repeat Base data — $100$M unique, $4$ passes; (iii) smaller model with more passes if compute allows — to see if loss follows tokens-seen vs unique tokens.

3. $2\times$ Base compute is exactly one MoreData point — enough for a modest loss tick ($3.50\to3.45$), not for exploring very long training; “many extra tokens” in the billion-token sense needs far larger budgets per scaling laws.

**Answer.** Fix splits/recipe; sweep passes vs unique tokens at $400$M processed; $2\times$ budget is small — tests one scaling hop, not huge token piles.

### (c) Deployment metrics beyond test loss

**Question.** Propose one quality and one operational metric for production. Why isn’t lower test loss enough? If training scales 10$\times$, what limits extrapolating loss from these curves?

**Write.**

1. Quality: task-specific success (human rating on product prompts, exact match on internal benchmarks). Operations: p95 latency tokens/s, memory footprint, \$ inference per 1M tokens.

2. Test loss misses toxicity, tool-use reliability, and domain shift; ops miss if the bigger checkpoint cannot meet SLA.

3. Extrapolation limits: small-$N$ runs fit power laws with error; data runs out or repeats; architecture changes break constants; inference costs superlinear in width.

**Answer.** Pair task metric + latency/cost; loss alone insufficient; large-scale extrapolation needs fresh runs, not blind curve stretch.

## Problem 5. Audit sampling with model scores (4)

Support model flags $100$ of $600$ tickets for audit; $70$ of $100$ flagged tickets carry rare label $A$ (low-sample); $30$ of $500$ unflagged also have $A$. Recorded label $A$ overlaps but does not equal the “low-sample” definition. Budget $30$ reviews. Ranking uses $p_{\text{model}}(A\mid\cdot)$; prioritization favors tickets where model thinks $A$ is likely but recorded label differs. Self-confidence scores out-of-sample rarity.

### (a) Which single ticket to audit

**Question.** Two tickets with label $A$: probs $(0.35,0.40,0.25)$ vs $(0.34,0.33,0.33)$. If only one audit, which policy wins? If only tickets where top class $\neq$ recorded label, which ticket is chosen?

**Write.**

1. Policy “audit low $p(\text{recorded})$”: ticket 1 has $p(A)=0.35$, ticket 2 has $0.34$ — essentially tie; tie-break toward ticket 2 slightly lower agreement.

2. Policy “top $\neq$ recorded”: ticket 1’s top is $B$ ($0.40\neq A$) — eligible; ticket 2 top is $A$ — skip. Pick ticket 1.

**Answer.** Low-$p(\text{recorded})$: slight favor ticket 2; mismatch policy: audit ticket 1 only.

### (b) Flag rates and four-way audit strata

**Question.** Compare flagged vs unflagged $A$-rate. What does that say about the model? Design $30$ audits in four strata from label$\times$flag; how to label tickets that are rare under both definitions?

**Write.**

1. $\widehat P(A\mid\text{flag})=70/100=0.70$; $\widehat P(A\mid\text{unflag})=30/500=0.06$. Flagging enriches rare label — model scores align with hidden structure beyond volume.

2. Four strata: (1) flagged & recorded $A$; (2) flagged & not $A$; (3) unflagged & $A$; (4) unflagged & not $A$. Allocate $30$ proportional or square-root-$n$ across strata to test supervisor’s “more label error in rare bucket.”

3. Tickets rare under both definitions: assign audit label for ground-truth low-sample status via expert rubric; compare to recorded $A$ and model top class.

**Answer.** Flag enriches $A$; audit $30$ across four flag$\times$label cells; expert-resolve dual-definition rare tickets.

## Problem 6. Display bias and exploration (6)

Food delivery shows predicted order probability; only actual displays with clicks are logged. Model retrains weekly on logs. Overall click calibration improved, but eligible new restaurants get fewer impressions than established ones. Team may change display policy on at most $5\%$ of requests.

### (a) Synthetic positives for unseen restaurants

**Question.** Proposal: add training rows with label “positive” for eligible restaurants that were never shown. Effect on predicted scores and future share of impressions for new places? Why is better calibration on logged displays insufficient to judge this?

**Write.**

1. Injecting positives for unseen eligible restaurants inflates their estimated CTR/calibration, raising scores and exploration pressure — may increase their impression share after retrain if the ranker uses those scores.

2. Logged-display metrics ignore counterfactual “what if we had shown them”; improvement on shown restaurants can coexist with unfair suppression of new ones.

**Answer.** Synthetic positives lift hidden-eligible scores and future share; logged metrics alone miss unseen-arm bias.

### (b) $5\%$ exploration experiment

**Question.** Design a $\le5\%$ display policy change to estimate effect of training with synthetic labels on new-restaurant scores vs overall calibration. How pick request/restaurant/slot, what to log, compare two models to real CTR, and what product metric for launch with geographic reporting?

**Write.**

1. Randomize $5\%$ of sessions to exploration slots: sample restaurant from eligible pool (stratified by new vs old), force display, log propensity, position, features, click. Rest $95\%$ production ranking.

2. Train $M_0$ on vanilla logs, $M_1$ with synthetic positives; score same held-out exploration impressions; compare predicted $p$ vs empirical CTR and Brier on exploration slice for new restaurants.

3. Product metric: incremental orders per 1k users with LTV guardrails; report by city/region on exploration traffic. Launch if new-restaurant calibration and order rate improve without harming incumbents beyond tolerance.

**Answer.** $5\%$ randomized displays; log propensities; compare models on exploration; launch on orders/LTV with geo breakdown.

## Problem 7. Data quality before training (6)

Shipment table (calendar dates as 1–10 within a month). Train at end of day $6$; test orders registered after day $6$. Late flag if actual delivery day $>$ promised day. Label file available at registration; promised delivery day known at delivery.

### (a) Row-level fixes

**Question.** List rows needing review/fix with actions and assumptions.

**Write.**

1. $O101$: file flag $0$ — verify encoding; if means “unknown,” impute or drop from supervised set with reason.

2. $O102$ duplicate rows (days $2$ and $6$ actual) — dedupe to one registration; pick earliest registration or latest correction per business rule; one row leaked if both kept.

3. $O103$: negative cost $-20$ — data entry sign error; flip sign or null and audit carrier credit notes.

4. $O105,O106$: register after day $6$ — fine for test; ensure training snapshot on day $6$ excludes them.

**Answer.** Fix $O102$ dup, $O103$ cost sign, clarify $O101$ flag; hold out post-day-$6$ registrations for test.

### (b) Leak paths from table columns

**Question.** How can table columns leak the late label or inflate test scores? Tie to prediction time and available columns.

**Write.**

1. Using actual delivery day as input at registration time leaks the target (late $\Leftrightarrow$ actual$>$promised).

2. Promised day at delivery is OK for post-hoc audit but not for “at registration” prediction unless promised day is fixed at registration — here promised column may update at delivery ($O104$ actual $8$, promised $6$).

3. File flag “Yes” on $O102$ might be entered after outcome — if training includes post-outcome edits, AUC inflates.

**Answer.** Ban post-outcome fields; freeze promised-day policy at prediction time; time-based split.

### (c) Train day $6$, test after; groups

**Question.** Train through end of day $6$ on orders registered $\le6$; test on later registrations. Flag fixed at delivery available; $O103$ recovered. Which ids train vs test vs neither? Risk of shuffled file split?

**Write.**

1. Train: $O101$–$O104$ (register $\le6$). Test: $O105,O106$. Neither if duplicate $O102$ row discarded or $O103$ quarantined until fixed.

2. Shuffled row split could put high-register-day orders in train and leak future seasonality; also duplicates cross-split.

**Answer.** Train $\{O101,O104\}$ plus one cleaned $O102$; test $\{O105,O106\}$; avoid random row split.

## Problem 8. Reproducibility and release forensics (6)

A new speech model shipped alongside changed input preprocessing. Week two: share of cancelled orders without alert rises. Data unversioned; cannot reconstruct exact training/eval sets. Both model weight files exist; training config and matching preprocessing unknown.

### (a) Why forensics fail and what to log

**Question.** Why is root-cause hard with current artifacts? For future runs, what to record per experiment and how to link to the served version?

**Write.**

1. Hard because: unversioned data, unknown preprocessor tied to each checkpoint, missing random seeds and data snapshot hashes, no join key from serving traffic to build id.

2. Log per training run: git SHA, dependency lockfile, data manifest (paths, hashes, row counts), feature/preprocess graph version, hyperparameters, eval set id, metrics, artifact URI, promotion decision.

3. Serving link: model registry id, canary percentage timeline, request-level `model_version` + `preprocess_version` in logs for shadow replay.

**Answer.** Log code+data+preprocess hashes and bind registry ids to traffic for every release.

### (b) Pre-deploy gate and per-prediction audit

**Question.** Define shared holdout, quality metric, acceptance rule for CI, and per-prediction fields to score each version after orders finalize.

**Write.**

1. Holdout: frozen labeled orders from last month, stratified by region/channel. Metric: precision on alert-worthy cancels + calibration of risk score. Accept if $\Delta$ metric within CI vs production baseline and latency within SLA.

2. Per prediction log: `request_id`, `model_version`, `preprocess_version`, timestamp, features hash, score, alert fired, eventual outcome label when order completes.

**Answer.** CI on frozen holdout; log versioned scores + join keys for delayed outcome evaluation.

## Problem 9. Geographic reporting after a center move (6)

Support reports misroute rate = wrong sorts / total requests per region. Center $A$ is North through end of day $1$, moves South from day $2$. Center $B$ stays North both days. Eight day$\times$center$\times$shift rows with counts provided.

### (a) Two definitions of North rate

**Question.** Compute North misroute rate for each day two ways: (1) region at request time; (2) use day-$2$ center geography for both days. Report pp change day $1\to2$ each way and which operational question each answers.

**Write.**

1. Method 1 (at request): Day $1$ North totals $28$ wrong / $100$ requests $=28\%$. Day $2$ North (only $B$) $8/40=20\%$. Change $-8$ pp — looks like improvement.

2. Method 2 (freeze day-$2$ map on both days): North is always $B$ only. Day $1$: $4/40=10\%$; Day $2$: $8/40=20\%$. Change $+10$ pp — deterioration.

3. Method $1$ answers “how is the North region doing as defined today?” Method $2$ answers “how did the stable North footprint perform, holding boundaries constant?”

**Answer.** Request-time: $28\%\to20\%$ ($-8$ pp); fixed map: $10\%\to20\%$ ($+10$ pp); questions differ.

### (b) After-noon slot only

**Question.** Using request-time geography, compute North misroute for each day on after-noon rows only; extract center $B$ rate; explain how center mix drives gap vs part (a).

**Write.**

1. Day $1$ after noon (North): $(8+1)/(20+10)=9/30=30\%$. Day $2$ after noon (North = $B$ pm only): $7/30\approx23.3\%$.

2. Center $B$ alone: day $1$ pm $1/10=10\%$; day $2$ pm $7/30\approx23.3\%$.

3. Composition: day $1$ pm North blended a mediocre $A$ with good $B$; day $2$ pm North is only worse $B$ — Simpson/migration mixes centers.

**Answer.** North pm: $30\%\to23.3\%$; $B$ pm: $10\%\to23.3\%$; mix explains gap vs headline.

### (c) Star schema with center versions

**Question.** Propose versioned center dimension, fact grain, keys, and slow-changing handling. Where to attach day-$1$ $A$ after-noon facts once day-$2$ geography loads?

**Write.**

1. `dim_center` Type 2: `center_sk`, `center_id`, `region`, `valid_from`, `valid_to`, `is_current`. Fact `fact_request`: `request_id`, `event_ts`, `center_sk` (at request), `misroute_flag`, shift.

2. Late-arriving day-$1$ $A$ pm rows on day $2$ load with `event_ts` on day $1$ $\Rightarrow$ join to `center_sk` where region=North for $A$.

**Answer.** Type-2 `dim_center`; facts carry `center_sk` at request time; late day-$1$ $A$ rows bind to North version.

### (d) OLTP vs OLAP here

**Question.** Define OLTP and OLAP; where each fits recording a ticket update vs multi-month regional misroute reporting.

**Write.**

1. OLTP: row-oriented, ACID, low-latency CRUD on live requests — route ticket status changes. OLAP: columnar, scan-heavy aggregates — monthly misroute dashboards.

2. Ticket updates land in OLTP (`fact_request` staging); ETL to warehouse star schema powers OLAP reports.

**Answer.** OLTP for live request writes; OLAP/warehouse for regional history reports.

## Problem 10. Availability from change logs (6)

SLA: prediction service available $\ge90\%$ of each 09:00–09:30 window. Ops polls a status row every 15 minutes (09:00, 09:15, 09:30) showing current status and `last_change_time`. Status flips only on whole minutes; between polls at most one complete outage may start and end; polls happen same minute as a change if any.

### (a) Polling ambiguity on the sample window

**Question.** Min/max downtime minutes compatible with the three polls; list outage intervals for each extremum; compute availability bounds; can you certify $90\%$ SLA?

**Write.**

1. Between 09:00 and 09:15: change at 09:12 to Up $\Rightarrow$ outage length $\in(0,12]$ minutes (down after 09:00 poll, up at 09:12). Between 09:15 and 09:30: change 09:27 $\Rightarrow$ another $(0,12]$ minutes.

2. Minimum total down $\approx0$ (infinitesimal blips). Maximum $12+12=24$ minutes down in 30 $\Rightarrow$ availability $\in[20\%,100\%]$.

3. Cannot certify $90\%$ SLA from polls alone: worst case $20\%$ availability violates SLA; best case passes.

**Answer.** Downtime $[0,24]$ min; availability $[20\%,100\%]$; SLA decision impossible on polls alone.

### (b) Event log with start times

**Question.** Outages logged down at 09:10 and 09:25, up at 09:12 and 09:27. True availability? What ambiguity does this fix vs polling? Fields needed per event for many services?

**Write.**

1. Down $2+2=4$ minutes of 30 $\Rightarrow$ availability $26/30\approx86.7\%$ — fails $90\%$ SLA.

2. Logs remove ambiguity about when failure started; polls only showed recoveries at 09:12 and 09:27.

3. Per event: `service_id`, `state`, `event_type` (down/up), `event_ts`, `source`, `incident_id`; derive overlaps for multi-service dashboards.

**Answer.** True availability $\approx86.7\%$ (fail SLA); log down/up pairs; store service-scoped event stream.

### (c) 240 services: poll vs log ingest

**Question.** Option 1: poll all 240 every 5 min. Option 2: push logs, max 1 min delay, $\le960$ rows/hour ingested. Warehouse accepts 1000 rows/hour; status must refresh within 5 min; short outages must appear. One hour load? If we keep 15-min full table poll for 240 services, what breaks? Pick option.

**Write.**

1. Option 1 hour load: $240\times12=2880$ poll rows $>1000$ cap — exceeds ingest unless compressed or sampled.

2. Option 2: $\le960$ event rows/hour within cap; 1-min delay meets 5-min freshness if processor keeps up; captures short outages via down events.

3. 15-min full poll of 240 rows per wave $=960$/hour if once per 15 min? Actually $240\times4=960$/hour — fits cap but 15-min granularity hides sub-15-min outages, violating “short outages visible.”

4. Choose Option 2 (event log pipeline with aggregation), possibly with light heartbeat polls as backup.

**Answer.** Pick event ingest ($\le960$/hr); 5-min poll-all exceeds 1000/hr; 15-min poll misses short outages.

## Problem 11. OLAP slice, dice, pivot, aggregates (8)

Two-day fact table of GPU minutes by day$\times$region$\times$model version (other combos zero). Larger warehouse: $20$ centers in $4$ regions, $5$ versions, base fact one row per day$\times$center$\times$version with 30-day rolling minute series. Build aggregates $T1$ (day+region) and $T2$ (day+region+version). Dashboard runs $100$ reports/day: $x$ version-specific, $100-x$ all-version; each report scans smallest sufficient table covering full 30-day window.

### (a) Slice day 2 + pivot

**Question.** Slice to day $2$, pivot regions on rows and versions on columns; row/column totals.

**Write.**

1. Pivot ($\text{minutes}$): North $A=30,B=20$; South $A=10,B=20$; East $A=40,B=35$; West $-=15,B$ only $\Rightarrow$ West $A=0$. Row sums: $50,30,75,15$. Column sums: $A=80$, $B=90$, total $170$.

**Answer.** Day-$2$ pivot totals: rows $50,30,75,15$; cols $80,90$; grand $170$.

### (b) Dice version $B$ in South+East; percent change

**Question.** Dice to version $B$ in regions South and East; daily totals and $\%$ change day $1\to2$. Repeat for all three regions with $B$; explain why the two $\%$ changes differ.

**Write.**

1. Dice South$\cup$East, $B$ only: day $1$ total $1$; day $2$ $20+35=55$; change $(55-1)/1=5400\%$.

2. All regions with $B$: day $1$ $20+1=21$; day $2$ $20+20+35+15=90$; change $(90-21)/21\approx328.6\%$.

3. Difference: inclusion of North’s stable $20$ and West’s new $15$ changes baseline and growth — conditional vs broader population.

**Answer.** South+East $B$: $+5400\%$; all-region $B$: $\approx+328.6\%$; filters change the story.

### (c) Row counts $T1$, $T2$

**Question.** Count rows in $T1$ and $T2$ for the scaled warehouse; which reports each aggregate serves.

**Write.**

1. Base detailed table rows $\approx20\times4\times5\times30=12{,}000$ per daily refresh grain (one series row per day-center-version).

2. $T1$ (day+region center rollup per homework scale): $20\times30=600$ rows. Serves all-version regional rollups for $100-x$ reports.

3. $T2$ (day+region+version): $20\times5\times30=3{,}000$ rows. Serves version-specific reports needing 30-day version splits.

**Answer.** $T1=600$, $T2=3000$ at stated rollup; base $\approx12{,}000$; match table to report grain.

### (d) Daily rows read vs $x$

**Question.** For each day, total rows read using $T1$ vs $T2$ given $x$ version-specific reports; why $T2$ helps version reports; minimal $x$ where $T2$ beats raw base reads; if $x=20$, percent row reduction vs base-only.

**Write.**

1. Daily reads: $(100-x)\cdot|T1|+x\cdot|T2|=600(100-x)+3000x=60{,}000+2400x$ rows (with $|T1|=600$, $|T2|=3000$). Base-only $=100\cdot12{,}000=1{,}200{,}000$.

2. $T2$ better than base for version-specific pulls when $3000<12{,}000$ — always per report; break-even on total workload depends on $x$: savings when $60{,}000+2400x<1{,}200{,}000$ $\Rightarrow x<475$ — here any $x\le100$ benefits vs raw scans.

3. At $x=20$: reads $=60{,}000+48{,}000=108{,}000$ vs $1.2$M base $\Rightarrow$ reduction $(1.2\text{M}-108\text{k})/1.2\text{M}\approx91\%$ fewer rows/day.

**Answer.** Daily rows $=600(100-x)+3000x$; at $x=20$, $\approx91\%$ fewer rows than scanning base for all $100$ reports.
