# -*- coding: utf-8 -*-
"""Notation / watch / in_words hints for MLSE HW1 theory.

Keys: (problem_number, part_id) -> {notation, watch, in_words [, visual]}
"""

HINTS = {
    (1, 'a'): {
        "notation": r'''$A,B,C$ experiment arms; $\widehat r_g$ booking rate; “pp” = percentage points (absolute percent differences).''',
        "watch": r'''Do not confuse offline ROC AUC with booking rate. $C-B$ is model at matched delay; $B-A$ is delay only.''',
        "in_words": r'''In words: turn booking counts into three percents, subtract in pp, and decide rollout based on online business impact with delay still on.''',
    },
    (1, 'b'): {
        "notation": r'''$B$ vs $A$ latency contrast; $C$ vs $B$ model contrast.''',
        "watch": r'''Logging must timestamp exposure before outcomes.''',
        "in_words": r'''In words: split delay harm from ranking lift and record funnels so causal reads are possible.''',
    },
    (1, 'c'): {
        "notation": r'''$C'$ fast new model arm.''',
        "watch": r'''Power drops when effect size shrinks.''',
        "in_words": r'''In words: redesign removes the slow-production arm if only ship decision matters.''',
    },
    (2, 'a'): {
        "notation": r'''$x$ model input duration; $T$ ground truth; ratio $r=x/T$.''',
        "watch": r'''Unit bugs often look like ~$\times60$ scale.''',
        "in_words": r'''In words: same-day join test decides measurement vs operations.''',
    },
    (2, 'b'): {
        "notation": r'''Fallback ignores duration feature.''',
        "watch": r'''Do not retrain on dirty units first.''',
        "in_words": r'''In words: patch measurement before burning a training cycle.''',
    },
    (2, 'c'): {
        "notation": r'''Precision/recall on week-old labels.''',
        "watch": r'''Alert rate is an ops metric.''',
        "in_words": r'''In words: compare models on same labeled parcels after fix.''',
    },
    (3, 'a'): {
        "notation": r'''$30/100$ reviewed vs $30/1000$ inventory.''',
        "watch": r'''Manager quote mixes denominators.''',
        "in_words": r'''In words: bound unknown ads with best/worst cases.''',
    },
    (3, 'b'): {
        "notation": r'''Two training queues; held-out reviewed set.''',
        "watch": r'''Training lists are not random samples.''',
        "in_words": r'''In words: need common evaluation with full labels.''',
    },
    (4, 'a'): {
        "notation": r'''Compute on log scale; processed tokens.''',
        "watch": r'''Equal spacing $\neq$ equal tokens.''',
        "in_words": r'''In words: budgets multiply across ticks.''',
    },
    (4, 'b'): {
        "notation": r'''Base vs MoreData compute anchor.''',
        "watch": r'''Fix data recipe when comparing epochs.''',
        "in_words": r'''In words: $2\times$ budget is one hop, not huge data.''',
    },
    (4, 'c'): {
        "notation": r'''Serving latency + task KPI.''',
        "watch": r'''Loss $\neq$ product quality.''',
        "in_words": r'''In words: deployment needs ops metrics too.''',
    },
    (5, 'a'): {
        "notation": r'''$p_{\text{model}}(A)$; recorded label $A$.''',
        "watch": r'''Policies differ: low confidence vs mismatch.''',
        "in_words": r'''In words: pick ticket 1 under mismatch rule.''',
    },
    (5, 'b'): {
        "notation": r'''Flag enrichment $70/100$ vs $30/500$.''',
        "watch": r'''Strata need adjudication for dual definitions.''',
        "in_words": r'''In words: stratify audits, don't trust supervisor without data.''',
    },
    (6, 'a'): {
        "notation": r'''Eligible-but-unshown restaurants.''',
        "watch": r'''Synthetic labels can over-correct.''',
        "in_words": r'''In words: logs omit counterfactual displays.''',
    },
    (6, 'b'): {
        "notation": r'''$5\%$ randomized exploration bucket.''',
        "watch": r'''Log propensities for unbiased CTR.''',
        "in_words": r'''In words: experiment supplies labels missing from logs.''',
    },
    (7, 'a'): {
        "notation": r'''Order ids $O101$–$O106$; calendar days.''',
        "watch": r'''Duplicates and negative cost are red flags.''',
        "in_words": r'''In words: clean rows before any split.''',
    },
    (7, 'b'): {
        "notation": r'''Prediction time vs delivery time columns.''',
        "watch": r'''Actual delivery leaks late label.''',
        "in_words": r'''In words: freeze as-of registration features.''',
    },
    (7, 'c'): {
        "notation": r'''Train register $\le6$; test $>6$.''',
        "watch": r'''Random row split is unsafe.''',
        "in_words": r'''In words: time split mirrors deployment.''',
    },
    (8, 'a'): {
        "notation": r'''Lineage: code, data hash, preprocess version.''',
        "watch": r'''Weights alone omit tokenizer/preprocess.''',
        "in_words": r'''In words: registry must point to build graph.''',
    },
    (8, 'b'): {
        "notation": r'''Frozen holdout + delayed outcome join keys.''',
        "watch": r'''Store `request_id` on every score.''',
        "in_words": r'''In words: CI gate + post-label evaluation.''',
    },
    (9, 'a'): {
        "notation": r'''North counts; request-time vs fixed map.''',
        "watch": r'''Migrating center changes denominators.''',
        "in_words": r'''In words: same numbers, opposite trends.''',
    },
    (9, 'b'): {
        "notation": r'''After-noon shift slice.''',
        "watch": r'''$B$ alone $\neq$ blended North.''',
        "in_words": r'''In words: composition drives Simpson effects.''',
    },
    (9, 'c'): {
        "notation": r'''SCD Type 2 `center_sk`.''',
        "watch": r'''Late facts use event-time version.''',
        "in_words": r'''In words: never rewrite history rows.''',
    },
    (9, 'd'): {
        "notation": r'''OLTP vs OLAP roles.''',
        "watch": r'''Do not BI-scan primary OLTP.''',
        "in_words": r'''In words: write path vs read analytics path.''',
    },
    (10, 'a'): {
        "notation": r'''Poll times 09:00/15/30; last_change.''',
        "watch": r'''Availability interval not point.''',
        "in_words": r'''In words: bounds, not certification.''',
    },
    (10, 'b'): {
        "notation": r'''Down at 09:10/09:25.''',
        "watch": r'''Need paired down/up events.''',
        "in_words": r'''In words: $\approx86.7\%$ fails SLA.''',
    },
    (10, 'c'): {
        "notation": r'''Ingest cap 1000 rows/hr; 240 services.''',
        "watch": r'''15-min poll hides short outages.''',
        "in_words": r'''In words: events beat brute poll.''',
    },
    (11, 'a'): {
        "notation": r'''OLAP slice/pivot on day 2.''',
        "watch": r'''Empty cell vs zero.''',
        "in_words": r'''In words: reshape filtered facts.''',
    },
    (11, 'b'): {
        "notation": r'''Dice regions; $\%$ change day1$\to$2.''',
        "watch": r'''Filter changes baseline.''',
        "in_words": r'''In words: 5400\% vs 329\% story.''',
    },
    (11, 'c'): {
        "notation": r'''$T1,T2$ row counts 600/3000.''',
        "watch": r'''Match grain to report.''',
        "in_words": r'''In words: preaggregate for scan savings.''',
    },
    (11, 'd'): {
        "notation": r'''$x$ version-specific reports.''',
        "watch": r'''Reads $=600(100-x)+3000x$.''',
        "in_words": r'''In words: $\approx91\%$ savings at $x=20$.''',
    },
}
