# MLSE 40925 — Machine Learning Systems Engineering — Homework 1 theory solutions

*Fall 1405 (2026)*

This walkthrough covers the eleven theory problems of MLSE Homework 1 (online experiments, data validation, selection bias, scaling laws, label quality, display bias, data leakage, versioning, data-warehouse reporting, availability and OLAP). I write like I'm slightly behind in the course: restate each question, do a tiny numeric warm-up, then derive the answer with *why* notes, corner cases, and a boxed takeaway. Open the official PDF side by side: every number below is recomputed from the handout's tables.


---

## Problem 1. Launching a new ranking model (17)

A booking site tests a new hotel-ranking model to raise completed reservations. On past visits not used for training, ROC AUC for click prediction went from $0.80$ to $0.84$: the new model ranks clicked hotels above unclicked ones better. In the online experiment each visitor is randomly assigned to one group and can complete at most one reservation. Prices, hotel availability and page layout are identical and users do not affect each other. The new model answers more slowly, so the site added delay to group $B$ to make the waiting time per request type equal in $B$ and $C$. Completion rate = share of the group's visitors who completed a reservation. Group $A$: current model, normal delay, $100{,}000$ visitors, $5{,}000$ reservations. Group $B$: current model with the same delay as $C$, $100{,}000$ visitors, $4{,}800$ reservations. Group $C$: new model, same delay as $B$, $100{,}000$ visitors, $4{,}950$ reservations.


### (a) Completion rates and what each gap measures


**Question.** Compute each group's completion rate. Write $B-A$, $C-B$ and $C-A$ in percentage points and say what each difference measures. Decide about a general release of the new model with its current delay; explain qualitatively how the experiment's uncertainty and the largest drop the product can tolerate enter your decision. (5.5 pts)


*What is being asked.* I need three rates, three differences, a label saying which single factor each difference isolates, and then a launch decision that is honest about noise. The numbers are tiny differences between big counts, so I must check how big sampling noise is before trusting any sign.

**Notation hint.** $A,B,C$ experiment groups; $\widehat p_g$ completion rate; $\mathrm{SE}$ standard error; pp = percentage points.

*Watch the notation.* $B-A$ is delay only, $C-B$ is the model at equal delay, $C-A$ mixes both. Offline AUC is not a completion rate.

**In words.** In words: three rates, three differences with their meaning, intervals to see which gaps are real, and a decision made at the current delay.

**Warm-up.** Warm-up: $5{,}000$ completions out of $100{,}000$ visitors is $5.00\%$. If another group has $4{,}800$, the gap is $0.20$ percentage points (pp), which is a $4\%$ *relative* drop. Percentage points subtract rates; relative change divides by the base.

**Step 1.** Rate of group $g$ is $\widehat r_g=\text{completions}_g/\text{visitors}_g$. So $\widehat r_A=5{,}000/100{,}000=5.00\%$, $\widehat r_B=4{,}800/100{,}000=4.80\%$, $\widehat r_C=4{,}950/100{,}000=4.95\%$.


*Randomisation gives equal-size groups, so the raw proportion is an unbiased estimate of each group's true rate.*

**Step 2.** Differences: $B-A=-0.20$ pp. Both use the *current* model; only the delay differs, so this is the pure cost of waiting (a $-4.0\%$ relative drop). $C-B=+0.15$ pp. Both have the *same* delay; only the model differs, so this is the pure effect of the new ranking at slow speed ($+3.1\%$ relative). $C-A=-0.05$ pp. $C$ is the new model *with* its delay and $A$ is today's product, so this is the net outcome of shipping as is.


*Check the bookkeeping: $(C-B)+(B-A)=0.15-0.20=-0.05=C-A$. Group $B$ exists precisely so that $C-A$ can be split into a model part and a delay part.*

**Step 3.** Noise. For one group $\mathrm{SE}=\sqrt{p(1-p)/n}=\sqrt{0.05\cdot0.95/10^5}\approx0.069$ pp; for a difference of two independent groups $\mathrm{SE}\approx0.097$ pp, so a $95\%$ interval is about $\pm0.19$ pp. Then $B-A=-0.20$ has interval $[-0.39,-0.01]$ ($z\approx-2.07$), $C-B=+0.15$ has $[-0.04,+0.34]$ ($z\approx1.56$), and $C-A=-0.05$ has $[-0.24,+0.14]$ ($z\approx-0.51$).


*A gap of $0.05$--$0.2$ pp is the same size as the noise here, so none of these signs is firmly established except that delay probably hurts. The mistake would be to read $-0.05$ as a loss or $+0.15$ as a win.*

**Step 4.** Decision. Suppose the product can tolerate a drop of at most $\delta$ in completion rate (say $0.10$ pp). The interval for $C-A$ reaches $-0.24$ pp, so the data cannot rule out a loss bigger than $\delta$, and it cannot show a gain either. I would not release the new model at its current delay. The cheapest route to a win is to cut its latency, because delay costs about $0.20$ pp and the ranking is worth about $0.15$ pp. Otherwise run longer: detecting $0.15$ pp with $80\%$ power needs about $3.3\times10^5$ visitors per group, i.e. roughly three times this test.


*Uncertainty says how far the real effect could be from the estimate; the tolerable drop says how much of that range I can accept. A decision needs both: a small point estimate with a wide interval is not a green light.*

**Corner case.** If $B$ and $C$ had equal delay *and* equal model we would expect $0$ pp, so the spread among three groups of $10^5$ shows what noise alone looks like (about $\pm0.2$ pp). Also the additive reading assumes delay and ranking act independently; if they interact, $C-B$ describes the effect only at this slow speed.

**Putting it together.** Rates $5.00\%$, $4.80\%$, $4.95\%$. $B-A=-0.20$ pp (delay only), $C-B=+0.15$ pp (new ranking at equal delay), $C-A=-0.05$ pp (ship-as-is). $95\%$ intervals: $[-0.39,-0.01]$, $[-0.04,+0.34]$, $[-0.24,+0.14]$. Do not release at the current delay; reduce latency or extend the test.


### (b) Is it latency, or does AUC just not translate?


**Question.** One team member blames the drop in completion rate on waiting time. Another says better click prediction does not necessarily raise completions proportionally. Which comparison in the table examines the role of delay? To examine the second explanation, which events do you record along the path from click to completed reservation, and which groups do you compare? What does AUC on past data contribute to choosing the model for the experiment on real users? (6 pts)


*What is being asked.* Two explanations for the same table, and each needs the comparison that changes only one thing. Then I must say what to log so I can see *where* in the funnel an effect appears, and what offline AUC can and cannot say.

**Notation hint.** AUC (offline click ranking) versus completion (online business outcome).

*Watch the notation.* A higher AUC does not mean more reservations; the delay and the funnel steps are separate mechanisms.

**In words.** In words: separate delay from model with $B$ versus $A$ and $C$ versus $B$, and log the funnel to see where the AUC gain disappears.

**Warm-up.** Warm-up: a model may rank clicked hotels higher (AUC up) simply because it moves attractive-looking hotels to the top. People click more, but click-to-booking conversion can stay the same if the extra clicks are curiosity, not intent. Completions per visitor then barely move.

**Step 1.** Delay: compare $B$ with $A$. Same model, same page; only waiting time differs. $B-A=-0.20$ pp. Comparing $C$ with $A$ would mix delay and ranking.


*Only a contrast that changes one factor can be blamed on that factor.*

**Step 2.** Second explanation (AUC gain does not become completions): compare $C$ with $B$, equal delay, different model. Log per visitor with group id and timestamps: list impression (hotels shown with positions) $\to$ click $\to$ hotel-page view and dwell time $\to$ date/room selection $\to$ checkout start $\to$ payment attempt $\to$ completion or abandonment. From these compute per group clicks per visitor, click-through rate, click-to-completion conversion, completions per visitor, and the rank position of the hotel that was finally booked.


*If $C$ beats $B$ on clicks but not on click-to-completion, the AUC gain moved clicks without moving bookings. If the funnel is flat early on in $B$ versus $A$ (more drop before the first click), delay is hurting earlier than the checkout stage.*

**Step 3.** Offline AUC on past data is a cheap, risk-free filter: it says which candidate models deserve a slot in an online test. It cannot sign off a launch because (i) it is measured on clicks of hotels the *old* ranker chose to show (selection and position bias), (ii) the target is a click, not a completed reservation, (iii) AUC averages over all pairs, not the top of the list users actually see, and (iv) it knows nothing about latency.


*The four reasons are exactly the gaps between the offline metric and the online business metric; each one is a way a $+0.04$ AUC can turn into $+0.15$ pp or less.*

**Corner case.** The two explanations are not exclusive: $B-A<0$ and $C-B$ small can both hold. Also a funnel with a long cookie window can double-count a returning visitor; use a fixed attribution window per group.

**Putting it together.** Latency $\Rightarrow$ $B$ vs $A$. AUC-versus-completion $\Rightarrow$ $C$ vs $B$, with the full click-to-completion funnel logged per group. Offline AUC only shortlists candidates; it does not decide launch.


### (c) What if the new model were as fast as group $A$?


**Question.** Suppose the team brings the new model's response time down to that of group $A$ without changing the hotel order. To decide about releasing this version, specify the visitor experience in each group of a fresh experiment. Which difference in the table says something about the fresh experiment's result? Why might the size of the ranking effect change with less delay? (5.5 pts)


*What is being asked.* A new experiment where latency is no longer a confound. I have to define the groups and then ask which old number predicts the new one, and why that prediction could be off.

**Notation hint.** $A'$ current model, normal delay; $C'$ new model with the same normal delay.

*Watch the notation.* Fresh randomisation, not reuse of $A,B,C$; the gain may differ without the delay.

**In words.** In words: compare current and new model at the same normal speed, using $C-B$ only as a planning guess.

**Warm-up.** Warm-up: if both groups of the new experiment have the same normal speed, any gap in completions must come from the ranking alone; that is what $C-B$ already tried to isolate, but at slow speed.

**Step 1.** Fresh groups: $A'$ = current model with normal delay; $C'$ = new model with the same normal delay (random assignment, same prices and availability). The extra slow group $B$ is not needed any more because nobody is delayed.


*The decision is about the version we would ship: new model at normal speed versus today's product.*

