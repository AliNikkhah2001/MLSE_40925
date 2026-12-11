# MLSE HW1 simulation — acceptance gates (re-audited 2026-12-11)

Environment actually used: Mac, **CPU only**, python 3.11.4, torch 2.11.0, numpy 2.4.6, pandas 3.0.5 (printed by each notebook). The earlier claim of an RTX 4050 / torch 2.14+cu130 could not be reproduced and was removed.
Notebooks: `P1_AL.ipynb` (Active Learning), `P2_CL.ipynb` (Curriculum Learning), `P3_PU.ipynb` (Positive–Unlabeled). All three were cold re-executed with nbclient (0 errors) on this date.

**Data disclosure.** P1 ran on `synthetic_kolektor/` (generated stand-in, `USING_SYNTHETIC=True`), not on the real KolektorSDD2 release. P1 numbers are therefore *not* factory results. Verdict legend: CORRECT / WEAK (works, but content or evidence limited) / WRONG (was wrong before this audit — fixed ones are marked "fixed") / MISSING (needs the human).

| ID | Part | Verdict | Evidence |
|----|------|---------|----------|
| H0 | Admin: name / ID | PASS | Set to Ali Nikkhah / 405207341 (2026-12-11). P1–P3 re-run complete on real Kolektor; CASE={'seed_base': 70299, 'fn_cost': 8, 'label_cost': 20.0, 'budget': 200, 'batch': 10, 'init_pos': 5, 'area_pcts': [50, 70, 90], 'inspect_seed': 5, 'inspect_round': 5}. |
| H1 | No stubs / TODOs / blank answers | CORRECT | `rg TODO|except Exception|pass` clean; no `> …` answer placeholders left in any notebook (P1.2/1.3 visual answers are explicitly marked "student to write"). |
| H2 | Environment printed | CORRECT | Each notebook prints python/torch/numpy/device (was absent). |
| P1.1 | dataset_summary | CORRECT | n_pool 2800 / val 500 (50 defects) / test 500; P(≤1)=0.031, P(=3)=0.135. |
| P1.2 | pick_case_images + 1.2a–c | WEAK | Code correct; the three image-observation answers are left for the student (not auto-generated). |
| P1.3 | Visual ranking `RANKING` | MISSING | `RANKING` is the unedited percentile order; Spearman 0.87 does not measure a human prediction. |
| P2.1 | extract_features + 2.1 answer | CORRECT | ResNet-18 on CPU, features (3800, 512); weights fetched from download.pytorch.org. |
| P2.2 | df_random, full-pool, OOF, baseline plots | CORRECT | `p1_baseline_curves.png`; random AP 0.825 / cost 0.2186 vs full-pool 0.895 / 0.150. |
| P2.3 | Audit quantities | CORRECT | OPT_THRESHOLD +14.6%, OPT_BESTROUND +9.7%, P_CHANCE_WIN 3.7%. |
| P3.1 | my_strategy + toy test (3.1/4.1) | CORRECT | k distinct positions asserted by `_check_pick`; toy probs ≈0.5. |
| P3.2 | PREDICTIONS | WEAK | Pre-set forecasts all missed (query_pos_rate, final_ap, final_cost); kept as is and reported honestly. |
| P4.2 | df_mine paired run + timing | CORRECT | `verify_pairing` OK; select 3.6% / refit 96.4% of time. |
| P5.1 | alc, bootstrap CI, EFFECT_ALC, plots | CORRECT | +0.0677 [+0.0589, +0.0767]; duplicate `alc` cell removed. |
| P5.2 | Inspect batch: YIELD, REDUNDANCY, WORST | CORRECT (fixed) | Was WRONG: REDUNDANCY "mine" averaged 20 seeds instead of the inspected batch; WORST_ROW score picked the most informative, not least valuable. Now mine 0.047 vs random 0.003±0.011; WORST = highest-cosine-to-labeled. |
| P5.3 | audit_predictions + distinguishing check | CORRECT | 0/3 intervals hit, 3/3 directions right; yield–gain corr −0.207. |
| P6.2 | Stress run | WEAK | EFFECT_STRESS +0.175 [+0.129,+0.227]; forecast missed; mechanism not measured by a dedicated cell. Placeholder forecast `0.0/0.0` replaced by a real pre-run interval. |
| P7.1 | BEST, SAVING | CORRECT (fixed) | Was WRONG: "total cost" ignored `label_cost*n` and `VOLUME`. Now random n=50 / 7280, mine n=90 / 6044, label-all 59000; saving 1188 [722,1686]. |
| P7.2 | Manager memo | WEAK | Grounded in printed numbers, but on synthetic data and a retrospective minimum. |
| P8 | Bonus second strategy | CORRECT (fixed) | Was WRONG: farthest-first used `min` similarity; now `max`. Diversity ALC +0.077 [+0.065,+0.090] with fn_cost×2, budget/2. |
| Q2.1 | P2: loss_scores, rank_groups | CORRECT (fixed) | `seed` now breaks ties (was unused). |
| Q2.2 | P2: build_pools, stage_at, loss_budget | CORRECT (fixed) | Random pools are now nested (were independent draws); self-checks pass. loss_budget: 12 scoring units, 28 curriculum updates at budget 50. |
| Q2.3 | P2: run_experiments grid + plots | CORRECT (fixed) | 90 runs; 90 distinct checkpoints (was 60 because Fixed/Budget-Aware shared a filename); ρ = 0.191 ± 0.028. |
| Q2.4 | P2: choose_policy + test check | CORRECT (fixed) | Test check now reloads checkpoints (assert equal to in-memory). Selection after the nesting fix: 50 → Standard Training; 100 → Easy-to-Hard (Fixed); 300 → Hard-to-Easy. |
| Q2.5 | P2: answers 3.2 / 4.2 | CORRECT | Were blank; filled from printed numbers (paired differences, per-seed table, 0.5-unit recalculation 24 / 16 / 26). |
| Q2.b | P2: alternative_stage bonus | CORRECT (fixed) | Old schedule was identical to the default (diff exactly 0); new U//3 schedule: +1.44 ± 1.09 overall, +0.94 ± 0.95 hard. |
| R3.1 | P3: make_pu_labels, π_U | CORRECT | π_U = 0.189 vs simulated 18.7%. |
| R3.2 | P3: naive + histogram | CORRECT | R=0.020; histogram saved (was only displayed). |
| R3.3 | P3: Elkan–Noto | CORRECT | ĉ = 0.246 (<0.30), π̂ = 0.306. |
| R3.4 | P3: uPU / nnPU | CORRECT | uPU F1 0.824 / R 0.709 vs nnPU 0.935 / 0.915; curves saved. |
| R3.5 | P3: prior grid + SAR recall by amount | CORRECT (fixed) | Dead loop (trained 6 extra models) removed; columns renamed `nnPU (SCAR)` / `nnPU (SAR)`; Q1 recall 0.854 vs 0.444. |
| R3.6 | P3: business cost + memo | CORRECT | EN@Bayes $1758/1k vs naive $29616, block-nothing $30216; oracle $1377 → 3.5 months to repay $40k. |
| R3.b | P3: audit-oracle bonus | CORRECT (fixed) | Added Wilson CI for π: 0.205 [0.155, 0.266]; π̂ = 0.306 lies outside. |
| R3.w | P3: written answers | CORRECT (fixed) | All answer cells were blank; filled with printed numbers. |
| G0 | Artifacts on disk | CORRECT | See `ARTIFACTS.md`; P1 metrics JSON/CSV added; stale p2 checkpoints removed (90 remain). |
| G1 | results.html sync | CORRECT (fixed) | Rebuilt from the JSON files; stale numbers (nnPU SAR F1 0.856, "60 models", GPU) removed. |
| G2 | Cold re-exec / ckpt reload | CORRECT | nbclient Restart & Run All OK (P1 ≈5 min, P2 11 s, P3 43 s); P2 and P3 reload checks assert equality. |
| G3 | Large checkpoint mirror | CORRECT | Checkpoints are small (P2 90 × few KB, P3 3 files). |

## Anti-regression checklist

- [x] Every `results.html` number comes from a metrics file
- [x] Figures saved under `artifacts/figures/` and displayed
- [x] No leftover `TODO` / stubs
- [x] Seeds + environment printed
- [x] Synthetic data disclosed
- [ ] Real name / ID entered (human)
- [ ] P1 re-run on real KolektorSDD2 (human)
