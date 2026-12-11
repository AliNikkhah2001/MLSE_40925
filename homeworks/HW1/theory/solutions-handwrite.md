# MLSE 40925 — Machine Learning Systems Engineering — Homework 1 · handwriting sheet

*Fall 1405 (2026)*

Handwriting sheet for Homework 1 theory. Every part keeps the full correct derivation and the final statement, but drops study-only prose (notation hints, in-words paraphrases, warm-up examples, why-asides, corner commentary). Use this to copy onto paper; keep the detailed walkthrough open when you want intuition.

## Problem 1. Launching a new ranking model (17)

A booking site tests a new hotel-ranking model to raise completed reservations. On past visits not used for training, ROC AUC for click prediction went from $0.80$ to $0.84$: the new model ranks clicked hotels above unclicked ones better. In the online experiment each visitor is randomly assigned to one group and can complete at most one reservation. Prices, hotel availability and page layout are identical and users do not affect each other. The new model answers more slowly, so the site added delay to group $B$ to make the waiting time per request type equal in $B$ and $C$. Completion rate = share of the group's visitors who completed a reservation. Group $A$: current model, normal delay, $100{,}000$ visitors, $5{,}000$ reservations. Group $B$: current model with the same delay as $C$, $100{,}000$ visitors, $4{,}800$ reservations. Group $C$: new model, same delay as $B$, $100{,}000$ visitors, $4{,}950$ reservations.

### (a) Completion rates and what each gap measures

**Question.** Compute each group's completion rate. Write $B-A$, $C-B$ and $C-A$ in percentage points and say what each difference measures. Decide about a general release of the new model with its current delay; explain qualitatively how the experiment's uncertainty and the largest drop the product can tolerate enter your decision. (5.5 pts)

**Write.**

1. Rates: $\widehat p_A=5000/100000=5.00\%$, $\widehat p_B=4.80\%$, $\widehat p_C=4.95\%$.

2. Differences: $B-A=-0.20$ pp (delay only), $C-B=+0.15$ pp (new model, same delay), $C-A=-0.05$ pp (both together).

3. Standard error of a difference $\sqrt{p_1(1-p_1)/n+p_2(1-p_2)/n}\approx0.0965$ pp for $B-A$, so $95\%$ CI $\approx\pm0.19$ pp: $B-A\in[-0.39,-0.01]$, $C-B\in[-0.04,+0.34]$, $C-A\in[-0.24,+0.14]$.

4. So the delay loss is just significant, the model gain is not, and $C-A$ is not distinguishable from $0$.

5. Decision at the current delay: do not release; cut latency, or run longer ($\approx3.3\times10^5$ visitors per arm to resolve a $0.15$ pp gain at $80\%$ power). Product impact: $-0.05$ pp of $5\%$ is about $50$ reservations per $100{,}000$ visitors.

**Answer.** $5.00/4.80/4.95\%$; $B-A=-0.20$, $C-B=+0.15$, $C-A=-0.05$ pp. Only the delay effect is significant. Do not release with this delay.

### (b) Is it latency, or does AUC just not translate?

**Question.** One team member blames the drop in completion rate on waiting time. Another says better click prediction does not necessarily raise completions proportionally. Which comparison in the table examines the role of delay? To examine the second explanation, which events do you record along the path from click to completed reservation, and which groups do you compare? What does AUC on past data contribute to choosing the model for the experiment on real users? (6 pts)

**Write.**

1. Latency: compare $B$ with $A$ (same model). Model: compare $C$ with $B$ (same delay).

2. Log per visitor: group, exposure time, ranking latency, impressions, clicks, booking steps and completion, so we can see where AUC helps (clicks) and where it does not (completion).

3. Offline AUC is a filter to choose which model to test, never the launch criterion: it ignores delay, position bias and the completion step.

**Answer.** $B$ vs $A$ measures latency; $C$ vs $B$ measures the model; log the funnel; AUC is only a filter.

### (c) What if the new model were as fast as group $A$?

**Question.** Suppose the team brings the new model's response time down to that of group $A$ without changing the hotel order. To decide about releasing this version, specify the visitor experience in each group of a fresh experiment. Which difference in the table says something about the fresh experiment's result? Why might the size of the ranking effect change with less delay? (5.5 pts)

**Write.**

1. Fresh groups: $A'$ = current model with normal delay; $C'$ = new model with the same normal delay (random assignment, same prices and availability). The extra slow group $B$ is not needed any more because nobody is delayed.

2. The table difference that speaks to this is $C-B=+0.15$ pp, because it is also "new ranking versus old ranking at equal delay". If effects add up, the fresh result $C'-A'$ should be close to $+0.15$ pp. The differences $B-A$ (delay) and $C-A$ (delay plus model) no longer apply, since the delay is gone.

3. Why the effect may differ: (i) interaction. At high delay many visitors leave before they see the ranked list, so ranking quality can only help the patient ones; with normal delay more visitors reach the list, and the ranking effect may grow. (ii) The base rate differs ($4.80\%$ in $B$ versus $5.00\%$ in $A$), so the same relative lift is a different number of pp. (iii) The estimate $+0.15\pm0.19$ pp itself is noisy, so the fresh result may differ by chance.

**Answer.** Fresh experiment: $A'$ current model and $C'$ new model, both at normal delay. Use $C-B=+0.15$ pp as the prior estimate of the effect; it may shift because delay and ranking can interact and the estimate is noisy.

## Problem 2. Checking quality after deploying a model (17)

A postal system flags parcels that may arrive more than one day late. One model input is the processing time of the parcel at the distribution centre, which the model reads as hours. Right after an update of the sender system at one centre, the median of the numbers that centre sends goes from $0.5$ to $30$. The share of flagged parcels at that centre also rises from $4\%$ to $18\%$; other centres show no change. Seven days later it becomes known whether each parcel really arrived more than a day late. Engineers consider two hypotheses: the centre now sends minutes instead of hours (unit change), or real congestion (processing really took long). Entry and exit times of a sample of parcels before and after the update can be obtained the same day from independent records. A fallback system, tested independently and joined to the model input by parcel ID, raises alerts without using processing time.