**Step 2.** The table difference that speaks to this is $C-B=+0.15$ pp, because it is also "new ranking versus old ranking at equal delay". If effects add up, the fresh result $C'-A'$ should be close to $+0.15$ pp. The differences $B-A$ (delay) and $C-A$ (delay plus model) no longer apply, since the delay is gone.


*$C-B$ held latency fixed; the fresh experiment also holds it fixed (at a better value).*

**Step 3.** Why the effect may differ: (i) interaction. At high delay many visitors leave before they see the ranked list, so ranking quality can only help the patient ones; with normal delay more visitors reach the list, and the ranking effect may grow. (ii) The base rate differs ($4.80\%$ in $B$ versus $5.00\%$ in $A$), so the same relative lift is a different number of pp. (iii) The estimate $+0.15\pm0.19$ pp itself is noisy, so the fresh result may differ by chance.


*Assuming additivity is a simplification; user impatience changes who is exposed to the ranker.*

**Corner case.** If the ranking effect only exists for patient users, the fresh effect could be larger than $0.15$ pp; if it relies on slow users who linger on result pages, it could be smaller. The sign of the change cannot be decided from the table; only the fresh experiment can.

**Putting it together.** Fresh experiment: $A'$ current model and $C'$ new model, both at normal delay. Use $C-B=+0.15$ pp as the prior estimate of the effect; it may shift because delay and ranking can interact and the estimate is noisy.


---

## Problem 2. Checking quality after deploying a model (17)

A postal system flags parcels that may arrive more than one day late. One model input is the processing time of the parcel at the distribution centre, which the model reads as hours. Right after an update of the sender system at one centre, the median of the numbers that centre sends goes from $0.5$ to $30$. The share of flagged parcels at that centre also rises from $4\%$ to $18\%$; other centres show no change. Seven days later it becomes known whether each parcel really arrived more than a day late. Engineers consider two hypotheses: the centre now sends minutes instead of hours (unit change), or real congestion (processing really took long). Entry and exit times of a sample of parcels before and after the update can be obtained the same day from independent records. A fallback system, tested independently and joined to the model input by parcel ID, raises alerts without using processing time.


### (a) Same-day test of the model input


**Question.** In the CRISP-ML(Q) framework, design a test with independent data that can check the model input the same day. How large a difference between the two measurements is acceptable? What result favours a unit change and what result favours congestion? What do you conclude from the rise in the alert share, and what data do you need to evaluate the alerts correctly? (6 pts)


*What is being asked.* I cannot wait seven days for labels, so I need a check of the *input* against an independent measurement of the same quantity. I must say how close counts as matching and what pattern separates minutes-as-hours from real delay.

**Notation hint.** $x$ model input duration; $T$ measured truth for the same scan; ratio $r=x/T$.

*Watch the notation.* Tolerance comes from healthy data. A ratio near $60$ is a unit change, not congestion.

**In words.** In words: join the model input to an independent measurement of the same scan and look at the ratio.

**Warm-up.** Warm-up: a parcel that truly spent $30$ minutes should give $x=0.5$ hours. If the sender writes the raw minutes, the model receives $x=30$, exactly $60$ times too big. Real congestion would instead give a parcel that truly spent $30$ hours, and $x=30$ would be right.

**Step 1.** Data understanding / validation stage of CRISP-ML(Q): take a random sample of parcels from this centre before and after the update (and a control sample from an unchanged centre). From the independent entry and exit scans compute $T_{\mathrm{ref}}=t_{\text{exit}}-t_{\text{entry}}$ in hours. Join to the model input $x$ by parcel ID and compute $r=x/T_{\mathrm{ref}}$ (or $\log x-\log T_{\mathrm{ref}}$).


*Same quantity, two measurement paths; any disagreement is a data problem, not a model problem.*

**Step 2.** Acceptable difference: take it from the pre-update sample (and the control centre) where $x$ is known to be fine. If $95\%$ of those ratios fall in about $[0.8,1.25]$, treat $|\log r|\lesssim0.2$ as agreement. A single post-update median far outside that band, for example $\operatorname{median}(r)=60$, is not noise.


*The tolerance has to be learned from the same pipeline when it was healthy; scanners have clock error and rounding.*

**Step 3.** Unit change: $T_{\mathrm{ref}}$ stays near its old values (median about $0.5$ h $=30$ min), but $x$ is about $60\,T_{\mathrm{ref}}$ for essentially every parcel. This matches the data exactly: $30/0.5=60$. Congestion: $x$ tracks $T_{\mathrm{ref}}$ ($r\approx1$) and $T_{\mathrm{ref}}$ itself has moved up to a median around $30$ h. A mixture (some scanners converted) shows two clusters of $r$, near $1$ and near $60$.


*A constant factor of exactly $60$ is the fingerprint of minutes versus hours; a $60\times$ jump in true processing time overnight would be physically extreme.*

**Step 4.** Alert share ($4\%\to18\%$): it cannot distinguish the hypotheses. With inflated $x$ the model sees "very slow centre" and flags many parcels that are fine (false alarms); under real congestion more parcels truly are late. To score alerts I need the true outcome (more than one day late or not) for *all* parcels of this centre, flagged and unflagged, before and after the update, plus the fallback's alerts, so that precision, recall and false-alarm rate can be computed once the seven days are over.


*Looking only at flagged parcels would give precision but never recall, and it would depend on the very input we distrust.*

**Corner case.** Median can hide a mixture; also check the per-parcel $r$ distribution. If the independent scans sit in a different time zone or have a systematic offset, compare durations, not timestamps. If $T_{\mathrm{ref}}$ were also $\approx30$ h and $x\approx30$, congestion (or a different problem) is real and no input fix is warranted.

**Putting it together.** Independent-scan test on the same parcels: $r=x/T_{\mathrm{ref}}$, tolerance learned from healthy data. $r\approx60$ (tight) $\Rightarrow$ unit change; $r\approx1$ with larger $T_{\mathrm{ref}}$ $\Rightarrow$ congestion. The $4\%\to18\%$ flag share is ambiguous; evaluating alerts needs labels for all parcels of the centre.


### (b) What to do until the outcome is known


**Question.** In each of the two cases, "unit change" and "real congestion", what do you do with the model input and the alert system until the real outcome is known? If you correct the input, how do you measure the success of the correction? In each case, what evidence could justify retraining? (5.5 pts)


*What is being asked.* Two playbooks for the same symptom. For each I should say what happens to the input, to the alerts, how I know the fix worked, and when I would retrain.

**Notation hint.** Playbook = rule set for what to do while the outcome is unknown.

*Watch the notation.* Do not retrain on suspect inputs; decide success and retrain conditions in advance.

**In words.** In words: two safe actions while we wait, each with a success criterion and a trigger for retraining.

**Warm-up.** Warm-up: if dividing $x$ by $60$ brings the median back to $0.5$ and the flag share back to about $4\%$, the input was the problem. If dividing makes $x$ look absurdly small compared with the independent timing, the input was right.

**Step 1.** Unit change. Input: convert at the boundary ($x\leftarrow x/60$ for that sender, versioned and logged), reprocess the affected window and re-score. Alerts: mark alerts generated from the corrupted input as unreliable, re-issue alerts for parcels still in transit, and let the fallback system carry this centre meanwhile; other centres unchanged.


*The model is not wrong, its input is; fix the cause, not the symptom, and use the independent system while the main one is blind.*

**Step 2.** Real congestion. Input: leave it alone, because it is valid. Alerts: keep them on (they are probably right), make sure the centre can handle the alert volume, and run the fallback in shadow mode to compare. Do not "fix" a correct input.


*Rewriting valid data would hide the very signal the alerts exist to catch.*

**Step 3.** Success of the input correction: (i) the same-day check gives $\operatorname{median}(r)$ back inside the healthy tolerance; (ii) the centre's input median returns near $0.5$ and its flag share returns to about $4\%$ (within the normal day-of-week band) and matches other centres and the fallback; (iii) after seven days, precision and recall at this centre are back to their pre-update level.


*Check the data first (fast), then the behaviour (flag share), then the real outcomes (slow).*

**Step 4.** Retraining is justified only if, with a verified-valid input, performance on labelled outcomes is still worse than baseline: calibration drift, a new regime of processing times outside the training range, or a changed relationship between processing time and lateness (new routing). For a pure unit bug retraining is not needed: weights are fine once the unit is right.


*Retraining on contaminated inputs would teach the model that $30$ "hours" is normal.*

**Corner case.** If only some scanners changed unit, a global $/60$ would break the good ones; apply the correction by source and verify with $r$ per source.

**Putting it together.** Unit change: convert and backfill, suppress corrupted alerts, use fallback meanwhile. Congestion: keep input and alerts, add capacity, shadow the fallback. Success: $r$ in tolerance, input median about $0.5$, flag share about $4\%$, labelled precision/recall at baseline. Retrain only if a valid input still shows degraded labelled performance or a new data regime.


### (c) Primary system versus fallback after the true outcomes


**Question.** After the real outcomes are known, on which criterion do you compare the main system with valid input and the fallback system on the same parcels of this centre? How do you account for the centre's capacity to handle alerts? (5.5 pts)


*What is being asked.* A fair head-to-head on the same parcels, where the number of alerts matters because people have to act on them.

**Notation hint.** $K$ alert capacity; precision@$K$, recall@$K$.

*Watch the notation.* Compare systems at the same number of alerts, not at different thresholds.

**In words.** In words: once true outcomes arrive, rank both systems at an equal alert budget and test the difference.

**Warm-up.** Warm-up: if one system raises $200$ alerts and the other $50$, comparing recalls rewards the noisy one. Fix both at $K=50$ alerts and compare how many truly late parcels each catches.

**Step 1.** Same parcels, same labels (late by more than a day within seven days). Compute for each system precision, recall, false-alarm rate and PR-AUC on the centre's parcels, with bootstrap intervals over parcels because the two systems score the same parcels (paired).


*Pairing removes parcel-to-parcel variation, so even small differences can be judged.*

**Step 2.** Capacity: let $K$ be the number of alerts the centre can actually handle per day. Rank each system's parcels by score, flag the top $K$ and report precision@$K$ and recall@$K$ (equivalently choose each threshold so both systems raise the same number of alerts). Also report the overlap: caught by both, only by the main system, only by the fallback.


