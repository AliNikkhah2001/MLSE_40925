# -*- coding: utf-8 -*-
"""Notation / watch / in_words hints for MLSE HW1 theory (rewritten 2026-12-11).

Keys: (problem_number, part_id) -> {notation, watch, in_words [, visual]}
"""

HINTS = {
    (1, 'a'): {
        "notation": r'''$A,B,C$ experiment groups; $\widehat p_g$ completion rate; $\mathrm{SE}$ standard error; pp = percentage points.''',
        "watch": r'''$B-A$ is delay only, $C-B$ is the model at equal delay, $C-A$ mixes both. Offline AUC is not a completion rate.''',
        "in_words": r'''In words: three rates, three differences with their meaning, intervals to see which gaps are real, and a decision made at the current delay.''',
    },
    (1, 'b'): {
        "notation": r'''AUC (offline click ranking) versus completion (online business outcome).''',
        "watch": r'''A higher AUC does not mean more reservations; the delay and the funnel steps are separate mechanisms.''',
        "in_words": r'''In words: separate delay from model with $B$ versus $A$ and $C$ versus $B$, and log the funnel to see where the AUC gain disappears.''',
    },
    (1, 'c'): {
        "notation": r'''$A'$ current model, normal delay; $C'$ new model with the same normal delay.''',
        "watch": r'''Fresh randomisation, not reuse of $A,B,C$; the gain may differ without the delay.''',
        "in_words": r'''In words: compare current and new model at the same normal speed, using $C-B$ only as a planning guess.''',
    },
    (2, 'a'): {
        "notation": r'''$x$ model input duration; $T$ measured truth for the same scan; ratio $r=x/T$.''',
        "watch": r'''Tolerance comes from healthy data. A ratio near $60$ is a unit change, not congestion.''',
        "in_words": r'''In words: join the model input to an independent measurement of the same scan and look at the ratio.''',
    },
    (2, 'b'): {
        "notation": r'''Playbook = rule set for what to do while the outcome is unknown.''',
        "watch": r'''Do not retrain on suspect inputs; decide success and retrain conditions in advance.''',
        "in_words": r'''In words: two safe actions while we wait, each with a success criterion and a trigger for retraining.''',
    },
    (2, 'c'): {
        "notation": r'''$K$ alert capacity; precision@$K$, recall@$K$.''',
        "watch": r'''Compare systems at the same number of alerts, not at different thresholds.''',
        "in_words": r'''In words: once true outcomes arrive, rank both systems at an equal alert budget and test the difference.''',
    },
    (3, 'a'): {
        "notation": r'''$L$ labelled sample; the denominator for "expired" fractions.''',
        "watch": r'''Labels exist only for reviewed ads; the review set is not a random sample of all ads.''',
        "in_words": r'''In words: put the reported count over the right denominator and show what range of true values the data allow.''',
    },
    (3, 'b'): {
        "notation": r'''Selection bias, feedback loop, inverse-propensity weighting (IPW).''',
        "watch": r'''Both lists only contain items one model chose to show.''',
        "in_words": r'''In words: no, without a random or known-propensity sample the two lists cannot rank the models.''',
    },
    (4, 'a'): {
        "notation": r'''$L$ loss, $C$ compute, $N$ parameters, $S$ steps; power law $L\propto C^{-\alpha}$.''',
        "watch": r'''Equal steps on the compute axis are equal ratios, so use a log axis.''',
        "in_words": r'''In words: each factor-ten in compute multiplies the loss by the same constant.''',
    },
    (4, 'b'): {
        "notation": r'''Processed tokens versus unique tokens; one pass versus repeated data.''',
        "watch": r'''A second epoch is not new information; compare at equal processed tokens.''',
        "in_words": r'''In words: run the same budget one-pass and with repetition and check which loss is lower.''',
    },
    (4, 'c'): {
        "notation": r'''p95 latency; extrapolation range.''',
        "watch": r'''Extrapolating far beyond the measured compute range is a guess, not a result.''',
        "in_words": r'''In words: quality and latency metrics for an assistant, and the limits of trusting the fit.''',
    },
    (5, 'a'): {
        "notation": r'''Self-confidence $=p(\text{recorded label}\mid x)$; $\arg\max$ class.''',
        "watch": r'''Self-confidence ranks by doubt; argmax-mismatch only flags the class winner.''',
        "in_words": r'''In words: the almost-uniform request is the least confident, but only the other one disagrees by argmax.''',
    },
    (5, 'b'): {
        "notation": r'''Four cells: (minority or other) $\times$ (flagged or not).''',
        "watch": r'''$70/100$ is a class mix of the flags, not a rate of flagging.''',
        "in_words": r'''In words: divide by the class size, then audit all four cells and weight by size.''',
    },
    (6, 'a'): {
        "notation": r'''CTR click-through rate; calibration; impression.''',
        "watch": r'''Synthetic labels are assumptions; evaluation logs miss unshown restaurants.''',
        "in_words": r'''In words: fake positives inflate new restaurants' scores and their exposure, and the usual metric cannot show it.''',
    },
    (6, 'b'): {
        "notation": r'''Propensity = probability of the chosen display; Brier score.''',
        "watch": r'''Randomise request, restaurant and position, and log the propensity.''',
        "in_words": r'''In words: a small random exploration slice gives unbiased clicks to check which model is calibrated.''',
    },
    (7, 'a'): {
        "notation": r'''Label rule: late $=1$ iff delivery $-$ promised $>1$ day.''',
        "watch": r'''O102 duplicate and "Yes"; O103 negative cost.''',
        "in_words": r'''In words: check each row against the label rule and basic validity, and state assumptions.''',
    },
    (7, 'b'): {
        "notation": r'''Target leakage, duplicate leakage, temporal leakage.''',
        "watch": r'''Prediction time is registration day.''',
        "in_words": r'''In words: anything known only after delivery, duplicates and future rows can inflate the test score.''',
    },
    (7, 'c'): {
        "notation": r'''Train set, test set, "neither".''',
        "watch": r'''A label exists only from the delivery day.''',
        "in_words": r'''In words: train on orders registered and delivered by day $6$, test on those registered later; O104 has to wait.''',
    },
    (8, 'a'): {
        "notation": r'''Experiment tracker, model registry, `model_version`.''',
        "watch": r'''Two simultaneous changes cannot be separated after the fact.''',
        "in_words": r'''In words: confounded changes and lost versions, so record everything needed to rerun and link it to what is served.''',
    },
    (8, 'b'): {
        "notation": r'''Paired evaluation, recall at fixed alert rate, acceptance margin.''',
        "watch": r'''Labels arrive late; join by order id once final.''',
        "in_words": r'''In words: a frozen paired eval set with a gate on recall at fixed alerts, plus version-tagged prediction logs.''',
    },
    (9, 'a'): {
        "notation": r'''Way 1: region as at registration; way 2: today's regions for both days; pp.''',
        "watch": r'''Way 1 mixes composition change into the rate.''',
        "in_words": r'''In words: $28\%\to40\%$ versus $40\%\to40\%$; one is a snapshot, the other a like-for-like trend.''',
    },
    (9, 'b'): {
        "notation": r'''Composition (mix) effect; Simpson-type reversal.''',
        "watch": r'''Different membership makes group rates move for different reasons.''',
        "in_words": r'''In words: North rises because the good centre left; $B$'s worsening shows in South.''',
    },
    (9, 'c'): {
        "notation": r'''Fact table grain, surrogate key, SCD type 2.''',
        "watch": r'''Store counts, not rates; late rows go by event date.''',
        "in_words": r'''In words: facts keep counts per day-centre-interval, and a versioned centre dimension keeps the region history.''',
    },
    (9, 'd'): {
        "notation": r'''OLTP, OLAP, ETL/CDC.''',
        "watch": r'''Different access patterns, different systems.''',
        "in_words": r'''In words: small writes go to OLTP, big historical reports to OLAP.''',
    },
    (10, 'a'): {
        "notation": r'''Polled status with last-change time; downtime $d$.''',
        "watch": r'''A start at a read minute would have shown up in that read.''',
        "in_words": r'''In words: bound each outage's start and get the smallest and largest downtime.''',
    },
    (10, 'b'): {
        "notation": r'''Event log with start and return times.''',
        "watch": r'''Clip outages to the window.''',
        "in_words": r'''In words: with exact times the downtime is $4$ minutes, so availability is $86.7\%$.''',
    },
    (10, 'c'): {
        "notation": r'''Rows per hour $=$ services $\times$ reads per hour.''',
        "watch": r'''Capacity $1{,}000$ rows/h; freshness $5$ min.''',
        "in_words": r'''In words: poll-all at $5$ min is too large, poll-all at $15$ min is too coarse, events fit.''',
    },
    (11, 'a'): {
        "notation": r'''Cube; slice; pivot; GPU minutes.''',
        "watch": r'''Row and column totals must agree.''',
        "in_words": r'''In words: filter to day $2$ and lay regions against versions with totals.''',
    },
    (11, 'b'): {
        "notation": r'''Dice; percentage change $(new-old)/old$.''',
        "watch": r'''The filters define the number.''',
        "in_words": r'''In words: two different sub-cubes give $+16.7\%$ and $+87.5\%$ for different reasons.''',
    },
    (11, 'c'): {
        "notation": r'''Base table and aggregates $T_1$, $T_2$.''',
        "watch": r'''Rows are products of distinct values of the kept dimensions.''',
        "in_words": r'''In words: $3000$, $120$ and $600$ rows, and which reports each table can answer.''',
    },
    (11, 'd'): {
        "notation": r'''$x$ number of version-specific reports.''',
        "watch": r'''Version reports cannot be served from $T_1$.''',
        "in_words": r'''In words: compare $12000+2880x$ with $60000$ and find the break-even.''',
    },
}