### (a) Same-day test of the model input

**Question.** In the CRISP-ML(Q) framework, design a test with independent data that can check the model input the same day. How large a difference between the two measurements is acceptable? What result favours a unit change and what result favours congestion? What do you conclude from the rise in the alert share, and what data do you need to evaluate the alerts correctly? (6 pts)

**Write.**

1. Data understanding / validation stage of CRISP-ML(Q): take a random sample of parcels from this centre before and after the update (and a control sample from an unchanged centre). From the independent entry and exit scans compute $T_{\mathrm{ref}}=t_{\text{exit}}-t_{\text{entry}}$ in hours. Join to the model input $x$ by parcel ID and compute $r=x/T_{\mathrm{ref}}$ (or $\log x-\log T_{\mathrm{ref}}$).

2. Acceptable difference: take it from the pre-update sample (and the control centre) where $x$ is known to be fine. If $95\%$ of those ratios fall in about $[0.8,1.25]$, treat $|\log r|\lesssim0.2$ as agreement. A single post-update median far outside that band, for example $\operatorname{median}(r)=60$, is not noise.

3. Unit change: $T_{\mathrm{ref}}$ stays near its old values (median about $0.5$ h $=30$ min), but $x$ is about $60\,T_{\mathrm{ref}}$ for essentially every parcel. This matches the data exactly: $30/0.5=60$. Congestion: $x$ tracks $T_{\mathrm{ref}}$ ($r\approx1$) and $T_{\mathrm{ref}}$ itself has moved up to a median around $30$ h. A mixture (some scanners converted) shows two clusters of $r$, near $1$ and near $60$.

4. Alert share ($4\%\to18\%$): it cannot distinguish the hypotheses. With inflated $x$ the model sees "very slow centre" and flags many parcels that are fine (false alarms); under real congestion more parcels truly are late. To score alerts I need the true outcome (more than one day late or not) for *all* parcels of this centre, flagged and unflagged, before and after the update, plus the fallback's alerts, so that precision, recall and false-alarm rate can be computed once the seven days are over.

**Answer.** Independent-scan test on the same parcels: $r=x/T_{\mathrm{ref}}$, tolerance learned from healthy data. $r\approx60$ (tight) $\Rightarrow$ unit change; $r\approx1$ with larger $T_{\mathrm{ref}}$ $\Rightarrow$ congestion. The $4\%\to18\%$ flag share is ambiguous; evaluating alerts needs labels for all parcels of the centre.

### (b) What to do until the outcome is known

**Question.** In each of the two cases, "unit change" and "real congestion", what do you do with the model input and the alert system until the real outcome is known? If you correct the input, how do you measure the success of the correction? In each case, what evidence could justify retraining? (5.5 pts)

**Write.**

1. Unit change. Input: convert at the boundary ($x\leftarrow x/60$ for that sender, versioned and logged), reprocess the affected window and re-score. Alerts: mark alerts generated from the corrupted input as unreliable, re-issue alerts for parcels still in transit, and let the fallback system carry this centre meanwhile; other centres unchanged.

2. Real congestion. Input: leave it alone, because it is valid. Alerts: keep them on (they are probably right), make sure the centre can handle the alert volume, and run the fallback in shadow mode to compare. Do not "fix" a correct input.

3. Success of the input correction: (i) the same-day check gives $\operatorname{median}(r)$ back inside the healthy tolerance; (ii) the centre's input median returns near $0.5$ and its flag share returns to about $4\%$ (within the normal day-of-week band) and matches other centres and the fallback; (iii) after seven days, precision and recall at this centre are back to their pre-update level.

4. Retraining is justified only if, with a verified-valid input, performance on labelled outcomes is still worse than baseline: calibration drift, a new regime of processing times outside the training range, or a changed relationship between processing time and lateness (new routing). For a pure unit bug retraining is not needed: weights are fine once the unit is right.

**Answer.** Unit change: convert and backfill, suppress corrupted alerts, use fallback meanwhile. Congestion: keep input and alerts, add capacity, shadow the fallback. Success: $r$ in tolerance, input median about $0.5$, flag share about $4\%$, labelled precision/recall at baseline. Retrain only if a valid input still shows degraded labelled performance or a new data regime.

### (c) Primary system versus fallback after the true outcomes

**Question.** After the real outcomes are known, on which criterion do you compare the main system with valid input and the fallback system on the same parcels of this centre? How do you account for the centre's capacity to handle alerts? (5.5 pts)

**Write.**

1. Same parcels, same labels (late by more than a day within seven days). Compute for each system precision, recall, false-alarm rate and PR-AUC on the centre's parcels, with bootstrap intervals over parcels because the two systems score the same parcels (paired).

2. Capacity: let $K$ be the number of alerts the centre can actually handle per day. Rank each system's parcels by score, flag the top $K$ and report precision@$K$ and recall@$K$ (equivalently choose each threshold so both systems raise the same number of alerts). Also report the overlap: caught by both, only by the main system, only by the fallback.

3. If costs are known, add the cost view $C_{\text{late}}\cdot\text{missed}+C_{\text{alert}}\cdot\text{false alarms}$ at the same $K$. Compare before and after the update and against the other centres, to separate a model problem from a lingering input problem.

**Answer.** Compare on the same labelled parcels at equal alert budget $K$ (precision@$K$, recall@$K$, paired bootstrap), plus overlap and cost at that $K$; report each system's raw alert count.

## Problem 3. Feedback loop and observed data (16)