*An alert that nobody has time to act on is worth nothing, so the budget $K$ must be equal across systems.*

**Step 3.** If costs are known, add the cost view $C_{\text{late}}\cdot\text{missed}+C_{\text{alert}}\cdot\text{false alarms}$ at the same $K$. Compare before and after the update and against the other centres, to separate a model problem from a lingering input problem.


*The decision is about money and workload, not about a metric in isolation.*

**Corner case.** If the fallback uses fewer features it may catch a different kind of late parcel; the overlap table shows whether the two are complementary rather than competing.

**Putting it together.** Compare on the same labelled parcels at equal alert budget $K$ (precision@$K$, recall@$K$, paired bootstrap), plus overlap and cost at that $K$; report each system's raw alert count.


---

## Problem 3. Feedback loop and observed data (16)

A classifieds site can review $100$ ads per day out of $1{,}000$ ads currently displayed. Reviewers only record whether an ad that was reviewed is expired. The current model each day lists $100$ ads for review *before* review, and this choice determines which results enter next week's training data and so closes the feedback loop. Today reviewers found $30$ expired ads in the current list; the other $900$ ads were not examined. For comparison the team ran another model on the same $1{,}000$ ads; its replacement list of the $100$ ads with highest expiry probability shares no member with the current list, and its ads were not reviewed.


### (a) The manager's "$30\%$ of ads are expired" 


**Question.** A manager says "today $30\%$ of the site's ads were expired". Identify the denominator of the $30\%$. For all $1{,}000$ ads compute the smallest and largest share consistent with the data and describe the status of the unreviewed ads in each case. (7.5 pts)


*What is being asked.* Find what the number 30 is divided by, then bracket the unknown by taking the worst and best case for ads nobody looked at.

**Notation hint.** $L$ labelled sample; the denominator for "expired" fractions.

*Watch the notation.* Labels exist only for reviewed ads; the review set is not a random sample of all ads.

**In words.** In words: put the reported count over the right denominator and show what range of true values the data allow.

**Warm-up.** Warm-up: I taste $10$ cookies out of a jar of $1{,}000$ and $3$ are stale: "$30\%$ stale" is about those $10$, and the other $990$ can be anything.

**Step 1.** The manager's $30\%$ is $30/100$: expired ads over the $100$ *reviewed* ads in the current list, not over the $1{,}000$ ads on the site.


*The only ads with a recorded status are the reviewed ones.*

**Step 2.** Smallest share: none of the $900$ unreviewed ads is expired, so $30/1000=3\%$. Largest share: all $900$ unreviewed ads are expired too, so $(30+900)/1000=93\%$.


*Unobserved status is a free variable, so only the two extreme fillings give guaranteed bounds.*

**Step 3.** Moreover the reviewed list is not a random sample: it contains the ads the current model considers most likely expired. So $30\%$ is more likely above than below the site-wide rate, but even that direction depends on the model being good; random sampling would be needed to estimate the site share.


*A selected list estimates the quality of the selection, not the rate in the population.*

**Corner case.** If instead the $100$ were drawn uniformly at random, $30/100$ would be an unbiased estimate with a binomial interval of about $\pm9$ pp (so $[21\%,39\%]$); the extreme bounds above hold with no such assumption.

**Putting it together.** Denominator $100$ reviewed ads. Site-wide share is between $30/1000=3\%$ (all $900$ unreviewed ads not expired) and $(30+900)/1000=93\%$ (all $900$ expired).


### (b) Can the two lists teach us which model is better?


**Question.** Suppose for a one-shot comparison you have $100$ extra reviews and record the status of the alternative list's ads on the same day. You retrain two versions of one model separately: one only with labels of the current list and the other only with labels of the alternative list. Can you tell from these data which version better identifies expired ads outside both lists? Explain how the way each list is selected affects the answer and what data you need for the comparison. (8.5 pts)


*What is being asked.* Two models trained on differently selected labels. I need to see whether any label I will have lets me judge them on ads outside both lists.

**Notation hint.** Selection bias, feedback loop, inverse-propensity weighting (IPW).

*Watch the notation.* Both lists only contain items one model chose to show.

**In words.** In words: no, without a random or known-propensity sample the two lists cannot rank the models.

**Warm-up.** Warm-up: if both lists contain only the $100$ ads each model finds most suspicious, every labelled example is "suspicious-looking". A model trained there never sees a clear-cut fresh ad.

**Step 1.** Labels exist only for ads in the current list (reviewed today) and the alternative list (the extra reviews): $200$ ads. For the other $800$ ads, including the ones outside both lists that we care about, there is no ground truth. So no evaluation on "ads outside both lists" is possible with these data.


*You cannot score a prediction against a label you do not have.*

**Step 2.** Evaluating each version on the list it was not trained on is also biased: both lists are non-random top-$100$ picks from different rankers, concentrated in the high-risk region (selection bias, covariate shift). A model trained on its own list will look good on that list and neither model is tested where ads look unremarkable.


*The training set of each version is a different sample of the space, so differences in results mix model quality with sampling differences.*

**Step 3.** Needed: a random sample of ads from outside both lists, reviewed and labelled (or a randomized exploration slice of the daily $100$ with known selection probabilities so that inverse-probability weights can correct the bias). Use it as a common test set for both versions, compare e.g. precision@$100$ or the expired share among each model's top-ranked ads, and record the original selection probabilities.


*With a random, labelled test set the comparison is clean; with known inclusion probabilities one can reweight non-random labels.*

**Corner case.** Even with the random test, a model trained on a narrow list may extrapolate poorly: keep a small random slice in the daily review permanently so that the loop never starves of unbiased labels.

**Putting it together.** No. Only $200$ ads are labelled and each list is a non-random selection by a different model; ads outside both lists have no labels. Add a random (or known-probability) reviewed sample outside both lists and compare both versions on it.


---

## Problem 4. Training cost and loss of a language model (8)

Figure 1 of Kaplan et al. (2020), *Scaling Laws for Neural Language Models*: the vertical axis is next-token test loss. In the left plot the orange line is the envelope of the lowest test loss at each compute budget, $L=(C_{\min}/2.3\cdot10^{8})^{-0.050}$. In the hypothetical experiment of the table all three runs have the same compute and use the same validation and test sets. All data come from one source with one selection method; "dataset size" is the number of tokens before repetition, "processed tokens" counts every time a token is read in training. For fixed model and recipe, compute is roughly proportional to processed tokens. Table (parameters, dataset tokens, processed tokens in millions; test loss): Base $50/100/200$, $3.50$; More data $50/200/200$, $3.20$; Bigger model $100/100/100$, $3.45$.


### (a) Equal steps on the compute axis


**Question.** In the left plot, what change in the amount of computation do equal distances on the horizontal axis represent? How does the test loss on the orange line change over such distances? With a fixed price per compute unit, what does this trend mean for the training budget? Explain from the figure. (2 pts)


*What is being asked.* Read a log-scale axis correctly, turn the slope into a number, and then say what money buys.

**Notation hint.** $L$ loss, $C$ compute, $N$ parameters, $S$ steps; power law $L\propto C^{-\alpha}$.

*Watch the notation.* Equal steps on the compute axis are equal ratios, so use a log axis.

**In words.** In words: each factor-ten in compute multiplies the loss by the same constant.

**Warm-up.** Warm-up: on a log axis the gap from $10^{-3}$ to $10^{-2}$ looks the same as from $10^{-1}$ to $10^{0}$: each is a $\times10$ step.

**Step 1.** The compute axis is logarithmic, so equal horizontal distances are equal *multiplicative* changes of compute (for example $\times10$ per decade), not equal additions.


*Ticks at $10^{-6},10^{-5},\dots$ differ by a factor of ten each.*

**Step 2.** The orange line is straight on log--log axes: $L\propto C^{-0.050}$. Each $\times10$ in compute multiplies the loss by $10^{-0.050}\approx0.891$ (about $11\%$ lower), and each doubling by $2^{-0.050}\approx0.966$ (about $3.4\%$ lower).


*A power law is a straight line in log--log; the slope $-0.050$ is the exponent.*

**Step 3.** Fixed price per compute unit means cost is proportional to $C$. So each fixed percentage improvement of loss costs a fixed *multiple* of the budget: returns diminish. To cut the loss by half would need $2^{1/0.05}=2^{20}\approx10^{6}$ times the compute. Budgets should be planned in multiplicative steps and compared with the value of a small loss gain.


*Slope $-0.05$ is shallow: a lot of money buys a modest loss drop.*

**Corner case.** The line is the envelope over model sizes (each blue curve is a different model); a single too-large or too-small model will lie above it. The trend is also an empirical fit over a finite range.

**Putting it together.** Equal horizontal steps $=$ same multiplicative factor of compute. Loss falls by a constant factor per step ($\times0.891$ per $\times10$, $\times0.966$ per $\times2$); with a fixed price per unit, each equal relative loss gain needs a constant multiple of budget, i.e. diminishing returns.


### (b) Is more training on the same data worth it?


**Question.** For the next run you have at most twice the budget of the base run. Take the "more data" run as the basis of comparison and design an experiment to test whether processing more tokens from the same dataset is worth the extra cost. Roughly how many processed tokens does this budget buy? What do you hold fixed, and on what basis do you choose longer training? (3 pts)


*What is being asked.* Base processed $200$M tokens; twice that is $400$M. The "more data" run has $200$M unique tokens read once. The question: spend the extra $200$M processed tokens on *repeating* those same $200$M tokens, and is it worth it?

**Notation hint.** Processed tokens versus unique tokens; one pass versus repeated data.

*Watch the notation.* A second epoch is not new information; compare at equal processed tokens.

**In words.** In words: run the same budget one-pass and with repetition and check which loss is lower.

**Warm-up.** Warm-up: the table already hints at the answer's shape. Base re-reads $100$M tokens twice ($3.50$); More data reads $200$M fresh tokens once ($3.20$) at the same cost. Fresh tokens beat repeated ones by $0.30$; a second pass over the *same* data will gain less than fresh data would.

**Step 1.** Budget: cost is proportional to processed tokens at fixed model, so twice the Base budget is about $2\times200\text{M}=400$M processed tokens (the 50M-parameter model).


