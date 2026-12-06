# -*- coding: utf-8 -*-
"""Condensed handwriting overrides for MLSE HW1 theory.

Keys: (problem_number, part_id) -> {steps: [str,...], final: str}
"""

OVERRIDES = {
    (1, 'a'): {
        "steps": [
            r'''Booking rate in arm $g$ is $\widehat r_g=\dfrac{\#\text{bookings in }g}{\#\text{visitors in }g}$. Here $\widehat r_A=5{,}000/100{,}000=5.0\%$, $\widehat r_B=4{,}800/100{,}000=4.8\%$, $\widehat r_C=4{,}950/100{,}000=4.95\%$.''',
            r'''Paired differences in pp: $B-A=4.8-5.0=-0.2$ pp (production vs.\ production plus latency); $C-B=4.95-4.8=+0.15$ pp (new model vs.\ latency-matched production); $C-A=4.95-5.0=-0.05$ pp (new model with latency vs.\ baseline production).''',
            r'''With current extra latency on $C$ and $B$, I would not full-roll the new model yet: $C$ still trails $A$ by $0.05$ pp overall, and $C-B=+0.15$ pp shows ranking helped but latency tax is material. Offline AUC $\uparrow$ does not license launch without an online win on the business metric.''',
            r'''Ambiguity: one split gives a point estimate, not a confidence interval — a few pp moves are routine noise at $10^5$ users unless tested. Multiple comparisons across three arms inflate false-discovery risk. Product owners may weigh revenue per booking, tail latency, and segment lift beyond this aggregate table.''',
        ],
        "final": r'''Rates: $A=5.0\%$, $B=4.8\%$, $C=4.95\%$; gaps $B-A=-0.2$ pp, $C-B=+0.15$ pp, $C-A=-0.05$ pp. Recommendation with active delay: cautious — optimize latency or re-run at matched speed before full rollout.''',
    },
    (1, 'b'): {
        "steps": [
            r'''Latency isolation uses $B$ vs $A$: same production model, added delay on $B$. Model isolation at matched delay uses $C$ vs $B$.''',
            r'''Better overall ranking prediction does not automatically lift booking rate once users wait — $B-A=-0.2$ pp shows delay alone can move the north star. So blaming “conversion” without fixing latency stacks two levers.''',
            r'''Log per visitor (or session): arm id, experiment exposure timestamp, rank request start/end, server and client latency percentiles, impression list, click/hold/booking funnel events, and completion within the arm’s cookie window. Compare $B$ vs $A$ on time-to-first-action and booking; compare $C$ vs $B$ on ranking-driven clicks holding delay distribution similar.''',
            r'''Offline AUC on historical logs is a screen for which model enters the online test — it is weak alone because of position bias, support shift, and missing latency. Use it to shortlist, not to sign off launch.''',
        ],
        "final": r'''Use $B-A$ for latency; $C-B$ for model at matched delay. Log full funnel plus latency. Treat offline AUC as pre-filter only.''',
    },
    (1, 'c'): {
        "steps": [
            r'''New design: randomize visitors $50/50$ between $A$ (production, current latency) and $C'$ (new model, latency engineered to match $A$). Optionally keep a small $B$ holdout only if latency SLAs are still in doubt.''',
            r'''The headline contrast becomes $C'-A$: new vs old at matched speed — analogous to the old $C-B$ piece but without paying the $B$ latency tax in the same run.''',
            r'''With little latency spread across arms, booking-rate differences shrink toward statistical noise; detecting a $0.1$–$0.2$ pp lift needs more users or longer run than when delay creates a large negative lever on $B$.''',
        ],
        "final": r'''Two-arm fast test: primary estimand $C'-A$. Less latency contrast $\Rightarrow$ need bigger $N$ or richer metrics to see ranking wins.''',
    },
    (2, 'a'): {
        "steps": [
            r'''Business understanding / data understanding: define duration $T$ as wall-clock processing from inbound scan to outbound scan. Model field $x$ is whatever the center feeds the model.''',
            r'''Same day, join parcels on id. Compute $r=x/T$ (or $\log x-\log T$). Unit bug $\Rightarrow$ $r$ clusters near $60$ (minutes$\to$hours) or $1/60$ (hours$\to$minutes); congestion $\Rightarrow$ $T$ shifts modestly, $r\approx1$ with higher $T$ variance, not a fixed scale factor.''',
            r'''Reject unit change if $r$ is tight around $60$ on flagged records; reject pure congestion if $T$ itself is normal while $x$ spikes. Both can coexist but the homework steers us to test unit first because of the magnitude band jump to $30$.''',
            r'''Rising false alarms without more true delays means precision collapsed — track alert precision/recall once week-old labels land, stratified by center and feature version. Need ground-truth delay label per parcel and whether the alert fired.''',
        ],
        "final": r'''Same-day ratio test on joined parcels; constant $\sim60\times$ favors unit bug; label precision after 7 days audits alerts.''',
    },
    (2, 'b'): {
        "steps": [
            r'''Unit path: freeze model version if safe, hotfix feature transform ($x/60$ if minutes were coded as hours), backfill bad rows, compare flag rate to pre-deploy baseline same hour-of-week.''',
            r'''Congestion path: keep model, add ops playbooks (staffing), raise alert threshold temporarily, cap duplicate alerts per truck; validate via ground-truth $T$ from independent samples trending up.''',
            r'''Patch success: same-day $r\approx1$, flag rate at center returns toward $4\%$, shadow fallback agrees with corrected primary on sample.''',
            r'''Retrain justification: if after unit fix the score calibration at fixed threshold still drifts, or fallback consistently beats primary on shadow precision — implies model surface changed, not only units.''',
        ],
        "final": r'''Unit: transform + backfill; congestion: ops + threshold; validate with $r$ and flag rate; retrain only if needed after clean data.''',
    },
    (2, 'c'): {
        "steps": [
            r'''Metrics: precision, recall, F1, PR-AUC at operational threshold; calibration of predicted delay risk; alert rate per 1{,}000 parcels; time-to-detect for true delays.''',
            r'''Score capacity by max reviews/day at the center — if fallback fires half the alerts at same recall, it saves operator hours.''',
            r'''Compare models on identical post-correction feature pipeline so differences are model scores, not lingering unit bugs.''',
        ],
        "final": r'''Use precision/recall and alert rate vs capacity; paired labeled comparison after input correction.''',
    },
    (3, 'a'): {
        "steps": [
            r'''Manager’s $30\%$ likely means $30$ expired among $100$ reviewed $\Rightarrow 30\%$ reviewed-only rate, not site-wide unless all ads were reviewed.''',
            r'''Among all $1{,}000$ ads: minimum expired share $30/1000=3\%$ if the other $900$ are all non-expired; maximum $(30+900)/1000=93\%$ if every unreviewed ad is also expired.''',
            r'''Min case: $900$ active ads sit outside review; max case: production caught the only $70$ survivors and missed $900$ expired ads in the tail.''',
        ],
        "final": r'''$30\%$ is reviewed-only; site-wide expired share $\in[3\%,93\%]$ under extreme labeling of the $900$ unknowns.''',
    },
    (3, 'b'): {
        "steps": [
            r'''Procedure: snapshot both ranked lists; review production $100$ plus alternate $100$ (overlap allowed — log it); train model $M_p$ on production labels only, $M_a$ on alternate labels only; evaluate on a held-out uniform sample or time-shifted slice with full review.''',
            r'''Production labels overweight whatever rule the legacy ranker liked — reinforces feedback loop $4$. Alternate labels tilt toward its risk scores — may better cover high-risk unreviewed mass if scores generalize.''',
            r'''Fair compare needs double-blind review of a random $100$ (or all $1{,}000$ in staging) with expiry adjudication independent of either ranker, then compare precision@100 for each model’s ranking on that set.''',
        ],
        "final": r'''Train separate on each queue; judge on held-out fully reviewed sample; report overlap and selection bias explicitly.''',
    },
    (4, 'a'): {
        "steps": [
            r'''Equal spacing on a log-compute axis means multiplicative compute steps (e.g.\ $\times2$ per tick), not equal token increments.''',
            r'''Along the envelope, each step buys a predictable loss drop — here MoreData and Bigger both sit below Base with $\approx2\times$ compute each vs Base’s $200$M processed tokens.''',
            r'''Fixed \$/FLOP $\Rightarrow$ moving right is spending more money; diminishing returns show as shrinking vertical drops for the same horizontal step — budget buys sqrt-like loss improvements per Kaplan trend.''',
        ],
        "final": r'''Log spacing = multiplicative compute; loss drops along scaling law; budget trades \$/FLOP for incremental test-loss gains with diminishing returns.''',
    },
    (4, 'b'): {
        "steps": [
            r'''Hold architecture recipe, tokenizer, val/test split, and data mixture fixed; vary only epochs vs unique tokens under $400$M processed cap.''',
            r'''Compare: (i) MoreData-style — $200$M unique, $2$ passes; (ii) repeat Base data — $100$M unique, $4$ passes; (iii) smaller model with more passes if compute allows — to see if loss follows tokens-seen vs unique tokens.''',
            r'''$2\times$ Base compute is exactly one MoreData point — enough for a modest loss tick ($3.50\to3.45$), not for exploring very long training; “many extra tokens” in the billion-token sense needs far larger budgets per scaling laws.''',
        ],
        "final": r'''Fix splits/recipe; sweep passes vs unique tokens at $400$M processed; $2\times$ budget is small — tests one scaling hop, not huge token piles.''',
    },
    (4, 'c'): {
        "steps": [
            r'''Quality: task-specific success (human rating on product prompts, exact match on internal benchmarks). Operations: p95 latency tokens/s, memory footprint, \$ inference per 1M tokens.''',
            r'''Test loss misses toxicity, tool-use reliability, and domain shift; ops miss if the bigger checkpoint cannot meet SLA.''',
            r'''Extrapolation limits: small-$N$ runs fit power laws with error; data runs out or repeats; architecture changes break constants; inference costs superlinear in width.''',
        ],
        "final": r'''Pair task metric + latency/cost; loss alone insufficient; large-scale extrapolation needs fresh runs, not blind curve stretch.''',
    },
    (5, 'a'): {
        "steps": [
            r'''Policy “audit low $p(\text{recorded})$”: ticket 1 has $p(A)=0.35$, ticket 2 has $0.34$ — essentially tie; tie-break toward ticket 2 slightly lower agreement.''',
            r'''Policy “top $\neq$ recorded”: ticket 1’s top is $B$ ($0.40\neq A$) — eligible; ticket 2 top is $A$ — skip. Pick ticket 1.''',
        ],
        "final": r'''Low-$p(\text{recorded})$: slight favor ticket 2; mismatch policy: audit ticket 1 only.''',
    },
    (5, 'b'): {
        "steps": [
            r'''$\widehat P(A\mid\text{flag})=70/100=0.70$; $\widehat P(A\mid\text{unflag})=30/500=0.06$. Flagging enriches rare label — model scores align with hidden structure beyond volume.''',
            r'''Four strata: (1) flagged & recorded $A$; (2) flagged & not $A$; (3) unflagged & $A$; (4) unflagged & not $A$. Allocate $30$ proportional or square-root-$n$ across strata to test supervisor’s “more label error in rare bucket.”''',
            r'''Tickets rare under both definitions: assign audit label for ground-truth low-sample status via expert rubric; compare to recorded $A$ and model top class.''',
        ],
        "final": r'''Flag enriches $A$; audit $30$ across four flag$\times$label cells; expert-resolve dual-definition rare tickets.''',
    },
    (6, 'a'): {
        "steps": [
            r'''Injecting positives for unseen eligible restaurants inflates their estimated CTR/calibration, raising scores and exploration pressure — may increase their impression share after retrain if the ranker uses those scores.''',
            r'''Logged-display metrics ignore counterfactual “what if we had shown them”; improvement on shown restaurants can coexist with unfair suppression of new ones.''',
        ],
        "final": r'''Synthetic positives lift hidden-eligible scores and future share; logged metrics alone miss unseen-arm bias.''',
    },
    (6, 'b'): {
        "steps": [
            r'''Randomize $5\%$ of sessions to exploration slots: sample restaurant from eligible pool (stratified by new vs old), force display, log propensity, position, features, click. Rest $95\%$ production ranking.''',
            r'''Train $M_0$ on vanilla logs, $M_1$ with synthetic positives; score same held-out exploration impressions; compare predicted $p$ vs empirical CTR and Brier on exploration slice for new restaurants.''',
            r'''Product metric: incremental orders per 1k users with LTV guardrails; report by city/region on exploration traffic. Launch if new-restaurant calibration and order rate improve without harming incumbents beyond tolerance.''',
        ],
        "final": r'''$5\%$ randomized displays; log propensities; compare models on exploration; launch on orders/LTV with geo breakdown.''',
    },
    (7, 'a'): {
        "steps": [
            r'''$O101$: file flag $0$ — verify encoding; if means “unknown,” impute or drop from supervised set with reason.''',
            r'''$O102$ duplicate rows (days $2$ and $6$ actual) — dedupe to one registration; pick earliest registration or latest correction per business rule; one row leaked if both kept.''',
            r'''$O103$: negative cost $-20$ — data entry sign error; flip sign or null and audit carrier credit notes.''',
            r'''$O105,O106$: register after day $6$ — fine for test; ensure training snapshot on day $6$ excludes them.''',
        ],
        "final": r'''Fix $O102$ dup, $O103$ cost sign, clarify $O101$ flag; hold out post-day-$6$ registrations for test.''',
    },
    (7, 'b'): {
        "steps": [
            r'''Using actual delivery day as input at registration time leaks the target (late $\Leftrightarrow$ actual$>$promised).''',
            r'''Promised day at delivery is OK for post-hoc audit but not for “at registration” prediction unless promised day is fixed at registration — here promised column may update at delivery ($O104$ actual $8$, promised $6$).''',
            r'''File flag “Yes” on $O102$ might be entered after outcome — if training includes post-outcome edits, AUC inflates.''',
        ],
        "final": r'''Ban post-outcome fields; freeze promised-day policy at prediction time; time-based split.''',
    },
    (7, 'c'): {
        "steps": [
            r'''Train: $O101$–$O104$ (register $\le6$). Test: $O105,O106$. Neither if duplicate $O102$ row discarded or $O103$ quarantined until fixed.''',
            r'''Shuffled row split could put high-register-day orders in train and leak future seasonality; also duplicates cross-split.''',
        ],
        "final": r'''Train $\{O101,O104\}$ plus one cleaned $O102$; test $\{O105,O106\}$; avoid random row split.''',
    },
    (8, 'a'): {
        "steps": [
            r'''Hard because: unversioned data, unknown preprocessor tied to each checkpoint, missing random seeds and data snapshot hashes, no join key from serving traffic to build id.''',
            r'''Log per training run: git SHA, dependency lockfile, data manifest (paths, hashes, row counts), feature/preprocess graph version, hyperparameters, eval set id, metrics, artifact URI, promotion decision.''',
            r'''Serving link: model registry id, canary percentage timeline, request-level `model_version` + `preprocess_version` in logs for shadow replay.''',
        ],
        "final": r'''Log code+data+preprocess hashes and bind registry ids to traffic for every release.''',
    },
    (8, 'b'): {
        "steps": [
            r'''Holdout: frozen labeled orders from last month, stratified by region/channel. Metric: precision on alert-worthy cancels + calibration of risk score. Accept if $\Delta$ metric within CI vs production baseline and latency within SLA.''',
            r'''Per prediction log: `request_id`, `model_version`, `preprocess_version`, timestamp, features hash, score, alert fired, eventual outcome label when order completes.''',
        ],
        "final": r'''CI on frozen holdout; log versioned scores + join keys for delayed outcome evaluation.''',
    },
    (9, 'a'): {
        "steps": [
            r'''Method 1 (at request): Day $1$ North totals $28$ wrong / $100$ requests $=28\%$. Day $2$ North (only $B$) $8/40=20\%$. Change $-8$ pp — looks like improvement.''',
            r'''Method 2 (freeze day-$2$ map on both days): North is always $B$ only. Day $1$: $4/40=10\%$; Day $2$: $8/40=20\%$. Change $+10$ pp — deterioration.''',
            r'''Method $1$ answers “how is the North region doing as defined today?” Method $2$ answers “how did the stable North footprint perform, holding boundaries constant?”''',
        ],
        "final": r'''Request-time: $28\%\to20\%$ ($-8$ pp); fixed map: $10\%\to20\%$ ($+10$ pp); questions differ.''',
    },
    (9, 'b'): {
        "steps": [
            r'''Day $1$ after noon (North): $(8+1)/(20+10)=9/30=30\%$. Day $2$ after noon (North = $B$ pm only): $7/30\approx23.3\%$.''',
            r'''Center $B$ alone: day $1$ pm $1/10=10\%$; day $2$ pm $7/30\approx23.3\%$.''',
            r'''Composition: day $1$ pm North blended a mediocre $A$ with good $B$; day $2$ pm North is only worse $B$ — Simpson/migration mixes centers.''',
        ],
        "final": r'''North pm: $30\%\to23.3\%$; $B$ pm: $10\%\to23.3\%$; mix explains gap vs headline.''',
    },
    (9, 'c'): {
        "steps": [
            r'''`dim_center` Type 2: `center_sk`, `center_id`, `region`, `valid_from`, `valid_to`, `is_current`. Fact `fact_request`: `request_id`, `event_ts`, `center_sk` (at request), `misroute_flag`, shift.''',
            r'''Late-arriving day-$1$ $A$ pm rows on day $2$ load with `event_ts` on day $1$ $\Rightarrow$ join to `center_sk` where region=North for $A$.''',
        ],
        "final": r'''Type-2 `dim_center`; facts carry `center_sk` at request time; late day-$1$ $A$ rows bind to North version.''',
    },
    (9, 'd'): {
        "steps": [
            r'''OLTP: row-oriented, ACID, low-latency CRUD on live requests — route ticket status changes. OLAP: columnar, scan-heavy aggregates — monthly misroute dashboards.''',
            r'''Ticket updates land in OLTP (`fact_request` staging); ETL to warehouse star schema powers OLAP reports.''',
        ],
        "final": r'''OLTP for live request writes; OLAP/warehouse for regional history reports.''',
    },
    (10, 'a'): {
        "steps": [
            r'''Between 09:00 and 09:15: change at 09:12 to Up $\Rightarrow$ outage length $\in(0,12]$ minutes (down after 09:00 poll, up at 09:12). Between 09:15 and 09:30: change 09:27 $\Rightarrow$ another $(0,12]$ minutes.''',
            r'''Minimum total down $\approx0$ (infinitesimal blips). Maximum $12+12=24$ minutes down in 30 $\Rightarrow$ availability $\in[20\%,100\%]$.''',
            r'''Cannot certify $90\%$ SLA from polls alone: worst case $20\%$ availability violates SLA; best case passes.''',
        ],
        "final": r'''Downtime $[0,24]$ min; availability $[20\%,100\%]$; SLA decision impossible on polls alone.''',
    },
    (10, 'b'): {
        "steps": [
            r'''Down $2+2=4$ minutes of 30 $\Rightarrow$ availability $26/30\approx86.7\%$ — fails $90\%$ SLA.''',
            r'''Logs remove ambiguity about when failure started; polls only showed recoveries at 09:12 and 09:27.''',
            r'''Per event: `service_id`, `state`, `event_type` (down/up), `event_ts`, `source`, `incident_id`; derive overlaps for multi-service dashboards.''',
        ],
        "final": r'''True availability $\approx86.7\%$ (fail SLA); log down/up pairs; store service-scoped event stream.''',
    },
    (10, 'c'): {
        "steps": [
            r'''Option 1 hour load: $240\times12=2880$ poll rows $>1000$ cap — exceeds ingest unless compressed or sampled.''',
            r'''Option 2: $\le960$ event rows/hour within cap; 1-min delay meets 5-min freshness if processor keeps up; captures short outages via down events.''',
            r'''15-min full poll of 240 rows per wave $=960$/hour if once per 15 min? Actually $240\times4=960$/hour — fits cap but 15-min granularity hides sub-15-min outages, violating “short outages visible.”''',
            r'''Choose Option 2 (event log pipeline with aggregation), possibly with light heartbeat polls as backup.''',
        ],
        "final": r'''Pick event ingest ($\le960$/hr); 5-min poll-all exceeds 1000/hr; 15-min poll misses short outages.''',
    },
    (11, 'a'): {
        "steps": [
            r'''Pivot ($\text{minutes}$): North $A=30,B=20$; South $A=10,B=20$; East $A=40,B=35$; West $-=15,B$ only $\Rightarrow$ West $A=0$. Row sums: $50,30,75,15$. Column sums: $A=80$, $B=90$, total $170$.''',
        ],
        "final": r'''Day-$2$ pivot totals: rows $50,30,75,15$; cols $80,90$; grand $170$.''',
    },
    (11, 'b'): {
        "steps": [
            r'''Dice South$\cup$East, $B$ only: day $1$ total $1$; day $2$ $20+35=55$; change $(55-1)/1=5400\%$.''',
            r'''All regions with $B$: day $1$ $20+1=21$; day $2$ $20+20+35+15=90$; change $(90-21)/21\approx328.6\%$.''',
            r'''Difference: inclusion of North’s stable $20$ and West’s new $15$ changes baseline and growth — conditional vs broader population.''',
        ],
        "final": r'''South+East $B$: $+5400\%$; all-region $B$: $\approx+328.6\%$; filters change the story.''',
    },
    (11, 'c'): {
        "steps": [
            r'''Base detailed table rows $\approx20\times4\times5\times30=12{,}000$ per daily refresh grain (one series row per day-center-version).''',
            r'''$T1$ (day+region center rollup per homework scale): $20\times30=600$ rows. Serves all-version regional rollups for $100-x$ reports.''',
            r'''$T2$ (day+region+version): $20\times5\times30=3{,}000$ rows. Serves version-specific reports needing 30-day version splits.''',
        ],
        "final": r'''$T1=600$, $T2=3000$ at stated rollup; base $\approx12{,}000$; match table to report grain.''',
    },
    (11, 'd'): {
        "steps": [
            r'''Daily reads: $(100-x)\cdot|T1|+x\cdot|T2|=600(100-x)+3000x=60{,}000+2400x$ rows (with $|T1|=600$, $|T2|=3000$). Base-only $=100\cdot12{,}000=1{,}200{,}000$.''',
            r'''$T2$ better than base for version-specific pulls when $3000<12{,}000$ — always per report; break-even on total workload depends on $x$: savings when $60{,}000+2400x<1{,}200{,}000$ $\Rightarrow x<475$ — here any $x\le100$ benefits vs raw scans.''',
            r'''At $x=20$: reads $=60{,}000+48{,}000=108{,}000$ vs $1.2$M base $\Rightarrow$ reduction $(1.2\text{M}-108\text{k})/1.2\text{M}\approx91\%$ fewer rows/day.''',
        ],
        "final": r'''Daily rows $=600(100-x)+3000x$; at $x=20$, $\approx91\%$ fewer rows than scanning base for all $100$ reports.''',
    },
}
