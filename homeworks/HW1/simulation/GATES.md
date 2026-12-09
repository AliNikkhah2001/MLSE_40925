# MLSE HW1 simulation — acceptance gates

Machine: NVIDIA GeForce RTX 4050 Laptop GPU (6 GB), `torch 2.14.0+cu130` (PyTorch only — TensorFlow not installed).
Notebooks: `P1_AL.ipynb` (Active Learning), `P2_CL.ipynb` (Curriculum Learning), `P3_PU.ipynb` (Positive–Unlabeled).
Evidence date: 2026-12-09.

Gate dimensions per row: **Correctness** / **Completeness** / **Metrics / quality** / **Repro**.

| ID | Part | Subpart | Pts | Done | Evidence |
|----|------|---------|-----|:----:|----------|
| H0 | Admin | Name / ID filled | — | ☑ | Cell 1: `STUDENT_NAME`, `STUDENT_ID` set |
| H1 | All | No stubs | — | ☑ | `rg` on code cells: zero `TO DO` / bare `pass` / `None` placeholders; 0 notebook errors |
| H2 | All | Environment printed | — | ☑ | stdout: device, GPU name, VRAM, package versions |
| P1.1 | P1_AL | `dataset_summary` (1.1) | 3 | ☐ | SUMMARY printed; `p_init_case` matches hypergeom |
| P1.2 | P1_AL | `pick_case_images` + show (1.2) | 6 | ☐ | 6 defect + 6 normal rows displayed with areas |
| P1.3 | P1_AL | `RANKING` (1.3) | 5 | ☐ | Six defect IDs, top/bottom recorded |
| P2.1 | P1_AL | `extract_features` + `FULL_POOL_REFERENCE` (2.1) | 3 | ☐ | FEATS shape printed; reference AP/cost printed |
| P2.2 | P1_AL | `df_random`, `OOF`, baseline plots (2.2) | 5 | ☐ | Baseline AP/cost curves + full-pool line; `RHO` printed |
| P2.3 | P1_AL | Audit quantities (2.3) | 6 | ☐ | `OPT_THRESHOLD`, `OPT_BESTROUND`, `P_CHANCE_WIN` printed |
| P3.1 | P1_AL | `my_strategy` + toy test (3.1, 4.1) | 12 | ☐ | Toy-state output explained; implementation returns exactly `k` distinct positions |
| P3.2 | P1_AL | `PREDICTIONS` forecasts (3.2) | 6 | ☐ | ≥3 forecasts with low/high intervals |
| P4.2 | P1_AL | `df_mine` paired run + timing (4.2) | 8 | ☐ | `verify_pairing` OK; t_select/t_fit table printed |
| P5.1 | P1_AL | `alc`, `paired_bootstrap_ci`, `EFFECT_ALC`, plots (5.1) | 6 | ☐ | ALC effect + CI; AP/cost learning curves with bands |
| P5.2 | P1_AL | `BATCH_ROWS`, `YIELD`, `REDUNDANCY`, worst-pick (5.2) | 8 | ☐ | Inspected batch image + yield/redundancy table |
| P5.3 | P1_AL | `audit_predictions` + distinction check (5.3) | 6 | ☐ | Forecast audit table + two-explanation check run |
| P6.2 | P1_AL | Stress run `EFFECT_STRESS` (6.2) | 7 | ☐ | Stress vs baseline effect printed; mechanism measured |
| P7.1 | P1_AL | `BEST`, `SAVING` (7.1) | 4 | ☐ | Best n/cost per method + paired savings CI printed |
| P7.2 | P1_AL | Manager memo (7.2) | 10 | ☐ | Memo prose + cost/savings numbers |
| P8 | P1_AL | Bonus second strategy (+5) | +5 | ☐ | Forecasts + run with fn_cost doubled / budget halved |
| P2.1 | P2_CL | `loss_scores` + `rank_groups` (Part 1) | 20 | ☐ | Per-example losses + class-balanced groups printed |
| P2.2 | P2_CL | `build_pools` + `stage_at` + `loss_budget` (Part 2) | 30 | ☐ | Nested pools + stage boundaries + accounting printed |
| P2.3 | P2_CL | `run_experiments` grid + summary/plots (Part 3) | 25 | ☑ | 6 methods × 3 budgets × 5 seeds = 90 runs; mean±std curves; rho printed |
| P2.4 | P2_CL | `choose_policy` + test-set check (Part 4) | 25 | ☑ | Selected policy per budget at min_hard=55; test_report displayed |
| P2.b | P2_CL | `alternative_stage` bonus (Bonus) | +10 | ☑ | Three-stage schedule; paired diff vs reference at budget 50 |
| P3.1 | P3_PU | `make_pu_labels` + `pi_U` derivation (Part 1) | 15 | ☐ | SCAR/SAR labels; unlabeled-fraud fraction matches derivation |
| P3.2 | P3_PU | `fit_naive_classifier` + score histogram (Part 2) | 10 | ☑ | Naive metrics printed; histogram saved to artifacts |
| P3.3 | P3_PU | `estimate_c` + `ElkanNotoClassifier` (Part 3) | 20 | ☑ | c_hat, pi_hat printed vs true values |
| P3.4 | P3_PU | `sigmoid_loss`, `pu_risk_terms`, `pu_objective`, `train_pu_model` (Part 4) | 25 | ☑ | uPU + nnPU runs; risk/audit-error curves saved |
| P3.5 | P3_PU | Prior grid + SAR recall-by-amount (Part 5) | 15 | ☑ | prior_df plotted; recall_by_amount table |
| P3.6 | P3_PU | `business_cost`, `bayes_threshold`, cost table (Part 6) | 15 | ☑ | Bayes threshold + cost table per 1k txns |
| P3.b | P3_PU | Audit-oracle bonus (+10) | +10 | ☑ | ≤200 reviews; threshold tuned; CI reported |
| P0 | All | Artifacts on disk | — | ☐ | Every claim path in `ARTIFACTS.md` exists |
| P1 | All | results.html sync | — | ☐ | HTML numbers equal notebook prints / metrics JSON |
| P2 | All | Cold re-exec / ckpt reload | — | ☐ | nbclient Restart & Run All OK; final figures regenerated from loaded ckpt |
| P3 | All | Large ckpt mirror | — | ☐ | git-LFS tracked or public link cell |

## Anti-regression checklist (past DGM/SPML mistakes — do not repeat)

- [ ] No metric claimed without notebook stdout / metrics file
- [ ] Final figures generated from **loaded** checkpoint, not just `plt.show()`
- [ ] No “freshly trained” lie on a load-only path
- [ ] Figures saved under `artifacts/figures/` **and** displayed inline
- [ ] `results.html` written in same change set as the run
- [ ] Zero leftover `TO DO` / stub `None` / bare `pass` in student cells
- [ ] Seed + hyperparameter dump printed (reproducible)
- [ ] Every `results.html` number traceable to a metrics file
