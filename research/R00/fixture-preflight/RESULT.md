# R00 / synthetic fixture preflight — result

Date 2026-12-11. **PASS, synthetic fixture only.** [Frozen plan](PLAN.md) committed at b70edf95b43234a876c22f1fafecaa5b5afb5d3d before computation. This is a limited tooling preflight, not closure of R00 or R01. The coefficients are the original synthetic fixture at c8c46da4d075c7f95a8a1a32891aa7924c93e5cb, not measured QCD inputs. No physical mutation.

Run from repository root with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, CPU float64:
```sh
OPENBLAS_NUM_THREADS=1 python research/R00/fixture-preflight/run.py
```
The script ran successfully in the execution container. [Machine-readable numerical output](result.json) contains the executed values, transcribed as JSON (not a byte-for-byte stdout archive). The script's local Git blob ID was 84083f82f4f7405ba76d6ecdf868160bdbb589a0. All assertions passed; no empirical covariance, seed or GPU use.

| Gate | Result |
|---|---|
| J4 rank, tolerance 1e-10 σmax | 4 |
| J5 rank after kaon row | 5 |
| Duplicate-row negative control | rank 4 |
| Null residual infinity norm | 5.23e-16 |
| Maximum derivative absolute error (step sweep) | 8.61e-7; all elementwise preregistered checks passed |
| Smallest J5 singular value | 0.422049 (unweighted, declared coordinates) |
| Max nonlinear constrained residual over scans | 2.22e-16 |
| Kaon ratio shift at strange log offset +0.01 | +0.451038% |
| Kaon ratio shift at strange log offset -0.01 | -0.448865% |

The full root-solve predictions are stored, not forced to zero. A duplicate measurement does not remove a local nullspace. A kaon observation lifts this particular synthetic degeneracy. This is not a demonstration of physical identifiability at actual experimental precision: the theory response, covariances, shared calibration, higher-order chiral corrections and physical parameter metric are still unverified.

Next: finish R00 literature/source manifest, submodule and workflow validation, then run R01 with appropriately sourced inputs and independent review. The roadmap stays 0/12. Full upstream test suites and boilerplate validators were not executed; no new claim or release adopted.