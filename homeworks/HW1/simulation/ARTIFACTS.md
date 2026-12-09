# MLSE HW1 simulation artifacts

All claims in `P1_AL.ipynb`, `P2_CL.ipynb`, `P3_PU.ipynb` and `results.html` map to files below.

## Layout

| Path | Role | Notebook |
|------|------|----------|
| `artifacts/figures/p1_*.png` | P1 images: defect/normal examples, ranking, baseline curves, audit plots, learning curves, stress plots, cost curves | P1_AL |
| `artifacts/figures/p2_*.png` | P2 curves: mean±std accuracy vs budget; rho; test-set check | P2_CL |
| `artifacts/figures/p3_*.png` | P3 plots: score histogram, risk/audit-error curves, prior sensitivity, recall-by-amount | P3_PU |
| `artifacts/metrics/p1_*.json` | P1 numeric results (summary, baseline, effect, stress, savings) | P1_AL |
| `artifacts/metrics/p2_*.json` | P2 run grid (results, models metadata, correlations) | P2_CL |
| `artifacts/metrics/p3_*.json` | P3 metrics (c_hat, pi_hat, prior grid, SAR recall, cost table) | P3_PU |
| `artifacts/checkpoints/p2_*.pt` | Trained curriculum models keyed (method, budget, seed) | P2_CL |
| `artifacts/checkpoints/p3_*.pt` | Trained uPU/nnPU MLPs | P3_PU |
| `GATES.md` | Acceptance-gate checklist with evidence | — |
| `results.html` | Human summary synced to notebook metrics | — |

## Data sources (not shipped)

- P1_AL: KolektorSDD2 (ViCoS Lab) — `DATA_ROOT` points to folder with `train/` and `test/`; each `N.png` has matching `N_GT.png`. Not in repo (~large); set `DATA_ROOT` before running.
- P2_CL: UCI optdigits (`optdigits.tra` / `optdigits.tes`) — auto-downloaded and cached in `optdigits_cache/`.
- P3_PU: synthetic via `make_classification`; fully reproducible from seed.

## Stack note

All three notebooks use **PyTorch 2.14.0 + CUDA** on this machine (RTX 4050 Laptop, 6 GB VRAM). TensorFlow is not installed; where a handout allowed TF or PyTorch, PyTorch is used. ResNet-18 (P1) downloads ImageNet weights on first run (~97 MB).