*The model size stays at $50$M, so compute scales with processed tokens only.*

**Step 2.** Experiment: starting from the More-data setup ($200$M unique tokens, loss $3.20$ after one pass), train a second run for $400$M processed tokens, i.e. two passes over the same $200$M tokens. Compare held-out loss, and read a checkpoint at $300$M too. If fresh tokens can be obtained, a run on $400$M *unique* tokens is the best-case reference for how much repetition costs.


*The only thing that changes between the two runs is how many times the same tokens are read, so any loss difference is due to repetition.*

**Step 3.** Fixed: model size and architecture, tokenizer, data source and selection, optimizer, batch size, learning-rate *shape* (retuned to the new length: cosine decay to the end of each run, not a truncated schedule), validation and test sets, random seeds (several seeds to see noise).


*A learning-rate schedule that does not decay at the end of the long run would unfairly penalize it.*

**Step 4.** Criterion: choose the longer run if the validation loss gain $\Delta L=L_{200\mathrm M}-L_{400\mathrm M}$ is larger than the seed noise and worth the doubled cost compared with the best alternative use of that compute (for instance the $0.05$ gain of the bigger model at the same cost in the table), and if the train--validation gap is not widening (no sign of overfitting to repeated tokens).


*A useful rule compares marginal loss per extra unit of compute across options, not loss alone.*

**Corner case.** If the second pass gives almost no gain or validation loss rises, the budget is better spent on new data or a larger model. With only $200$M unique tokens, $400$M processed is two epochs, which is usually still mild repetition.

**Putting it together.** Budget $\approx400$M processed tokens ($2\times$ Base). Train $400$M processed on the same $200$M unique tokens versus the $200$M one-pass run; hold model, data source, tokenizer, optimizer, LR-shape, evaluation sets and seeds fixed; extend if $\Delta L$ exceeds noise, beats alternatives per unit compute, and the validation gap does not grow.


### (c) Metrics for the internet assistant and extrapolation


**Question.** The team wants to deploy one of the table's models as an internet assistant. Propose one answer-quality metric and one system-performance metric and explain why a lower test loss is not sufficient to predict these two metrics. If the team wants to train the model at a much larger scale, what is the limitation of an estimate of the loss from the figure's trends? (3 pts)


*What is being asked.* Name two product-facing metrics and explain what test loss misses. Then the limits of extrapolating a power law.

**Notation hint.** p95 latency; extrapolation range.

*Watch the notation.* Extrapolating far beyond the measured compute range is a guess, not a result.

**In words.** In words: quality and latency metrics for an assistant, and the limits of trusting the fit.

**Warm-up.** Warm-up: two models with the same loss $3.2$ can differ a lot in how often an answer is correct or in how fast it comes back.

**Step 1.** Quality metric: fraction of answers rated correct and helpful by human raters (or exact-match accuracy on a held-out set of real assistant tasks). System metric: $95$th-percentile response latency (and tokens per second), or serving cost per request.


*Users experience correctness and speed, not next-token loss.*

**Step 2.** Test loss averages next-token cross-entropy over a text distribution. It does not measure factuality, instruction following, refusal or safety behaviour, or distribution shift from the test text to real queries. And it ignores serving: a bigger model that lowers loss also raises latency, memory and cost per request, which training compute does not capture.


*Loss is a proxy for modelling the text, not for solving the user's task or for meeting a latency target.*

**Step 3.** Extrapolation to a much larger scale: the fit is a power law estimated over a limited range of compute; the exponent has an error that is multiplied over many orders of magnitude, the curve can bend or flatten at an irreducible-loss floor, more compute at fixed data causes repetition, hyperparameters and architecture may need to change, and the figure itself gives only test loss, not downstream quality.


*A line fitted over six decades says nothing guaranteed about a seventh.*

**Corner case.** Even a perfect loss forecast would not fix the product: a model can have lower loss but worse tail latency or worse behaviour on safety prompts.

**Putting it together.** Quality: human-rated correct/helpful rate. System: p95 latency (or cost/request). Loss is only a proxy and ignores task success and serving. Extrapolation is limited by exponent error, finite fit range, data repetition, and floors.


---

## Problem 5. Re-reviewing labels with the model's predictions (4)

A model classifies support requests. It marks $100$ requests for re-review, and $70$ of them carry the label of a minority class. Among the $500$ requests it did not mark, $50$ carry this same label. This class's definition overlaps with another class for some requests. The review budget is $30$ requests. To prioritise, the team takes the probability that the model's output gives to the class recorded as the request's label (self-confidence score) and reviews lower probabilities first. Each request is scored by a model that did not see it in training (out-of-sample prediction).


### (a) Which of two requests is reviewed first?


**Question.** For two requests whose recorded label is $A$ the model reports probabilities of classes $(A,B,C)$: first request $(0.35,0.40,0.25)$, second request $(0.34,0.33,0.33)$. If only one request can be reviewed, which does the above method prioritise? If only requests whose most probable class differs from the recorded label may be flagged, which request is chosen? (2 pts)


*What is being asked.* Apply two flagging rules to two toy probability vectors.

**Notation hint.** Self-confidence $=p(\text{recorded label}\mid x)$; $\arg\max$ class.

*Watch the notation.* Self-confidence ranks by doubt; argmax-mismatch only flags the class winner.

**In words.** In words: the almost-uniform request is the least confident, but only the other one disagrees by argmax.

**Warm-up.** Warm-up: the recorded label is $A$, so the self-confidence is just the model's probability on $A$: first $0.35$, second $0.34$.

**Step 1.** Self-confidence (lowest $p(\text{recorded label})$ first): first $=0.35$, second $=0.34$. The second is lower, so the method prioritises the **second** request.


*Lower self-confidence means the model agrees less with the recorded label.*

**Step 2.** Argmax-disagreement rule: first request has argmax $B$ ($0.40$) which differs from $A$, so it is flagged; second request has argmax $A$ ($0.34$), which equals the recorded label, so it is not flagged. Chosen: the **first** request.


*This rule only looks at the winner of the class vote, so a nearly uniform vector counts as agreement.*

**Corner case.** The second request is almost uniform ($0.34,0.33,0.33$): the model has no idea, which is a different situation from the first, where the model confidently prefers another class (margin $0.05$ over $A$ only, though). The two rules answer different questions: "the model doubts the label" versus "the model prefers another label".

**Putting it together.** Self-confidence ranks the second request first ($0.34<0.35$); the argmax-mismatch rule picks the first request (argmax $B\neq A$).


### (b) Is label error really higher in the minority class?


**Question.** The supervisor sees $70$ of $100$ flagged requests have the minority label and concludes "label error is higher in this class". Compute the share flagged separately among all requests with the minority label and among all requests with other labels. What do these ratios say about model behaviour? To check the claim, how do you split the $30$ reviews among the four groups from label type and flag status? How do you label requests consistent with both class definitions? (2 pts)


*What is being asked.* Compute flag rates by class, see that the supervisor's number is the wrong denominator, and design a stratified audit.

**Notation hint.** Four cells: (minority or other) $\times$ (flagged or not).

*Watch the notation.* $70/100$ is a class mix of the flags, not a rate of flagging.

**In words.** In words: divide by the class size, then audit all four cells and weight by size.

**Warm-up.** Warm-up: $70$ of $100$ flagged requests is the share of the *flag* that is minority; it says nothing about what fraction of minority requests got flagged.

**Step 1.** Totals: minority-label requests $=70+50=120$, other labels $=30+450=480$, all $=600$. Flag share among minority: $70/120=58.3\%$. Among others: $30/480=6.25\%$. The model flags minority-label requests about $9.3\times$ more often.


*Conditional flag rates (flagged given class) are the right comparison; $70/100$ is the class mix within the flags.*

**Step 2.** Meaning: the model disagrees with the recorded label far more often in this class. That is consistent with more label noise there, but also with class overlap (ambiguous definition), a model that is weaker on a small class, or calibration differences. So the claim is a hypothesis, not a result.


*A flag is the model's opinion, not a verified error.*

**Step 3.** Audit with the $30$ reviews, stratified into four groups: (minority, flagged) $N=70$, (minority, unflagged) $N=50$, (other, flagged) $N=30$, (other, unflagged) $N=450$. For example sample $8/7/8/7$ at random inside each group. Estimate the true label-error rate in each cell, then weight by population size to get class-level error: $\widehat e_{\text{min}}=(70\,\widehat e_1+50\,\widehat e_2)/120$ and similarly for others. The unflagged cells are essential: without them we cannot say whether the flags catch errors or just rank-and-miss.


*Weighting by cell size gives an unbiased class-level estimate; sampling only flagged items would measure precision, not the error rate of the class.*

**Step 4.** Requests that fit both definitions: do not count them as label errors; mark them as ambiguous (multi-label or both classes accepted, or an explicit "ambiguous" tag), settle by a written guideline or two reviewers, and report their share separately.


*Forcing one label would manufacture errors from a definitional overlap.*

**Corner case.** With only $30$ reviews, per-cell error rates have very wide intervals (a cell of $8$ pins an error rate to about $\pm0.3$), so the audit can reject only large differences; that is a limit of the budget, not of the design.

**Putting it together.** Flag share: minority $70/120=58.3\%$, other $30/480=6.25\%$. The model disagrees much more with this class, which is evidence about model-vs-label disagreement, not proof of label error. Audit all four cells (e.g. $8/7/8/7$), weight by cell size; ambiguous requests get a separate tag.


---

## Problem 6. Display bias and evaluation of a recommender (6)

In a food-ordering app, for every open restaurant within the user's delivery range the model estimates the click probability if displayed. The app records whether the user clicked only for real impressions. The model is retrained weekly on the same data. Prediction quality on recorded impressions has improved. Among eligible restaurants, new ones are shown less than established ones. The team may change the display policy in at most $5\%$ of requests.


### (a) Synthetic positives for restaurants never shown


**Question.** A team member proposes adding, for eligible restaurants that were not displayed, a sample with a synthetic positive (click) label to the training data. What effect can this have on the estimated click probability for new restaurants and on their share of next week's impressions? Why is better performance on recorded impressions not enough to examine this effect? (2 pts)


*What is being asked.* Think about what the labels say when there is no real evidence, and about which restaurants appear in the evaluation data at all.