A classifieds site can review $100$ ads per day out of $1{,}000$ ads currently displayed. Reviewers only record whether an ad that was reviewed is expired. The current model each day lists $100$ ads for review *before* review, and this choice determines which results enter next week's training data and so closes the feedback loop. Today reviewers found $30$ expired ads in the current list; the other $900$ ads were not examined. For comparison the team ran another model on the same $1{,}000$ ads; its replacement list of the $100$ ads with highest expiry probability shares no member with the current list, and its ads were not reviewed.

### (a) The manager's "$30\%$ of ads are expired" 

**Question.** A manager says "today $30\%$ of the site's ads were expired". Identify the denominator of the $30\%$. For all $1{,}000$ ads compute the smallest and largest share consistent with the data and describe the status of the unreviewed ads in each case. (7.5 pts)

**Write.**

1. The manager's $30\%$ is $30/100$: expired ads over the $100$ *reviewed* ads in the current list, not over the $1{,}000$ ads on the site.

2. Smallest share: none of the $900$ unreviewed ads is expired, so $30/1000=3\%$. Largest share: all $900$ unreviewed ads are expired too, so $(30+900)/1000=93\%$.

3. Moreover the reviewed list is not a random sample: it contains the ads the current model considers most likely expired. So $30\%$ is more likely above than below the site-wide rate, but even that direction depends on the model being good; random sampling would be needed to estimate the site share.

**Answer.** Denominator $100$ reviewed ads. Site-wide share is between $30/1000=3\%$ (all $900$ unreviewed ads not expired) and $(30+900)/1000=93\%$ (all $900$ expired).

### (b) Can the two lists teach us which model is better?

**Question.** Suppose for a one-shot comparison you have $100$ extra reviews and record the status of the alternative list's ads on the same day. You retrain two versions of one model separately: one only with labels of the current list and the other only with labels of the alternative list. Can you tell from these data which version better identifies expired ads outside both lists? Explain how the way each list is selected affects the answer and what data you need for the comparison. (8.5 pts)

**Write.**

1. Labels exist only for ads in the current list (reviewed today) and the alternative list (the extra reviews): $200$ ads. For the other $800$ ads, including the ones outside both lists that we care about, there is no ground truth. So no evaluation on "ads outside both lists" is possible with these data.

2. Evaluating each version on the list it was not trained on is also biased: both lists are non-random top-$100$ picks from different rankers, concentrated in the high-risk region (selection bias, covariate shift). A model trained on its own list will look good on that list and neither model is tested where ads look unremarkable.

3. Needed: a random sample of ads from outside both lists, reviewed and labelled (or a randomized exploration slice of the daily $100$ with known selection probabilities so that inverse-probability weights can correct the bias). Use it as a common test set for both versions, compare e.g. precision@$100$ or the expired share among each model's top-ranked ads, and record the original selection probabilities.

**Answer.** No. Only $200$ ads are labelled and each list is a non-random selection by a different model; ads outside both lists have no labels. Add a random (or known-probability) reviewed sample outside both lists and compare both versions on it.

## Problem 4. Training cost and loss of a language model (8)

Figure 1 of Kaplan et al. (2020), *Scaling Laws for Neural Language Models*: the vertical axis is next-token test loss. In the left plot the orange line is the envelope of the lowest test loss at each compute budget, $L=(C_{\min}/2.3\cdot10^{8})^{-0.050}$. In the hypothetical experiment of the table all three runs have the same compute and use the same validation and test sets. All data come from one source with one selection method; "dataset size" is the number of tokens before repetition, "processed tokens" counts every time a token is read in training. For fixed model and recipe, compute is roughly proportional to processed tokens. Table (parameters, dataset tokens, processed tokens in millions; test loss): Base $50/100/200$, $3.50$; More data $50/200/200$, $3.20$; Bigger model $100/100/100$, $3.45$.

### (a) Equal steps on the compute axis

**Question.** In the left plot, what change in the amount of computation do equal distances on the horizontal axis represent? How does the test loss on the orange line change over such distances? With a fixed price per compute unit, what does this trend mean for the training budget? Explain from the figure. (2 pts)

**Write.**

1. The compute axis is logarithmic, so equal horizontal distances are equal *multiplicative* changes of compute (for example $\times10$ per decade), not equal additions.

2. The orange line is straight on log--log axes: $L\propto C^{-0.050}$. Each $\times10$ in compute multiplies the loss by $10^{-0.050}\approx0.891$ (about $11\%$ lower), and each doubling by $2^{-0.050}\approx0.966$ (about $3.4\%$ lower).

3. Fixed price per compute unit means cost is proportional to $C$. So each fixed percentage improvement of loss costs a fixed *multiple* of the budget: returns diminish. To cut the loss by half would need $2^{1/0.05}=2^{20}\approx10^{6}$ times the compute. Budgets should be planned in multiplicative steps and compared with the value of a small loss gain.

**Answer.** Equal horizontal steps $=$ same multiplicative factor of compute. Loss falls by a constant factor per step ($\times0.891$ per $\times10$, $\times0.966$ per $\times2$); with a fixed price per unit, each equal relative loss gain needs a constant multiple of budget, i.e. diminishing returns.

### (b) Is more training on the same data worth it?

**Question.** For the next run you have at most twice the budget of the base run. Take the "more data" run as the basis of comparison and design an experiment to test whether processing more tokens from the same dataset is worth the extra cost. Roughly how many processed tokens does this budget buy? What do you hold fixed, and on what basis do you choose longer training? (3 pts)

**Write.**

1. Budget: cost is proportional to processed tokens at fixed model, so twice the Base budget is about $2\times200\text{M}=400$M processed tokens (the 50M-parameter model).

2. Experiment: starting from the More-data setup ($200$M unique tokens, loss $3.20$ after one pass), train a second run for $400$M processed tokens, i.e. two passes over the same $200$M tokens. Compare held-out loss, and read a checkpoint at $300$M too. If fresh tokens can be obtained, a run on $400$M *unique* tokens is the best-case reference for how much repetition costs.

