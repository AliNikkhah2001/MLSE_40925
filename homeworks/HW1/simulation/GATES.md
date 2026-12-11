# MLSE HW1 simulation — acceptance gates (re-audited 2026-12-11, real-data re-run)

Environment actually used: Mac, **CPU only**, python 3.11.4, torch 2.11.0, numpy 2.4.6, pandas 3.0.5 (printed by each notebook). The earlier claim of an RTX 4050 / torch 2.14+cu130 could not be reproduced and was removed.
Notebooks: `P1_AL.ipynb` (Active Learning), `P2_CL.ipynb` (Curriculum Learning), `P3_PU.ipynb` (Positive–Unlabeled). All three were cold re-executed with nbclient (0 errors) on this date after identity + real Kolektor; P2 ≈8.7 s, P3 ≈44.6 s.

**Data disclosure.** P1 ran on real KolektorSDD2 (`kolektorSDD2` / `Downloads/KolektorSDD2`, `using_synthetic=False` in `artifacts/metrics/p1_metrics.json`). P2 uses real UCI optdigits; P3 uses a seeded `make_classification` simulator (as required by the handout). Verdict legend: PASS / CORRECT / WEAK (works, but content or evidence limited) / BLOCKED (explicit documented hold — needs user acceptance or a later re-forecast; **not** a fabricated metric) / WRONG (was wrong before this audit — fixed ones are marked "fixed").

**Master-goal note (2026-12-11).** Two honest pre-run forecast misses (P3.2 PREDICTIONS, P6.2 stress) are marked **BLOCKED (documented; needs-user)** below — evidence is real stdout/JSON, numbers were **not** edited to fit intervals. Criterion met: every row is PASS/CORRECT **or** explicit documented BLOCKED.

