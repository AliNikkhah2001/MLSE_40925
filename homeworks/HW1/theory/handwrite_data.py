# -*- coding: utf-8 -*-
"""Condensed handwriting overrides for MLSE HW1 theory (rewritten 2026-12-11).

Keys: (problem_number, part_id) -> {steps: [str,...], final: str}
Parts not listed here use the walkthrough steps with the "why" notes dropped.
"""

OVERRIDES = {
    (1, 'a'): {
        "steps": [
            r'''Rates: $\widehat p_A=5000/100000=5.00\%$, $\widehat p_B=4.80\%$, $\widehat p_C=4.95\%$.''',
            r'''Differences: $B-A=-0.20$ pp (delay only), $C-B=+0.15$ pp (new model, same delay), $C-A=-0.05$ pp (both together).''',
            r'''Standard error of a difference $\sqrt{p_1(1-p_1)/n+p_2(1-p_2)/n}\approx0.0965$ pp for $B-A$, so $95\%$ CI $\approx\pm0.19$ pp: $B-A\in[-0.39,-0.01]$, $C-B\in[-0.04,+0.34]$, $C-A\in[-0.24,+0.14]$.''',
            r'''So the delay loss is just significant, the model gain is not, and $C-A$ is not distinguishable from $0$.''',
            r'''Decision at the current delay: do not release; cut latency, or run longer ($\approx3.3\times10^5$ visitors per arm to resolve a $0.15$ pp gain at $80\%$ power). Product impact: $-0.05$ pp of $5\%$ is about $50$ reservations per $100{,}000$ visitors.''',
        ],
        "final": r'''$5.00/4.80/4.95\%$; $B-A=-0.20$, $C-B=+0.15$, $C-A=-0.05$ pp. Only the delay effect is significant. Do not release with this delay.''',
    },
    (1, 'b'): {
        "steps": [
            r'''Latency: compare $B$ with $A$ (same model). Model: compare $C$ with $B$ (same delay).''',
            r'''Log per visitor: group, exposure time, ranking latency, impressions, clicks, booking steps and completion, so we can see where AUC helps (clicks) and where it does not (completion).''',
            r'''Offline AUC is a filter to choose which model to test, never the launch criterion: it ignores delay, position bias and the completion step.''',
        ],
        "final": r'''$B$ vs $A$ measures latency; $C$ vs $B$ measures the model; log the funnel; AUC is only a filter.''',
    },
    (5, 'b'): {
        "steps": [
            r'''Minority: $70+50=120$; others: $30+450=480$. Flag rates: $70/120=58.3\%$ versus $30/480=6.25\%$ ($9.3\times$).''',
            r'''Model disagrees far more with this class, which hints at label noise or class overlap, but a flag is only an opinion.''',
            r'''Audit all four cells (flagged/unflagged $\times$ class), e.g. $8/7/8/7$ of the $30$, then weight cell error rates by cell sizes $70,50,30,450$.''',
            r'''Requests that fit both definitions: tag as ambiguous, not as errors.''',
        ],
        "final": r'''$58.3\%$ vs $6.25\%$ flagged. Evidence of disagreement, not proof of error; stratified audit of all four cells.''',
    },
    (9, 'a'): {
        "steps": [
            r'''Way 1: day 1 North $=A+B$: $28/100=28\%$. Day 2 North $=A$: $24/60=40\%$. $+12$ pp.''',
            r'''Way 2: North $=A$ both days: $24/60=40\%$ and $24/60=40\%$. $0$ pp.''',
            r'''Way 1 reports the region as run that day (includes the move of $B$); way 2 tracks today's North centres over time.''',
        ],
        "final": r'''$28\%\to40\%$ ($+12$ pp) versus $40\%\to40\%$ ($0$ pp).''',
    },
    (10, 'a'): {
        "steps": [
            r'''Up since $08{:}55$ at $09{:}00$; up since $09{:}12$ at $09{:}15$ $\Rightarrow$ outage 1 ends $09{:}12$, starts $09{:}01$--$09{:}11$ (1 to 11 min).''',
            r'''Up since $09{:}27$ at $09{:}30$ $\Rightarrow$ outage 2 ends $09{:}27$, starts $09{:}16$--$09{:}26$ (1 to 11 min).''',
            r'''Downtime $2$ to $22$ min: availability $28/30=93.3\%$ to $8/30=26.7\%$. The $90\%$ line is $3$ min, so the table cannot decide.''',
        ],
        "final": r'''Downtime $2$--$22$ min, availability $93.3\%$--$26.7\%$; cannot decide $90\%$.''',
    },
    (11, 'd'): {
        "steps": [
            r'''Choice $T_1$: $120(100-x)+3000x=12000+2880x$. Choice $T_2$: $100\times600=60000$.''',
            r'''$60000<12000+2880x\iff x>16.67$, so smallest integer $x=17$.''',
            r'''$x=20$: $T_2$ reads $60000$ versus base alone $300000$, a reduction of $80\%$.''',
        ],
        "final": r'''$12000+2880x$ vs $60000$; $T_2$ better from $x=17$; $80\%$ reduction at $x=20$.''',
    },
}