3. Fixed: model size and architecture, tokenizer, data source and selection, optimizer, batch size, learning-rate *shape* (retuned to the new length: cosine decay to the end of each run, not a truncated schedule), validation and test sets, random seeds (several seeds to see noise).

4. Criterion: choose the longer run if the validation loss gain $\Delta L=L_{200\mathrm M}-L_{400\mathrm M}$ is larger than the seed noise and worth the doubled cost compared with the best alternative use of that compute (for instance the $0.05$ gain of the bigger model at the same cost in the table), and if the train--validation gap is not widening (no sign of overfitting to repeated tokens).

**Answer.** Budget $\approx400$M processed tokens ($2\times$ Base). Train $400$M processed on the same $200$M unique tokens versus the $200$M one-pass run; hold model, data source, tokenizer, optimizer, LR-shape, evaluation sets and seeds fixed; extend if $\Delta L$ exceeds noise, beats alternatives per unit compute, and the validation gap does not grow.

### (c) Metrics for the internet assistant and extrapolation

**Question.** The team wants to deploy one of the table's models as an internet assistant. Propose one answer-quality metric and one system-performance metric and explain why a lower test loss is not sufficient to predict these two metrics. If the team wants to train the model at a much larger scale, what is the limitation of an estimate of the loss from the figure's trends? (3 pts)

**Write.**

1. Quality metric: fraction of answers rated correct and helpful by human raters (or exact-match accuracy on a held-out set of real assistant tasks). System metric: $95$th-percentile response latency (and tokens per second), or serving cost per request.

2. Test loss averages next-token cross-entropy over a text distribution. It does not measure factuality, instruction following, refusal or safety behaviour, or distribution shift from the test text to real queries. And it ignores serving: a bigger model that lowers loss also raises latency, memory and cost per request, which training compute does not capture.

3. Extrapolation to a much larger scale: the fit is a power law estimated over a limited range of compute; the exponent has an error that is multiplied over many orders of magnitude, the curve can bend or flatten at an irreducible-loss floor, more compute at fixed data causes repetition, hyperparameters and architecture may need to change, and the figure itself gives only test loss, not downstream quality.

**Answer.** Quality: human-rated correct/helpful rate. System: p95 latency (or cost/request). Loss is only a proxy and ignores task success and serving. Extrapolation is limited by exponent error, finite fit range, data repetition, and floors.

## Problem 5. Re-reviewing labels with the model's predictions (4)

A model classifies support requests. It marks $100$ requests for re-review, and $70$ of them carry the label of a minority class. Among the $500$ requests it did not mark, $50$ carry this same label. This class's definition overlaps with another class for some requests. The review budget is $30$ requests. To prioritise, the team takes the probability that the model's output gives to the class recorded as the request's label (self-confidence score) and reviews lower probabilities first. Each request is scored by a model that did not see it in training (out-of-sample prediction).

### (a) Which of two requests is reviewed first?

**Question.** For two requests whose recorded label is $A$ the model reports probabilities of classes $(A,B,C)$: first request $(0.35,0.40,0.25)$, second request $(0.34,0.33,0.33)$. If only one request can be reviewed, which does the above method prioritise? If only requests whose most probable class differs from the recorded label may be flagged, which request is chosen? (2 pts)

**Write.**

1. Self-confidence (lowest $p(\text{recorded label})$ first): first $=0.35$, second $=0.34$. The second is lower, so the method prioritises the **second** request.

2. Argmax-disagreement rule: first request has argmax $B$ ($0.40$) which differs from $A$, so it is flagged; second request has argmax $A$ ($0.34$), which equals the recorded label, so it is not flagged. Chosen: the **first** request.

**Answer.** Self-confidence ranks the second request first ($0.34<0.35$); the argmax-mismatch rule picks the first request (argmax $B\neq A$).

### (b) Is label error really higher in the minority class?

**Question.** The supervisor sees $70$ of $100$ flagged requests have the minority label and concludes "label error is higher in this class". Compute the share flagged separately among all requests with the minority label and among all requests with other labels. What do these ratios say about model behaviour? To check the claim, how do you split the $30$ reviews among the four groups from label type and flag status? How do you label requests consistent with both class definitions? (2 pts)

**Write.**

1. Minority: $70+50=120$; others: $30+450=480$. Flag rates: $70/120=58.3\%$ versus $30/480=6.25\%$ ($9.3\times$).

2. Model disagrees far more with this class, which hints at label noise or class overlap, but a flag is only an opinion.

3. Audit all four cells (flagged/unflagged $\times$ class), e.g. $8/7/8/7$ of the $30$, then weight cell error rates by cell sizes $70,50,30,450$.

4. Requests that fit both definitions: tag as ambiguous, not as errors.

**Answer.** $58.3\%$ vs $6.25\%$ flagged. Evidence of disagreement, not proof of error; stratified audit of all four cells.

## Problem 6. Display bias and evaluation of a recommender (6)

In a food-ordering app, for every open restaurant within the user's delivery range the model estimates the click probability if displayed. The app records whether the user clicked only for real impressions. The model is retrained weekly on the same data. Prediction quality on recorded impressions has improved. Among eligible restaurants, new ones are shown less than established ones. The team may change the display policy in at most $5\%$ of requests.

### (a) Synthetic positives for restaurants never shown

**Question.** A team member proposes adding, for eligible restaurants that were not displayed, a sample with a synthetic positive (click) label to the training data. What effect can this have on the estimated click probability for new restaurants and on their share of next week's impressions? Why is better performance on recorded impressions not enough to examine this effect? (2 pts)

**Write.**

1. Fake positives are not observed behaviour. They push the model's estimated click probability for new restaurants *up*, so they become miscalibrated (overestimated) relative to the true click rate.

2. Because the ranker shows what it scores highly, new restaurants would likely be shown more next week, so their impression share rises. If the true click rate is lower, users are shown many weak options: wasted impressions and a hit to the product metric. The loop can also lock in whatever the fake labels say.