| ID | Part | Verdict | Evidence |
|----|------|---------|----------|
| H0 | Admin: name / ID | PASS | Ali Nikkhah / 405207341 in P1/P2/P3. CASE from ID: `{'seed_base': 70299, 'fn_cost': 8, 'label_cost': 20.0, 'budget': 200, 'batch': 10, 'init_pos': 5, 'area_pcts': [50, 70, 90], 'inspect_seed': 5, 'inspect_round': 5}` (matches `p1_metrics.json`). |
| H1 | No stubs / TODOs / blank answers | CORRECT | `rg TODO|except Exception|pass` clean; no `> …` answer placeholders; P1.2/1.3 rewritten for full 6-defect RANKING; RHO=0.23. |
| H2 | Environment printed | CORRECT | Each notebook prints python/torch/numpy/device (was absent). |
| P1.1 | dataset_summary | CORRECT | Real Kolektor: n_pool 1831 / val 500 (53 defects) / test 1004; P(≤1)=0.025, P(init_case)=0.186 (`p1_metrics.json` summary). |
| P1.2 | pick_case_images + 1.2a–c | PASS | Picker fixed: 2 nearest defects per area-percentile of pool (targets ≈1.56/2.66/5.69%); IDs `12131`/`11250`, `10628`/`11404`, `10516`/`10258`. 1.2a–c rewritten from panels; normals `12248`/`10370`. |
| P1.3 | Visual ranking `RANKING` | PASS | Full 6-id human order `11250` → `10258` → `10516` → `10628` → `12131` → `11404` (not DEFECT_ROWS order). Spearman `RHO=0.23` vs OOF (cached `p1_oof.npy`). |
| P2.1 | extract_features + 2.1 answer | CORRECT | ResNet-18 on CPU, features (3800, 512); weights fetched from download.pytorch.org. |
| P2.2 | df_random, full-pool, OOF, baseline plots | CORRECT | `p1_baseline_curves.png`; random AP 0.690 / cost 0.378 vs full-pool 0.764 / 0.307; 2.2c FP IDs `11186`/`11728`/`11442` + `RHO=0.23`. |
| P2.3 | Audit quantities | CORRECT | OPT_THRESHOLD +5.5%, OPT_BESTROUND +8.1%, P_CHANCE_WIN 0.0% (notebook stdout; JSON audit fields 0.055 / 0.081 / 0.0). |
| P3.1 | my_strategy + toy test (3.1/4.1) | CORRECT | k distinct positions asserted by `_check_pick`; toy probs ≈0.5. |
| P3.2 | PREDICTIONS | BLOCKED (documented; needs-user) | Honest forecast miss on real Kolektor: query_pos_rate / final_ap / final_cost all outside pre-run intervals (0/3 `in_interval` in notebook stdout + `p1_metrics.json` audit). Directions right; numbers **not** rewritten. Needs user acceptance (or a fresh pre-run forecast before another train) — do not fake hits. |
| P4.2 | df_mine paired run + timing | CORRECT | `verify_pairing` OK; select 2.1% / refit 97.9% of time (notebook stdout). |
| P5.1 | alc, bootstrap CI, EFFECT_ALC, plots | CORRECT | +0.0883 [+0.0748, +0.1027]; `p1_learning_curves.png`. |
| P5.2 | Inspect batch: YIELD, REDUNDANCY, WORST | CORRECT (fixed) | Was WRONG: REDUNDANCY "mine" averaged 20 seeds; WORST used most-informative pick. Now mine 0.164 vs random 0.016±0.034; WORST = train/11759 (highest cosine to labeled). |
| P5.3 | audit_predictions + distinguishing check | CORRECT | 0/3 intervals hit; directions right on the three claims. |
| P6.2 | Stress run | BLOCKED (documented; needs-user) | Real-data EFFECT_STRESS **+0.111 [+0.077,+0.145]** (`p1_metrics.json` / notebook stdout) still outside the narrow pre-run forecast band; mechanism cell not instrumented. Documented miss — **not** wrong code. Needs user acceptance (widen/re-write forecast before re-run) — do not invent a matching interval. |
| P7.1 | BEST, SAVING | CORRECT (fixed) | Was WRONG: "total cost" ignored `label_cost*n` and `VOLUME`. Now random n=90 / 9648.6, mine n=90 / 8643.6, label-all 1831 / 42755.5; saving 977.9 [618.7, 1360.4]. |
| P7.2 | Manager memo | PASS | Memo refreshed from `p1_metrics.json` real-data BEST/SAVING/AP (ID 405207341). |
| P8 | Bonus second strategy | CORRECT (fixed) | Was WRONG: farthest-first used `min` similarity; now `max`. Diversity ALC +0.080 [+0.064,+0.098] with fn_cost×2, budget/2. |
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
| G0 | Artifacts on disk | CORRECT | See `ARTIFACTS.md`; P1 metrics JSON/CSV present with `using_synthetic: false`; 90 P2 ckpts remain. |
| G1 | results.html sync | CORRECT (fixed) | Rebuilt from the JSON files after real-data re-run; synthetic disclosure / stale P1 CASE numbers removed. |
| G2 | Cold re-exec / ckpt reload | CORRECT | nbclient Restart & Run All OK (P1 real Kolektor; P2 ≈8.7 s, P3 ≈44.6 s); P2 and P3 reload checks assert equality. |
| G3 | Large checkpoint mirror | CORRECT | Checkpoints are small (P2 90 × few KB, P3 3 files); pushed to GitHub. |

## Anti-regression checklist

- [x] Every `results.html` number comes from a metrics file
- [x] Figures saved under `artifacts/figures/` and displayed
- [x] No leftover `TODO` / stubs
- [x] Seeds + environment printed
- [x] Real name / ID entered (Ali Nikkhah / 405207341)
- [x] P1 re-run on real KolektorSDD2 (`using_synthetic=False`)
- [x] P1.2 / P1.3 visual answers (human ranking set)
- [x] P1 manager memo refreshed to real-data totals