**Notation hint.** CTR click-through rate; calibration; impression.

*Watch the notation.* Synthetic labels are assumptions; evaluation logs miss unshown restaurants.

**In words.** In words: fake positives inflate new restaurants' scores and their exposure, and the usual metric cannot show it.

**Warm-up.** Warm-up: a new restaurant has $0$ impressions and $0$ clicks. Adding one fake click gives it a nonzero, inflated click rate that no real user produced.

**Step 1.** Fake positives are not observed behaviour. They push the model's estimated click probability for new restaurants *up*, so they become miscalibrated (overestimated) relative to the true click rate.


*The model learns "unseen $\Rightarrow$ clicked", which is an assumption, not data.*

**Step 2.** Because the ranker shows what it scores highly, new restaurants would likely be shown more next week, so their impression share rises. If the true click rate is lower, users are shown many weak options: wasted impressions and a hit to the product metric. The loop can also lock in whatever the fake labels say.


*Scores drive exposure, exposure drives data, data drives scores.*

**Step 3.** Quality on recorded impressions cannot judge this: those logs contain only restaurants that were shown, chosen by the old policy, so new restaurants are rare and unrepresentative there; the effect we care about (what would have happened if they had been shown) never appears in that evaluation. Better metrics on shown restaurants can coexist with a worse estimate for unseen ones.


*Selection bias in what gets recorded: the test is missing the cases of interest.*

**Corner case.** One could instead add pseudo-observations as a small *prior* with an honest uncertainty (e.g. a Beta prior), but that is still an assumption to be tested against real exposure.

**Putting it together.** Synthetic positives inflate predicted click probability for new restaurants and raise their next-week impression share; recorded-impression metrics cannot see this because unseen restaurants are mostly missing there. Real exposure data are needed.


### (b) A $\le5\%$ experiment


**Question.** With a display-policy change in at most $5\%$ of requests, design an experiment to see what effect a model trained with synthetic labels has on the click-probability estimate for new restaurants, and whose estimates are closer to the real click rate. Explain how you choose the request, restaurant and display position. What data do you record, and how do you compare the two models' predictions with the real click rate? Propose one product metric for the display decision and say to which geographic breakdown you report results. (4 pts)


*What is being asked.* A small randomised exploration to get unbiased click data for new restaurants, then a calibration comparison of the two models on that data.

**Notation hint.** Propensity = probability of the chosen display; Brier score.

*Watch the notation.* Randomise request, restaurant and position, and log the propensity.

**In words.** In words: a small random exploration slice gives unbiased clicks to check which model is calibrated.

**Warm-up.** Warm-up: in $1{,}000$ exploration requests a new restaurant is shown in position $3$; $20$ users click, real rate $2\%$. Model $M_0$ said $1.5\%$, model $M_1$ (synthetic labels) said $6\%$; $M_0$ is closer.

**Step 1.** Choose requests: randomly select $\le5\%$ of requests (by user or session, uniformly, stratified by city). In them insert one eligible *new* restaurant, chosen uniformly at random from the eligible new restaurants, into a randomly chosen slot among the top positions, with the usual page otherwise. The other $95\%$ run the production policy.


*Random choice of request, restaurant and position breaks the link between exposure and score, so click rates can be compared without selection bias.*

**Step 2.** Record per exposure: request id, user and time, restaurant, position, the selection probability (propensity) of this restaurant and slot, both models' predicted click probabilities *at display time* ($M_0$ trained on normal logs, $M_1$ with synthetic labels), and whether the user clicked (and ordered).


*Logging propensities allows reweighting later and logging both predictions allows a paired comparison on the same exposures.*

**Step 3.** Compare predictions with the real click rate on these exposures: for each model, calibration curve and mean predicted versus observed CTR (overall, by position, by city and by restaurant age), plus Brier score or log-loss. The model with lower calibration error and Brier score on the exploration data is closer to the real click rate; give intervals by bootstrap over requests.


*Calibration is the right target here: we ask whether the number matches reality, not only whether the ranking is good.*

**Step 4.** Product metric: orders per $1{,}000$ sessions (or revenue per session), with guardrails (delivery time, cancellations, effect on established restaurants). Report by city or delivery zone (geographic breakdown), because supply density and demand differ.


*A display decision is judged by what customers order, and effects differ by market.*

**Corner case.** Position effects are strong, so also report CTR per position or randomise the position; with too few new restaurants in a small city the intervals will be wide: pool across cities and stratify.

**Putting it together.** Randomise $5\%$ of requests, pick a new restaurant and slot at random, log propensity, positions and both models' predictions, compare calibration (mean predicted vs observed CTR, Brier) on those exposures. Product metric: orders per $1{,}000$ sessions, reported per city/zone.


---

## Problem 7. Data quality before training (6)

A shipping team wants to predict, when an order is registered, whether it will arrive more than one day after its promised date. The day numbers are in one month. Table (order, registration day, promised date, actual delivery, shipping cost, file label): O101: $1,3,3,40$, label $0$. O102: $2,4,6,50$, label Yes (appears twice). O103: $3,4,5,-20$, label $0$. O104: $4,6,8,30$, label $1$. O105: $7,8,10,45$, label $1$. O106: $8,9,10,60$, label $0$.


### (a) Which rows need review or repair


**Question.** Using order IDs, say which rows need review or repair and what you do with each case. Write your assumptions. (2 pts)


*What is being asked.* Check each row against the definition of the label and against basic validity.

**Notation hint.** Label rule: late $=1$ iff delivery $-$ promised $>1$ day.

*Watch the notation.* O102 duplicate and "Yes"; O103 negative cost.

**In words.** In words: check each row against the label rule and basic validity, and state assumptions.

**Warm-up.** Warm-up: assume label $=1$ iff (actual delivery $-$ promised date) $>1$ day. O101: $0$ days late $\to0$.

**Step 1.** Lateness $=$ actual $-$ promised: O101 $0$, O102 $2$, O103 $1$, O104 $2$, O105 $2$, O106 $1$. With "more than one day" the labels should be $0,1,0,1,1,0$. The file agrees (O102 as Yes $=1$), so the labelling rule is consistent; O103 and O106 are exactly one day late and correctly $0$.


*Boundary cases ($=1$ day) are where a strict-versus-nonstrict mistake would show up, and here they are fine.*

**Step 2.** O102 is duplicated: keep one row (assume the rows are identical copies, same time stamps) and drop the other; otherwise it is double-weighted and, in a random split, can sit in both train and test. Its label is written as Yes: normalise to $1$.


*Duplicates and inconsistent encodings are classic silent bugs.*

**Step 3.** O103 has shipping cost $-20$: invalid for a cost. Assume a sign error or a refund: check the source; if unresolved set the cost to missing and impute, or keep the row only with the cost flagged. Do not train on a negative cost silently.


*I cannot know which one it is without the source system, so I state the assumption and the fallback.*

**Step 4.** Also check the columns: actual delivery and the label are known only *after* delivery, so they must not be used as features for a prediction made at registration.


*This is the leakage point discussed in (b).*

**Corner case.** If the real definition were "late by at least one day", O103 and O106 would flip to $1$; the stated assumption matters.

**Putting it together.** Fix O102 (drop the duplicate, Yes$\to1$), review O103 (cost $-20$ invalid), check the label rule (all other rows consistent), and keep actual delivery out of the features.


### (b) How could information leak?


**Question.** How can information leak in this dataset and what effect can it have on the validity of the test result? Answer with attention to the time of prediction and the table's columns. (2 pts)


*What is being asked.* Leakage means the model sees at training or test time something it would not have at prediction time or something that duplicates the test.

**Notation hint.** Target leakage, duplicate leakage, temporal leakage.

*Watch the notation.* Prediction time is registration day.

**In words.** In words: anything known only after delivery, duplicates and future rows can inflate the test score.

**Warm-up.** Warm-up: a column "actual delivery $-$ promised" gives the label exactly; a model using it scores $100\%$ in testing and is useless at order time.

**Step 1.** Target leakage: *actual delivery* (and anything derived, such as lateness) is determined after the prediction moment, and the label is a function of it. Used as a feature, test accuracy is inflated while the real system, which does not know the delivery date yet, cannot supply it.


*Prediction time is registration day; only information at or before it is allowed.*

**Step 2.** Duplicate leakage: O102 appears twice; a random split can put one copy in train and the other in test, so the model is tested on a row it has memorised.


*The test set is no longer unseen.*