3. Quality on recorded impressions cannot judge this: those logs contain only restaurants that were shown, chosen by the old policy, so new restaurants are rare and unrepresentative there; the effect we care about (what would have happened if they had been shown) never appears in that evaluation. Better metrics on shown restaurants can coexist with a worse estimate for unseen ones.

**Answer.** Synthetic positives inflate predicted click probability for new restaurants and raise their next-week impression share; recorded-impression metrics cannot see this because unseen restaurants are mostly missing there. Real exposure data are needed.

### (b) A $\le5\%$ experiment

**Question.** With a display-policy change in at most $5\%$ of requests, design an experiment to see what effect a model trained with synthetic labels has on the click-probability estimate for new restaurants, and whose estimates are closer to the real click rate. Explain how you choose the request, restaurant and display position. What data do you record, and how do you compare the two models' predictions with the real click rate? Propose one product metric for the display decision and say to which geographic breakdown you report results. (4 pts)

**Write.**

1. Choose requests: randomly select $\le5\%$ of requests (by user or session, uniformly, stratified by city). In them insert one eligible *new* restaurant, chosen uniformly at random from the eligible new restaurants, into a randomly chosen slot among the top positions, with the usual page otherwise. The other $95\%$ run the production policy.

2. Record per exposure: request id, user and time, restaurant, position, the selection probability (propensity) of this restaurant and slot, both models' predicted click probabilities *at display time* ($M_0$ trained on normal logs, $M_1$ with synthetic labels), and whether the user clicked (and ordered).

3. Compare predictions with the real click rate on these exposures: for each model, calibration curve and mean predicted versus observed CTR (overall, by position, by city and by restaurant age), plus Brier score or log-loss. The model with lower calibration error and Brier score on the exploration data is closer to the real click rate; give intervals by bootstrap over requests.

4. Product metric: orders per $1{,}000$ sessions (or revenue per session), with guardrails (delivery time, cancellations, effect on established restaurants). Report by city or delivery zone (geographic breakdown), because supply density and demand differ.

**Answer.** Randomise $5\%$ of requests, pick a new restaurant and slot at random, log propensity, positions and both models' predictions, compare calibration (mean predicted vs observed CTR, Brier) on those exposures. Product metric: orders per $1{,}000$ sessions, reported per city/zone.

## Problem 7. Data quality before training (6)

A shipping team wants to predict, when an order is registered, whether it will arrive more than one day after its promised date. The day numbers are in one month. Table (order, registration day, promised date, actual delivery, shipping cost, file label): O101: $1,3,3,40$, label $0$. O102: $2,4,6,50$, label Yes (appears twice). O103: $3,4,5,-20$, label $0$. O104: $4,6,8,30$, label $1$. O105: $7,8,10,45$, label $1$. O106: $8,9,10,60$, label $0$.

### (a) Which rows need review or repair

**Question.** Using order IDs, say which rows need review or repair and what you do with each case. Write your assumptions. (2 pts)

**Write.**

1. Lateness $=$ actual $-$ promised: O101 $0$, O102 $2$, O103 $1$, O104 $2$, O105 $2$, O106 $1$. With "more than one day" the labels should be $0,1,0,1,1,0$. The file agrees (O102 as Yes $=1$), so the labelling rule is consistent; O103 and O106 are exactly one day late and correctly $0$.

2. O102 is duplicated: keep one row (assume the rows are identical copies, same time stamps) and drop the other; otherwise it is double-weighted and, in a random split, can sit in both train and test. Its label is written as Yes: normalise to $1$.

3. O103 has shipping cost $-20$: invalid for a cost. Assume a sign error or a refund: check the source; if unresolved set the cost to missing and impute, or keep the row only with the cost flagged. Do not train on a negative cost silently.

4. Also check the columns: actual delivery and the label are known only *after* delivery, so they must not be used as features for a prediction made at registration.

**Answer.** Fix O102 (drop the duplicate, Yes$\to1$), review O103 (cost $-20$ invalid), check the label rule (all other rows consistent), and keep actual delivery out of the features.

### (b) How could information leak?

**Question.** How can information leak in this dataset and what effect can it have on the validity of the test result? Answer with attention to the time of prediction and the table's columns. (2 pts)

**Write.**

1. Target leakage: *actual delivery* (and anything derived, such as lateness) is determined after the prediction moment, and the label is a function of it. Used as a feature, test accuracy is inflated while the real system, which does not know the delivery date yet, cannot supply it.

2. Duplicate leakage: O102 appears twice; a random split can put one copy in train and the other in test, so the model is tested on a row it has memorised.

3. Temporal leakage: a random split mixes later orders into training and tests on earlier ones, using future information (and a label such as O104's that is only known at day $8$) to predict the past; the real use is forward-looking.

**Answer.** Leaks: actual delivery (target leakage), duplicate O102 across train/test, and a random time-blind split. All inflate test accuracy and break validity of the test result for live orders.

### (c) Train at the end of day 6, test afterwards

**Question.** You train the model at the end of day $6$ and test it on orders registered afterwards. Assume each order's label is available on its delivery day and that, by the end of day $6$, the valid cost at registration time of order O103 has been recovered. Write the IDs of each set and say which order falls in neither set. What risk does a random split of the raw file's rows pose for the test? (2 pts)

**Write.**

1. Train: registered $\le6$ and delivered $\le6$: O101 (delivered day $3$), O102 (day $6$, counted once) and O103 (day $5$, with its valid cost). Test: registered after day $6$: O105 (day $7$) and O106 (day $8$).

2. O104 is registered on day $4$ (so not a test order) but delivered on day $8$, so its label is unknown at the end of day $6$ (so not a training example either): it falls in **neither** set.

3. A random split of the raw rows can put the duplicate O102 in both sets, mixes future orders into training, and can use labels that were not yet available (O104). The test then no longer imitates deployment.

**Answer.** Train $=\{$O101, O102, O103$\}$; test $=\{$O105, O106$\}$; O104 is in neither (registered day $4$, label only on day $8$). Random row splits risk duplicate and future leakage and inflate the test score.

## Problem 8. Rebuilding and evaluating a released version (6)

A store released a new version of its order-cancellation prediction model; simultaneously it changed the input preparation method. In week two the team sees that the share of cancelled orders without a warning has gone up. The data were not versioned and the exact dataset of each run cannot be recovered. The code version and the weight files of both models are available, but the training settings and the input-preparation version belonging to each weight file are unknown.

### (a) Why diagnosis is hard, and what to record

**Question.** Why is it difficult to diagnose the cause of the drop with the existing records? For future releases, what information do you record for each run and how do you link it to the version being served? (3 pts)

**Write.**

1. Confounding: model and preprocessing changed at the same time, so the effect of either cannot be separated; no way to rerun the old model on the old inputs because the data snapshot, the preprocessing version and the training settings (hyperparameters, seed) are missing; and the cancelled-without-warning rate may also have changed because of the real world (season, promotions), which a clean A/B or holdout would have separated.

2. Record per run: code commit, data snapshot id and hash (queries, time range, row counts), preprocessing version/config, training hyperparameters and seed, environment and library versions, evaluation set id and metrics, and the weight file's hash, all in an experiment tracker / model registry.

3. Link to serving: the registry gives each model a version id; the deployment records which model version and preprocessing version are live; every prediction log carries `model_version` and `preprocess_version` (and a request id), so each served prediction maps back to its run; release one change at a time or behind a canary.

**Answer.** Hard because two changes are confounded and data/settings/preprocessing versions are lost. Record commit, data snapshot hash, preprocessing and training config, seed, environment, eval set, metrics, artifact hash; log model and preprocessing version with each served prediction.

### (b) An automated pre-release test

**Question.** For an automated test before release, define the shared evaluation set, the quality metric and the acceptance condition. Along with each prediction, what information do you record so that after the order status is final you can compute the metric separately for each version? (3 pts)

**Write.**

1. Evaluation set: a frozen, versioned set of recent orders with final outcomes (cancelled or not), stratified so important slices (region, channel, new customers) are represented, identical for old and new model and passed through each model's own preprocessing.

2. Quality metric: recall of cancellations at a fixed warning rate (equivalently precision at a fixed number of alerts), plus PR-AUC and calibration. Acceptance: new $\ge$ old minus a small margin on the main metric (lower confidence bound above the margin) and no slice worse than a tolerance; latency and schema checks pass.

3. Log with every prediction: request/order id, timestamp, `model_version`, `preprocess_version`, input features (or a hash and a pointer), score, threshold and alert decision. After the order status is finalised, join the outcome by order id and compute the metric per version (and per slice).

**Answer.** Gate on a frozen paired eval set: recall at fixed alert rate (and PR-AUC) not worse than old by a margin overall and per slice. Log order id, time, model and preprocessing versions, features/hash, score, alert flag; join the final status later and compute per version.

## Problem 9. Regional report after a centre moves (6)

A backup system reports the classification error rate of requests for each region: wrong classifications in a subset divided by the total number of requests of the same group. Centre $A$ belongs to the North subset on both days. Centre $B$ is North on day $1$ and moves to South from the start of day $2$. Rows (day, centre, interval: requests, wrong): day 1: $A$ before noon $40$, $16$; $A$ after noon $20$, $8$; $B$ before noon $30$, $3$; $B$ after noon $10$, $1$. Day 2: $A$ before noon $30$, $12$; $A$ after noon $30$, $12$; $B$ before noon $10$, $1$; $B$ after noon $30$, $7$.

### (a) North error rate in two ways

**Question.** Compute the North error rate for the two days in two ways. First, place each centre in the region it belonged to when the request was registered. Second, take the centres' regions on day $2$ as the basis for reporting both days. In each way write the change in percentage points. What question about North's performance does each way answer? (2 pts)

**Write.**

1. Way 1: day 1 North $=A+B$: $28/100=28\%$. Day 2 North $=A$: $24/60=40\%$. $+12$ pp.

2. Way 2: North $=A$ both days: $24/60=40\%$ and $24/60=40\%$. $0$ pp.

3. Way 1 reports the region as run that day (includes the move of $B$); way 2 tracks today's North centres over time.

**Answer.** $28\%\to40\%$ ($+12$ pp) versus $40\%\to40\%$ ($0$ pp).

### (b) Only the "after noon" interval

**Question.** Taking the centres' region at registration time, consider only the "after noon" interval. Compute North's error rate for each day. Compute the same rate separately for centre $B$. How does the change in the mix of centres explain the difference between the trends of these two rates? (1 pt)

**Write.**

1. North after noon, day 1: $(8+1)/(20+10)=9/30=30.0\%$. Day 2 (North $=A$ only): $12/30=40.0\%$. Change $=+10.0$ pp.

2. Centre $B$ after noon: day 1 $1/10=10.0\%$; day 2 $7/30=23.3\%$ (now reported under South). Change $=+13.3$ pp.

3. Mix: $A$ is steady at $40\%$ ($8/20$ and $12/30$). On day 1 the better centre $B$ ($10\%$) sat in North and pulled its average down to $30\%$; on day 2 it left, so North equals $A$'s $40\%$. The $+10$ pp is composition ($B$ leaving), while $B$'s own $+13.3$ pp deterioration shows up in South.

**Answer.** North after noon: $30\%\to40\%$ ($+10$ pp); $B$ after noon: $10\%\to23.3\%$ ($+13.3$ pp). North's rise comes from losing the low-error centre $B$ ($A$ constant at $40\%$); $B$'s worsening is invisible in the North rate.

### (c) A star schema for both reports

**Question.** To support both reporting methods, propose a star schema with a versioned centre dimension. Specify what each row of the fact table represents, what keys it has and what measures it stores. If centre $A$'s data for the "after noon" interval of day $1$ are loaded on day $2$, to which version of the centre dimension do you attach it? Why? (2 pts)

**Write.**

1. Fact table `fact_requests`: one row per (day, centre, half-day interval). Keys: `date_key`, `interval_key` (before/after noon), `center_key` (surrogate key of the centre *version*). Measures: `n_requests`, `n_wrong` (additive counts). Rates are computed at query time as $\sum n_{wrong}/\sum n_{requests}$; never store or average rates.

2. Dimension `dim_center` as a slowly changing dimension type 2: `center_key` (surrogate), `center_id` (A, B), `region`, `valid_from`, `valid_to`, `is_current`. $B$ has two versions (North until day $1$, South from day $2$); $A$ has one (North). Method 1 joins facts on the version valid on the event date; method 2 joins via `center_id` to the current version.

3. A's day-$1$ after-noon rows loaded late on day $2$: attach them by the *event date* (day $1$), not the load date, to the version valid on day $1$. For $A$ that is its only version (North), so both methods agree; the same rule sends $B$'s day-$1$ rows to the North version and day-$2$ rows to the South version.

**Answer.** Fact: (day, centre version, interval) with counts of requests and wrong; dim_center type 2 with surrogate key and validity dates. Late A day-1 rows go to the version valid on day 1 (A's only version, North) by event date.

### (d) OLTP versus OLAP

**Question.** Define OLTP and OLAP and say in which part of the data architecture each is normally used. In this same system, for recording a request or changing its status and for producing a multi-month error-rate report by region, which type of processing is suitable? Explain your choice with reference to the read and write pattern. (1 pt)

**Write.**

1. OLTP (online transaction processing): many small, concurrent reads and writes of single records with fast response and consistency (ACID); lives in the operational database that serves the application. OLAP (online analytical processing): few large read-mostly scans and aggregations over history; lives in the data warehouse or analytical store, often columnar and denormalised (star schema).

2. Recording a request or changing its status: OLTP (row-level writes, low latency, many users). The multi-month error rate by region: OLAP on the warehouse (large scan, group-by, mostly reads), fed by an ETL/CDC pipeline from the OLTP database so that reporting does not slow the live system.

**Answer.** OLTP $=$ many small transactional writes/reads (operational DB): request registration and status updates. OLAP $=$ large analytical scans (warehouse): multi-month regional error-rate reports.

## Problem 10. Availability from change records (6)

Operations must check whether the prediction service was available at least $90\%$ of the time in the half-hour window $09{:}00$--$09{:}30$. The operations table has one row per service with the current status and the time of the last status change. In the time-based method a loader reads the row every $15$ minutes. Assume status changes only at whole minutes, at most one change per minute, and each read after a change is recorded happens in that same minute. Between two reads at most one outage starts and ends. Reads: $09{:}00$ available, last change $08{:}55$; $09{:}15$ available, last change $09{:}12$; $09{:}30$ available, last change $09{:}27$.

### (a) Outages compatible with the table

**Question.** Compute the smallest and largest outage duration compatible with the table in these $30$ minutes. For each extreme, write the start and end of the outages and compute the availability percentage. Can you decide about the $90\%$ condition with this table? (2 pts)

**Write.**

1. Up since $08{:}55$ at $09{:}00$; up since $09{:}12$ at $09{:}15$ $\Rightarrow$ outage 1 ends $09{:}12$, starts $09{:}01$--$09{:}11$ (1 to 11 min).

2. Up since $09{:}27$ at $09{:}30$ $\Rightarrow$ outage 2 ends $09{:}27$, starts $09{:}16$--$09{:}26$ (1 to 11 min).

3. Downtime $2$ to $22$ min: availability $28/30=93.3\%$ to $8/30=26.7\%$. The $90\%$ line is $3$ min, so the table cannot decide.

**Answer.** Downtime $2$--$22$ min, availability $93.3\%$--$26.7\%$; cannot decide $90\%$.

### (b) Log-based method

**Question.** Assume a log-based method recorded the start of the two outages at $09{:}10$ and $09{:}25$ and the return times are the table's times. Compute the true availability percentage. Explain what log data removed the ambiguity of the time-based method. To repeat this calculation on several services, which fields do you keep for each event? (2 pts)

**Write.**

1. Downtime $=2+2=4$ min of $30$, so availability $=26/30=86.7\%<90\%$: the condition is violated.

2. The log records every change event with its own time, so the unknown start times (which made $2$--$22$ min possible) are known. Polling only shows the state at read times and the last change, hiding when an outage began and any short outage between reads.

3. Fields per event: `service_id`, `event_time` (and ingestion time), `old_state` and `new_state` (or event type down/up), and optionally `incident_id`, `source/host` and a sequence number for ordering and de-duplication.

**Answer.** Availability $=26/30=86.7\%$ (fails $90\%$). Logs give exact start/end times, removing the polling ambiguity. Keep `service_id`, event time, old/new state (or type), and optionally incident id, source, sequence.

### (c) Polling versus logging for $240$ services

**Question.** In a system with $240$ services compare two options. Option one reads the full table of all services every $5$ minutes. In option two each log event arrives with at most one minute delay and at most $960$ log rows per hour are read. The data warehouse can receive $1{,}000$ rows per hour. Service status must be updated within at most $5$ minutes and short outages must be reported too. Compute each option's hourly load and explain which requirements are met if the full table is read every $15$ minutes. Which option do you choose? (2 pts)

**Write.**

1. Option 1 (poll all every $5$ min): $240\times12=2{,}880$ rows/hour $>1{,}000$: exceeds the warehouse capacity. Freshness $\le5$ min is met; short outages shorter than $5$ minutes can still fall between reads.

2. Option 2 (events): at most $960$ rows/hour $\le1{,}000$, so within capacity. Delay $\le1$ min $\le5$ min, so freshness is met. Each outage is recorded by its own down/up events, so durations and short outages are captured.

3. Full table every $15$ min: $240\times4=960$ rows/hour $\le1{,}000$, within capacity, but the status is up to $15$ minutes old (violates the $5$-minute freshness) and outages shorter than $15$ minutes can be invisible or be known only through the last-change time (violates the short-outage requirement).

4. Choice: option $2$, the only one meeting all stated requirements (capacity $960\le1{,}000$, delay $\le5$ min, durations of short outages). A low-frequency full-table read as a periodic reconciliation can be added within the capacity margin of $40$ rows/hour.

**Answer.** Option 1: $2{,}880$ rows/h $>1{,}000$ (fails capacity). Option 2: $\le960$ rows/h, $\le1$ min delay (meets all). $15$-min full poll: $960$ rows/h fits capacity but violates the $5$-min freshness and hides short outages. Choose option 2.

## Problem 11. Multidimensional analysis of model compute use (8)

A machine-learning platform runs two versions $A$ and $B$ of a model in three regions. The warehouse stores for each combination of day, region and model version the total processing time on the graphics processor in minutes. The listed combinations are the only ones with usage; others are zero. Rows (day, region, version: minutes): day 1: North $A$ $40$, North $B$ $10$, South $A$ $20$, East $B$ $30$. Day 2: North $A$ $20$, North $B$ $40$, South $B$ $35$, East $A$ $15$. At a larger scale the platform has $20$ centres in $4$ regions and $5$ model versions. The base table has exactly one row for each (day, centre, version) over a $30$-day period. The team wants an aggregate table next to the base table: $T_1$ stores consumption by day and region, $T_2$ by day, region and version. A dashboard runs $100$ reports per day; each covers the whole $30$-day period and shows consumption by day and region. Of these $100$ reports, $x$ are for one specific version and the rest for the total of all versions. Assume each report reads all rows of the smallest available table that is sufficient to answer it.

### (a) Dimensions, measure, slice and pivot

**Question.** State the cube's dimensions and measure. Restrict the cube to day $2$ (Slice) and display it as a pivot table with regions in rows and versions in columns; compute the total of each row and column. (2 pts)

**Write.**

1. Dimensions: day, region, model version. Measure: total GPU processing time in minutes (additive). Missing combinations are $0$.

2. Slice day $=2$ keeps: North $A=20$, North $B=40$, South $B=35$, East $A=15$.

3. Pivot (minutes), day 2: North: $A=20$, $B=40$, row total $60$. South: $A=0$, $B=35$, row total $35$. East: $A=15$, $B=0$, row total $15$. Column totals: $A=35$, $B=75$. Grand total $110$.

**Answer.** Day 2 pivot: North $(20,40)=60$; South $(0,35)=35$; East $(15,0)=15$; column totals $A=35$, $B=75$; total $110$.

### (b) Dice and percentage change

**Question.** Select the sub-cube of version $B$ in South and East (Dice). Compute each day's total consumption and its percentage change from day $1$ to day $2$. Compute the same percentage change for version $B$ in all three regions together and explain the reason for the difference between the two results. (2 pts)

**Write.**

1. Version $B$, South and East. Day 1: South $B=0$, East $B=30$, total $30$. Day 2: South $B=35$, East $B=0$, total $35$. Change $=(35-30)/30=+16.7\%$.

2. Version $B$, all three regions. Day 1: North $10$ + South $0$ + East $30$ $=40$. Day 2: North $40$ + South $35$ + East $0$ $=75$. Change $=(75-40)/40=+87.5\%$.

3. Reason: $B$'s workload moved from East to South and its total in those two regions barely changed ($30\to35$), while the big growth ($10\to40$, $+300\%$) happened in North, which the dice excluded. A percentage change depends on which cells you keep; a dice that drops the region where the change happened hides it.

**Answer.** $B$ in South+East: $30\to35$, $+16.7\%$. $B$ in all regions: $40\to75$, $+87.5\%$. The difference is the North growth $10\to40$ excluded by the dice (and the East$\to$South shift inside it).

### (c) Rows of base, $T_1$ and $T_2$

**Question.** Compute the number of rows of the base table, $T_1$ and $T_2$. Explain which type of report each aggregate table is sufficient for. (2 pts)

**Write.**

1. Base table: $30\text{ days}\times20\text{ centres}\times5\text{ versions}=3{,}000$ rows.

2. $T_1$ (day, region): $30\times4=120$ rows. $T_2$ (day, region, version): $30\times4\times5=600$ rows.

3. Sufficiency: $T_1$ answers only reports for the total of all versions by day and region. Version-specific reports need the version dimension, so they need $T_2$ (or the base table). $T_2$ can also answer total reports by summing versions, but it is larger.

**Answer.** Base $3{,}000$, $T_1=120$, $T_2=600$ rows. $T_1$ suffices for all-version reports; $T_2$ is needed for reports for one version.

### (d) Rows read per day as a function of $x$

**Question.** For each of the two choices, $T_1$ and $T_2$, write the total number of rows read in a day as a function of $x$. For what number of reports about one version does choice $T_2$ read fewer rows than choice $T_1$? Find the smallest integer $x$. If $x=20$, by what percentage does the better choice reduce the daily rows read compared with using the base table alone? (2 pts)

**Write.**

1. Choice $T_1$: $120(100-x)+3000x=12000+2880x$. Choice $T_2$: $100\times600=60000$.

2. $60000<12000+2880x\iff x>16.67$, so smallest integer $x=17$.

3. $x=20$: $T_2$ reads $60000$ versus base alone $300000$, a reduction of $80\%$.

**Answer.** $12000+2880x$ vs $60000$; $T_2$ better from $x=17$; $80\%$ reduction at $x=20$.