**Step 3.** Temporal leakage: a random split mixes later orders into training and tests on earlier ones, using future information (and a label such as O104's that is only known at day $8$) to predict the past; the real use is forward-looking.


*Test results then overstate performance for live orders.*

**Corner case.** Shipping cost and promised date are known at registration, so they are allowed, provided the cost was not edited after delivery (check the cost column's time stamp).

**Putting it together.** Leaks: actual delivery (target leakage), duplicate O102 across train/test, and a random time-blind split. All inflate test accuracy and break validity of the test result for live orders.


### (c) Train at the end of day 6, test afterwards


**Question.** You train the model at the end of day $6$ and test it on orders registered afterwards. Assume each order's label is available on its delivery day and that, by the end of day $6$, the valid cost at registration time of order O103 has been recovered. Write the IDs of each set and say which order falls in neither set. What risk does a random split of the raw file's rows pose for the test? (2 pts)


*What is being asked.* Split in time, respecting when labels become known.

**Notation hint.** Train set, test set, "neither".

*Watch the notation.* A label exists only from the delivery day.

**In words.** In words: train on orders registered and delivered by day $6$, test on those registered later; O104 has to wait.

**Warm-up.** Warm-up: at the end of day $6$ an order is a usable training example only if it was registered by then *and* already delivered, so that its label is known.

**Step 1.** Train: registered $\le6$ and delivered $\le6$: O101 (delivered day $3$), O102 (day $6$, counted once) and O103 (day $5$, with its valid cost). Test: registered after day $6$: O105 (day $7$) and O106 (day $8$).


*Delivery day is the day the label appears.*

**Step 2.** O104 is registered on day $4$ (so not a test order) but delivered on day $8$, so its label is unknown at the end of day $6$ (so not a training example either): it falls in **neither** set.


*This is the delayed-label gap that a naive "registered $\le6$ goes to train" would miss, and would silently use a label from the future.*

**Step 3.** A random split of the raw rows can put the duplicate O102 in both sets, mixes future orders into training, and can use labels that were not yet available (O104). The test then no longer imitates deployment.


*A temporal split plus de-duplication makes the test a rehearsal of real use.*

**Corner case.** If the label of O102 only appeared on day $6$ after the training snapshot, it would also drop out; the snapshot time matters.

**Putting it together.** Train $=\{$O101, O102, O103$\}$; test $=\{$O105, O106$\}$; O104 is in neither (registered day $4$, label only on day $8$). Random row splits risk duplicate and future leakage and inflate the test score.


---

## Problem 8. Rebuilding and evaluating a released version (6)

A store released a new version of its order-cancellation prediction model; simultaneously it changed the input preparation method. In week two the team sees that the share of cancelled orders without a warning has gone up. The data were not versioned and the exact dataset of each run cannot be recovered. The code version and the weight files of both models are available, but the training settings and the input-preparation version belonging to each weight file are unknown.


### (a) Why diagnosis is hard, and what to record


**Question.** Why is it difficult to diagnose the cause of the drop with the existing records? For future releases, what information do you record for each run and how do you link it to the version being served? (3 pts)


*What is being asked.* Two changes happened together and the evidence for each is gone. I must say what I would store so that this never happens again.

**Notation hint.** Experiment tracker, model registry, `model_version`.

*Watch the notation.* Two simultaneous changes cannot be separated after the fact.

**In words.** In words: confounded changes and lost versions, so record everything needed to rerun and link it to what is served.

**Warm-up.** Warm-up: if a recipe changed both the flour and the oven and the old recipe is lost, you cannot tell which change spoiled the cake.

**Step 1.** Confounding: model and preprocessing changed at the same time, so the effect of either cannot be separated; no way to rerun the old model on the old inputs because the data snapshot, the preprocessing version and the training settings (hyperparameters, seed) are missing; and the cancelled-without-warning rate may also have changed because of the real world (season, promotions), which a clean A/B or holdout would have separated.


*With no control group and no reproducible runs there is nothing to compare against.*

**Step 2.** Record per run: code commit, data snapshot id and hash (queries, time range, row counts), preprocessing version/config, training hyperparameters and seed, environment and library versions, evaluation set id and metrics, and the weight file's hash, all in an experiment tracker / model registry.


*These make the run reproducible and the result traceable.*

**Step 3.** Link to serving: the registry gives each model a version id; the deployment records which model version and preprocessing version are live; every prediction log carries `model_version` and `preprocess_version` (and a request id), so each served prediction maps back to its run; release one change at a time or behind a canary.


*Without version ids in the prediction log, a drop cannot be attributed to a release.*

**Corner case.** Even with versions, data drift over time can look like a model regression; keep the same evaluation set across versions.

**Putting it together.** Hard because two changes are confounded and data/settings/preprocessing versions are lost. Record commit, data snapshot hash, preprocessing and training config, seed, environment, eval set, metrics, artifact hash; log model and preprocessing version with each served prediction.


### (b) An automated pre-release test


**Question.** For an automated test before release, define the shared evaluation set, the quality metric and the acceptance condition. Along with each prediction, what information do you record so that after the order status is final you can compute the metric separately for each version? (3 pts)


*What is being asked.* A gate that runs before every release, and the log fields that make after-the-fact monitoring per version possible.

**Notation hint.** Paired evaluation, recall at fixed alert rate, acceptance margin.

*Watch the notation.* Labels arrive late; join by order id once final.

**In words.** In words: a frozen paired eval set with a gate on recall at fixed alerts, plus version-tagged prediction logs.

**Warm-up.** Warm-up: gate rule "the new model must catch at least as many cancellations as the old one at the same warning rate on the same orders".

**Step 1.** Evaluation set: a frozen, versioned set of recent orders with final outcomes (cancelled or not), stratified so important slices (region, channel, new customers) are represented, identical for old and new model and passed through each model's own preprocessing.


*Using the same orders is what makes the comparison paired.*

**Step 2.** Quality metric: recall of cancellations at a fixed warning rate (equivalently precision at a fixed number of alerts), plus PR-AUC and calibration. Acceptance: new $\ge$ old minus a small margin on the main metric (lower confidence bound above the margin) and no slice worse than a tolerance; latency and schema checks pass.


*Fixing the alert volume keeps the comparison fair because warnings cost handling effort.*

**Step 3.** Log with every prediction: request/order id, timestamp, `model_version`, `preprocess_version`, input features (or a hash and a pointer), score, threshold and alert decision. After the order status is finalised, join the outcome by order id and compute the metric per version (and per slice).


*Labels arrive later; the join key and version ids are what allow honest per-version metrics.*

**Corner case.** If cancellations arrive late, wait for a maturity window before computing recall, and monitor proxy metrics (score distribution, alert rate) meanwhile.

**Putting it together.** Gate on a frozen paired eval set: recall at fixed alert rate (and PR-AUC) not worse than old by a margin overall and per slice. Log order id, time, model and preprocessing versions, features/hash, score, alert flag; join the final status later and compute per version.


---

## Problem 9. Regional report after a centre moves (6)

A backup system reports the classification error rate of requests for each region: wrong classifications in a subset divided by the total number of requests of the same group. Centre $A$ belongs to the North subset on both days. Centre $B$ is North on day $1$ and moves to South from the start of day $2$. Rows (day, centre, interval: requests, wrong): day 1: $A$ before noon $40$, $16$; $A$ after noon $20$, $8$; $B$ before noon $30$, $3$; $B$ after noon $10$, $1$. Day 2: $A$ before noon $30$, $12$; $A$ after noon $30$, $12$; $B$ before noon $10$, $1$; $B$ after noon $30$, $7$.


### (a) North error rate in two ways


**Question.** Compute the North error rate for the two days in two ways. First, place each centre in the region it belonged to when the request was registered. Second, take the centres' regions on day $2$ as the basis for reporting both days. In each way write the change in percentage points. What question about North's performance does each way answer? (2 pts)


*What is being asked.* Same data, two definitions of who is "North". Compute both and explain what each one is for.

**Notation hint.** Way 1: region as at registration; way 2: today's regions for both days; pp.

*Watch the notation.* Way 1 mixes composition change into the rate.

**In words.** In words: $28\%\to40\%$ versus $40\%\to40\%$; one is a snapshot, the other a like-for-like trend.

**Warm-up.** Warm-up: North$=\{A,B\}$ on day $1$ and $\{A\}$ on day $2$ in the first way; North$=\{A\}$ on both days in the second.

**Step 1.** Way 1 (region at registration time). Day 1 North $=A+B$: wrong $16+8+3+1=28$ of $40+20+30+10=100$ requests, so $28.0\%$. Day 2 North $=A$ only: wrong $12+12=24$ of $60$, so $40.0\%$. Change $=+12.0$ pp.


*On day 2 centre $B$ is in the South, so its requests no longer count toward North.*

**Step 2.** Way 2 (day-2 regions for both days). North $=A$ on both days. Day 1: $(16+8)/(40+20)=24/60=40.0\%$. Day 2: $24/60=40.0\%$. Change $=0.0$ pp.


*Fixing the membership removes any change caused by who is in the group.*

**Step 3.** Questions: Way 1 asks "how does the North region, as it was defined each day, look?" It reports what the operation of that day contained, but the rate also moves purely because the membership changed ($B$'s low error rate $10\%$ left the group). Way 2 asks "how did today's North centres perform over time?", a like-for-like trend: $A$ itself did not get better or worse.


*Way 1 is a snapshot; way 2 is a trend of a fixed set.*

**Corner case.** Neither is wrong; they answer different questions. A headline of "North got $12$ pp worse" would be misleading, because the real change is a change in composition.

**Putting it together.** Way 1: $28\%\to40\%$ ($+12$ pp). Way 2: $40\%\to40\%$ ($0$ pp). Way 1 = region as operated each day (mixes in composition); way 2 = fixed set of today's North centres (true performance trend).


### (b) Only the "after noon" interval


**Question.** Taking the centres' region at registration time, consider only the "after noon" interval. Compute North's error rate for each day. Compute the same rate separately for centre $B$. How does the change in the mix of centres explain the difference between the trends of these two rates? (1 pt)


*What is being asked.* Restrict to one interval and watch two rates with different membership.

**Notation hint.** Composition (mix) effect; Simpson-type reversal.

*Watch the notation.* Different membership makes group rates move for different reasons.

**In words.** In words: North rises because the good centre left; $B$'s worsening shows in South.

**Warm-up.** Warm-up: after noon on day 1, North $=A$ ($8/20$) plus $B$ ($1/10$).

**Step 1.** North after noon, day 1: $(8+1)/(20+10)=9/30=30.0\%$. Day 2 (North $=A$ only): $12/30=40.0\%$. Change $=+10.0$ pp.


*Day-2 North has no $B$ rows.*

**Step 2.** Centre $B$ after noon: day 1 $1/10=10.0\%$; day 2 $7/30=23.3\%$ (now reported under South). Change $=+13.3$ pp.


*$B$'s own error rate also rose, but the region it is reported under changed.*

**Step 3.** Mix: $A$ is steady at $40\%$ ($8/20$ and $12/30$). On day 1 the better centre $B$ ($10\%$) sat in North and pulled its average down to $30\%$; on day 2 it left, so North equals $A$'s $40\%$. The $+10$ pp is composition ($B$ leaving), while $B$'s own $+13.3$ pp deterioration shows up in South.


*Two rates with different membership can move in the same direction for different reasons (a Simpson-type effect).*

**Corner case.** If $B$ had not worsened, North would still rise $30\%\to40\%$, because only $B$'s departure drives it.

**Putting it together.** North after noon: $30\%\to40\%$ ($+10$ pp); $B$ after noon: $10\%\to23.3\%$ ($+13.3$ pp). North's rise comes from losing the low-error centre $B$ ($A$ constant at $40\%$); $B$'s worsening is invisible in the North rate.


### (c) A star schema for both reports


**Question.** To support both reporting methods, propose a star schema with a versioned centre dimension. Specify what each row of the fact table represents, what keys it has and what measures it stores. If centre $A$'s data for the "after noon" interval of day $1$ are loaded on day $2$, to which version of the centre dimension do you attach it? Why? (2 pts)


*What is being asked.* A warehouse design in which the as-of-date region and the current region can both be recovered.

**Notation hint.** Fact table grain, surrogate key, SCD type 2.

*Watch the notation.* Store counts, not rates; late rows go by event date.

**In words.** In words: facts keep counts per day-centre-interval, and a versioned centre dimension keeps the region history.

**Warm-up.** Warm-up: the dimension row for centre $B$ is "North until day 1" then a new row "South from day 2". The fact row of $B$ on day $1$ points to the first row.

**Step 1.** Fact table `fact_requests`: one row per (day, centre, half-day interval). Keys: `date_key`, `interval_key` (before/after noon), `center_key` (surrogate key of the centre *version*). Measures: `n_requests`, `n_wrong` (additive counts). Rates are computed at query time as $\sum n_{wrong}/\sum n_{requests}$; never store or average rates.


*Counts add across rows; ratios do not, so storing counts keeps every regrouping correct.*

**Step 2.** Dimension `dim_center` as a slowly changing dimension type 2: `center_key` (surrogate), `center_id` (A, B), `region`, `valid_from`, `valid_to`, `is_current`. $B$ has two versions (North until day $1$, South from day $2$); $A$ has one (North). Method 1 joins facts on the version valid on the event date; method 2 joins via `center_id` to the current version.


*One surrogate key per version lets the same facts be reported as-of and as-current.*

**Step 3.** A's day-$1$ after-noon rows loaded late on day $2$: attach them by the *event date* (day $1$), not the load date, to the version valid on day $1$. For $A$ that is its only version (North), so both methods agree; the same rule sends $B$'s day-$1$ rows to the North version and day-$2$ rows to the South version.


*Late-arriving facts must be placed by when the event happened, otherwise history would be rewritten by load timing.*

**Corner case.** If the region definition itself changes for historical rows (a reclassification, not a move), keep an extra `region_current` attribute or a separate mapping table so that way 2 is a join and not a data rewrite.

**Putting it together.** Fact: (day, centre version, interval) with counts of requests and wrong; dim_center type 2 with surrogate key and validity dates. Late A day-1 rows go to the version valid on day 1 (A's only version, North) by event date.


### (d) OLTP versus OLAP


**Question.** Define OLTP and OLAP and say in which part of the data architecture each is normally used. In this same system, for recording a request or changing its status and for producing a multi-month error-rate report by region, which type of processing is suitable? Explain your choice with reference to the read and write pattern. (1 pt)


*What is being asked.* Name the two processing types and match each to a workload.

**Notation hint.** OLTP, OLAP, ETL/CDC.

*Watch the notation.* Different access patterns, different systems.

**In words.** In words: small writes go to OLTP, big historical reports to OLAP.

**Warm-up.** Warm-up: writing one parcel's status is a tiny update to one row; summing a quarter of requests by region reads millions of rows.

**Step 1.** OLTP (online transaction processing): many small, concurrent reads and writes of single records with fast response and consistency (ACID); lives in the operational database that serves the application. OLAP (online analytical processing): few large read-mostly scans and aggregations over history; lives in the data warehouse or analytical store, often columnar and denormalised (star schema).


*Different workloads are optimised differently, so they are usually separated.*

**Step 2.** Recording a request or changing its status: OLTP (row-level writes, low latency, many users). The multi-month error rate by region: OLAP on the warehouse (large scan, group-by, mostly reads), fed by an ETL/CDC pipeline from the OLTP database so that reporting does not slow the live system.


*Access pattern decides the engine, and reports should not compete with live updates.*

**Corner case.** A small recent report could run on the OLTP replica, but long histories and regroupings by region version belong in the warehouse.

**Putting it together.** OLTP $=$ many small transactional writes/reads (operational DB): request registration and status updates. OLAP $=$ large analytical scans (warehouse): multi-month regional error-rate reports.


---

## Problem 10. Availability from change records (6)

Operations must check whether the prediction service was available at least $90\%$ of the time in the half-hour window $09{:}00$--$09{:}30$. The operations table has one row per service with the current status and the time of the last status change. In the time-based method a loader reads the row every $15$ minutes. Assume status changes only at whole minutes, at most one change per minute, and each read after a change is recorded happens in that same minute. Between two reads at most one outage starts and ends. Reads: $09{:}00$ available, last change $08{:}55$; $09{:}15$ available, last change $09{:}12$; $09{:}30$ available, last change $09{:}27$.


### (a) Outages compatible with the table


**Question.** Compute the smallest and largest outage duration compatible with the table in these $30$ minutes. For each extreme, write the start and end of the outages and compute the availability percentage. Can you decide about the $90\%$ condition with this table? (2 pts)


*What is being asked.* From last-change times, reconstruct the possible outages and bound the downtime.

**Notation hint.** Polled status with last-change time; downtime $d$.

*Watch the notation.* A start at a read minute would have shown up in that read.

**In words.** In words: bound each outage's start and get the smallest and largest downtime.

**Warm-up.** Warm-up: at $09{:}15$ the service is available since $09{:}12$. Before $09{:}12$ it was not available (otherwise nothing would have changed at $09{:}12$), so an outage ended at $09{:}12$.

**Step 1.** Between $09{:}00$ and $09{:}15$: at $09{:}00$ the service was up since $08{:}55$ and no change at $09{:}00$; the next change is at $09{:}12$ (back up). So an outage ended at $09{:}12$ and began at some whole minute $s_1\in\{09{:}01,\dots,09{:}11\}$ (at $09{:}15$ nothing newer than $09{:}12$ is recorded, so no second outage in this interval). Duration $09{:}12-s_1$ is between $1$ and $11$ minutes.


*A start at $09{:}00$ would have been recorded in the $09{:}00$ read, which shows last change $08{:}55$.*

**Step 2.** Between $09{:}15$ and $09{:}30$: last change $09{:}27$ (up) means an outage ended at $09{:}27$ and began at $s_2\in\{09{:}16,\dots,09{:}26\}$ (no change at $09{:}15$ or after $09{:}12$ is visible at $09{:}15$). Duration $1$ to $11$ minutes.


*Same reasoning shifted by one read.*

**Step 3.** Totals: minimum downtime $1+1=2$ min (starts $09{:}11$ and $09{:}26$): availability $(30-2)/30=93.3\%$. Maximum $11+11=22$ min (starts $09{:}01$ and $09{:}16$): availability $(30-22)/30=26.7\%$.


*Availability $=1-\text{downtime}/30$ min.*

**Step 4.** Decision: $90\%$ allows at most $3$ minutes of downtime. The table is compatible with $93.3\%$ (passes) and with $26.7\%$ (fails), so it cannot support a decision.


*A condition is decidable only if every compatible scenario gives the same verdict.*

**Corner case.** Even the minimum case assumes two outages exist; since a change at $09{:}12$ and $09{:}27$ to "available" is recorded, outages *did* happen, so $0$ downtime is impossible.

**Putting it together.** Downtime between $2$ and $22$ min (outage $1$: start $09{:}01$--$09{:}11$, end $09{:}12$; outage $2$: start $09{:}16$--$09{:}26$, end $09{:}27$). Availability $93.3\%$ (best) to $26.7\%$ (worst): cannot decide the $90\%$ condition.


### (b) Log-based method


**Question.** Assume a log-based method recorded the start of the two outages at $09{:}10$ and $09{:}25$ and the return times are the table's times. Compute the true availability percentage. Explain what log data removed the ambiguity of the time-based method. To repeat this calculation on several services, which fields do you keep for each event? (2 pts)


*What is being asked.* Use exact event times and say what fields make that possible at scale.

**Notation hint.** Event log with start and return times.

*Watch the notation.* Clip outages to the window.

**In words.** In words: with exact times the downtime is $4$ minutes, so availability is $86.7\%$.

**Warm-up.** Warm-up: outage $09{:}10\to09{:}12$ is $2$ minutes; outage $09{:}25\to09{:}27$ is $2$ minutes.

**Step 1.** Downtime $=2+2=4$ min of $30$, so availability $=26/30=86.7\%<90\%$: the condition is violated.


*Exact start and end times give an exact duration.*

**Step 2.** The log records every change event with its own time, so the unknown start times (which made $2$--$22$ min possible) are known. Polling only shows the state at read times and the last change, hiding when an outage began and any short outage between reads.


*An event stream preserves the transitions, a snapshot loses them.*

**Step 3.** Fields per event: `service_id`, `event_time` (and ingestion time), `old_state` and `new_state` (or event type down/up), and optionally `incident_id`, `source/host` and a sequence number for ordering and de-duplication.


*With these, durations are computed per service as the sum of (up $-$ down) overlaps with the window.*

**Corner case.** Clip outages that straddle the window edges (an outage starting at $08{:}58$ counts only from $09{:}00$), and handle a missing "up" event by an open interval to the window end.

**Putting it together.** Availability $=26/30=86.7\%$ (fails $90\%$). Logs give exact start/end times, removing the polling ambiguity. Keep `service_id`, event time, old/new state (or type), and optionally incident id, source, sequence.


### (c) Polling versus logging for $240$ services


**Question.** In a system with $240$ services compare two options. Option one reads the full table of all services every $5$ minutes. In option two each log event arrives with at most one minute delay and at most $960$ log rows per hour are read. The data warehouse can receive $1{,}000$ rows per hour. Service status must be updated within at most $5$ minutes and short outages must be reported too. Compute each option's hourly load and explain which requirements are met if the full table is read every $15$ minutes. Which option do you choose? (2 pts)


*What is being asked.* Count rows per hour and check four requirements: warehouse capacity, status freshness $\le5$ min, short outages visible.

**Notation hint.** Rows per hour $=$ services $\times$ reads per hour.

*Watch the notation.* Capacity $1{,}000$ rows/h; freshness $5$ min.

**In words.** In words: poll-all at $5$ min is too large, poll-all at $15$ min is too coarse, events fit.

**Warm-up.** Warm-up: $240$ rows per read, $12$ reads per hour at $5$-minute spacing.

**Step 1.** Option 1 (poll all every $5$ min): $240\times12=2{,}880$ rows/hour $>1{,}000$: exceeds the warehouse capacity. Freshness $\le5$ min is met; short outages shorter than $5$ minutes can still fall between reads.


*Rows per hour $=$ services $\times$ reads per hour.*

**Step 2.** Option 2 (events): at most $960$ rows/hour $\le1{,}000$, so within capacity. Delay $\le1$ min $\le5$ min, so freshness is met. Each outage is recorded by its own down/up events, so durations and short outages are captured.


*Load grows with the number of *changes*, not with the number of services.*

**Step 3.** Full table every $15$ min: $240\times4=960$ rows/hour $\le1{,}000$, within capacity, but the status is up to $15$ minutes old (violates the $5$-minute freshness) and outages shorter than $15$ minutes can be invisible or be known only through the last-change time (violates the short-outage requirement).


*Cheap enough, but too coarse for the stated needs.*

**Step 4.** Choice: option $2$, the only one meeting all stated requirements (capacity $960\le1{,}000$, delay $\le5$ min, durations of short outages). A low-frequency full-table read as a periodic reconciliation can be added within the capacity margin of $40$ rows/hour.


*Option 2 satisfies all of them; option 1 breaks the warehouse limit.*

**Corner case.** If failures become bursty (many services down at once) the $960$-row cap can be exceeded in some hour, so keep a back-pressure plan.

**Putting it together.** Option 1: $2{,}880$ rows/h $>1{,}000$ (fails capacity). Option 2: $\le960$ rows/h, $\le1$ min delay (meets all). $15$-min full poll: $960$ rows/h fits capacity but violates the $5$-min freshness and hides short outages. Choose option 2.


---

## Problem 11. Multidimensional analysis of model compute use (8)

A machine-learning platform runs two versions $A$ and $B$ of a model in three regions. The warehouse stores for each combination of day, region and model version the total processing time on the graphics processor in minutes. The listed combinations are the only ones with usage; others are zero. Rows (day, region, version: minutes): day 1: North $A$ $40$, North $B$ $10$, South $A$ $20$, East $B$ $30$. Day 2: North $A$ $20$, North $B$ $40$, South $B$ $35$, East $A$ $15$. At a larger scale the platform has $20$ centres in $4$ regions and $5$ model versions. The base table has exactly one row for each (day, centre, version) over a $30$-day period. The team wants an aggregate table next to the base table: $T_1$ stores consumption by day and region, $T_2$ by day, region and version. A dashboard runs $100$ reports per day; each covers the whole $30$-day period and shows consumption by day and region. Of these $100$ reports, $x$ are for one specific version and the rest for the total of all versions. Assume each report reads all rows of the smallest available table that is sufficient to answer it.


### (a) Dimensions, measure, slice and pivot


**Question.** State the cube's dimensions and measure. Restrict the cube to day $2$ (Slice) and display it as a pivot table with regions in rows and versions in columns; compute the total of each row and column. (2 pts)


*What is being asked.* Name the cube pieces, filter to day 2, and arrange rows and columns with totals.

**Notation hint.** Cube; slice; pivot; GPU minutes.

*Watch the notation.* Row and column totals must agree.

**In words.** In words: filter to day $2$ and lay regions against versions with totals.

**Warm-up.** Warm-up: dimensions are what we group by (day, region, version); the measure is what we add up (GPU minutes).

**Step 1.** Dimensions: day, region, model version. Measure: total GPU processing time in minutes (additive). Missing combinations are $0$.


*Slice, dice and pivot all work on these three axes.*

**Step 2.** Slice day $=2$ keeps: North $A=20$, North $B=40$, South $B=35$, East $A=15$.


*Slice fixes one dimension to a single value and removes it.*

**Step 3.** Pivot (minutes), day 2: North: $A=20$, $B=40$, row total $60$. South: $A=0$, $B=35$, row total $35$. East: $A=15$, $B=0$, row total $15$. Column totals: $A=35$, $B=75$. Grand total $110$.


*Row totals $60+35+15=110$ equals column totals $35+75=110$ (consistency check).*

**Corner case.** Zero cells (South $A$, East $B$) are real zeros, not missing data, by the problem statement.

**Putting it together.** Day 2 pivot: North $(20,40)=60$; South $(0,35)=35$; East $(15,0)=15$; column totals $A=35$, $B=75$; total $110$.


### (b) Dice and percentage change


**Question.** Select the sub-cube of version $B$ in South and East (Dice). Compute each day's total consumption and its percentage change from day $1$ to day $2$. Compute the same percentage change for version $B$ in all three regions together and explain the reason for the difference between the two results. (2 pts)


*What is being asked.* Two filters on the same cube, two growth rates, and an explanation.

**Notation hint.** Dice; percentage change $(new-old)/old$.

*Watch the notation.* The filters define the number.

**In words.** In words: two different sub-cubes give $+16.7\%$ and $+87.5\%$ for different reasons.

**Warm-up.** Warm-up: percentage change is $(\text{new}-\text{old})/\text{old}$.

**Step 1.** Version $B$, South and East. Day 1: South $B=0$, East $B=30$, total $30$. Day 2: South $B=35$, East $B=0$, total $35$. Change $=(35-30)/30=+16.7\%$.


*Day-1 South has only version $A$ and day-2 East has only version $A$, so those cells are zero.*

**Step 2.** Version $B$, all three regions. Day 1: North $10$ + South $0$ + East $30$ $=40$. Day 2: North $40$ + South $35$ + East $0$ $=75$. Change $=(75-40)/40=+87.5\%$.


*Adding North $B$ ($10\to40$) changes the total.*

**Step 3.** Reason: $B$'s workload moved from East to South and its total in those two regions barely changed ($30\to35$), while the big growth ($10\to40$, $+300\%$) happened in North, which the dice excluded. A percentage change depends on which cells you keep; a dice that drops the region where the change happened hides it.


*Filters are part of the definition of the number.*

**Corner case.** Ratios of subtotals are not the same as subtotals of ratios; always state the slice/dice with the percentage.

**Putting it together.** $B$ in South+East: $30\to35$, $+16.7\%$. $B$ in all regions: $40\to75$, $+87.5\%$. The difference is the North growth $10\to40$ excluded by the dice (and the East$\to$South shift inside it).


### (c) Rows of base, $T_1$ and $T_2$


**Question.** Compute the number of rows of the base table, $T_1$ and $T_2$. Explain which type of report each aggregate table is sufficient for. (2 pts)


*What is being asked.* Count combinations at each level of detail.

**Notation hint.** Base table and aggregates $T_1$, $T_2$.

*Watch the notation.* Rows are products of distinct values of the kept dimensions.

**In words.** In words: $3000$, $120$ and $600$ rows, and which reports each table can answer.

**Warm-up.** Warm-up: rows $=$ product of the number of distinct values of the kept dimensions.

**Step 1.** Base table: $30\text{ days}\times20\text{ centres}\times5\text{ versions}=3{,}000$ rows.


*Exactly one row per combination.*

**Step 2.** $T_1$ (day, region): $30\times4=120$ rows. $T_2$ (day, region, version): $30\times4\times5=600$ rows.


*Aggregation removes the centre dimension, and $T_1$ also removes version.*

**Step 3.** Sufficiency: $T_1$ answers only reports for the total of all versions by day and region. Version-specific reports need the version dimension, so they need $T_2$ (or the base table). $T_2$ can also answer total reports by summing versions, but it is larger.


*A table can answer any query whose dimensions it keeps (or can aggregate away).*

**Corner case.** Neither aggregate keeps the centre dimension, so any centre-level report must read the base table.

**Putting it together.** Base $3{,}000$, $T_1=120$, $T_2=600$ rows. $T_1$ suffices for all-version reports; $T_2$ is needed for reports for one version.


### (d) Rows read per day as a function of $x$


**Question.** For each of the two choices, $T_1$ and $T_2$, write the total number of rows read in a day as a function of $x$. For what number of reports about one version does choice $T_2$ read fewer rows than choice $T_1$? Find the smallest integer $x$. If $x=20$, by what percentage does the better choice reduce the daily rows read compared with using the base table alone? (2 pts)


*What is being asked.* Choice $T_1$ means the base table plus $T_1$, choice $T_2$ means the base table plus $T_2$; each report reads the smallest sufficient table available.

**Notation hint.** $x$ number of version-specific reports.

*Watch the notation.* Version reports cannot be served from $T_1$.

**In words.** In words: compare $12000+2880x$ with $60000$ and find the break-even.

**Warm-up.** Warm-up: with only the base table every report reads $3{,}000$ rows, so $100$ reports read $300{,}000$.

**Step 1.** Choice $T_1$: all-version reports ($100-x$) read $T_1$ ($120$ rows); version reports ($x$) cannot use $T_1$ and read the base table ($3{,}000$). Rows/day $=120(100-x)+3000x=12{,}000+2{,}880x$.


*$T_1$ is smaller but incomplete for version reports.*

**Step 2.** Choice $T_2$: every report can be answered from $T_2$ ($600$ rows). Rows/day $=100\times600=60{,}000$, independent of $x$.


*$T_2$ is complete for both report types.*

**Step 3.** $T_2$ reads fewer rows when $60{,}000<12{,}000+2{,}880x$, i.e. $x>48{,}000/2{,}880=16.67$. The smallest integer is $x=17$ (check: $x=16$ gives $58{,}080<60{,}000$; $x=17$ gives $60{,}960>60{,}000$).


*Below about $17$ version reports the cheap small table wins; beyond, $T_2$ wins.*

**Step 4.** At $x=20$: choice $T_1$ reads $12{,}000+57{,}600=69{,}600$ rows; choice $T_2$ reads $60{,}000$ (better). Versus the base table alone ($300{,}000$) the reduction is $1-60{,}000/300{,}000=80\%$ (choice $T_1$ would give $76.8\%$).


*Percentage reduction is $1-\text{new}/\text{old}$.*

**Corner case.** If the mix changes over time, re-evaluate the break-even $x\approx16.7$; one could also keep both $T_1$ and $T_2$ and route each report to the smallest sufficient table, giving $120(100-x)+600x$.

**Putting it together.** Choice $T_1$: $12{,}000+2{,}880x$ rows/day; choice $T_2$: $60{,}000$ rows/day. $T_2$ is better for $x\ge17$. At $x=20$ choice $T_2$ cuts reads by $80\%$ versus the base table alone ($60{,}000$ vs $300{,}000$).


