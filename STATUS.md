# Laboratory status

**2 of 12 fixed stages accepted (16.7%).** The programme hypothesis is unchanged. The decisions below apply to the pinned workflow and the frozen synthetic model.

| Stage | Decision and evidence |
| --- | --- |
| R00 | Accepted the record-to-report workflow after clean-checkout replay, stale-report detection and malformed-record rejection. All 14 direct dependency pins matched. The FRACTALS pin did not substantiate the QCD-001/002 attribution. [Source audit](research/R00/physics-audit.md), [dependency manifest audit](research/R00/dependency-audit.md), [independent review](research/R00/review.md). |
| R01 | Accepted the synthetic pilot. The kaon row raised rank from four to five in the baseline and all six stress scenarios. A duplicate preserved rank four. Shared covariance preserved the information matrix within 2.23e-16. [Iteration](workflow/records/iterations/I-0002.md), [spectra](research/R01-qcd/raw/analytic-spectra.csv), [nonlinear scans](research/R01-qcd/raw/nonlinear.csv). |

**Next question.** Can a documented physical-point dataset supply compatible joint QCD response and calibration covariance? The reader can start the source audit. R02 can reuse the coordinate definitions and analytic benchmark. R03 can reuse shared-denominator and covariance controls. Physical flavour and nuclear adapters await the missing input. The third iteration also reviews prior claims and negative results. [Assigned packet](graphs/lab-plan.json), [open task](workflow/records/tasks/T-0001.md).

## Verification

Run the following from the repository root using the recorded CPython 3.14.7 and NumPy 2.5.4 environment for byte-level replay.

```sh
python research/R00/verify_checkout.py
python research/R01-qcd/replay.py
python research/R01-qcd/compare.py
python graphs/check_lab_plan.py
```

The independent reviewer reproduced both numerical deposits byte for byte and verified the nonlinear solutions by eliminating the constraints. The finite-difference and analytic Jacobians differed by at most 1.16e-10. Each native null residual passed 1e-10. Applying the analytic matrix to the independently estimated direction gave 1.205e-10. The largest constrained nonlinear residual was 3.34e-16. The replay script checks frozen question bytes in a disposable checkout because the live question now records the outcome.

The release self-test on the open draft 0.2 iteration initially failed: its synthetic closed iteration is hardcoded to 0.1. The failure was retained in the audit history here. The test passed against the closed 0.2 iteration. Draft metadata supports validation. No release has been made.

## Initialization snapshot

# Status — 2026-12-11

Documentation and dependency bootstrap only. R00–R11 research completion 0/12 (0%). All graph nodes planned; no physical model, source covariance audit, independent numerical reproduction, executable sensitivity engine or dashboard verified. Next: R00 then R01. FAFO is a methodology from the discussion; no accessible clickbytes/FAFO repository was found when initializing. Do not invent a gitlink. Research-boilerplate is pinned as a reference, not copied/installed. No license for new PRISM files chosen here; upstream licenses remain separate. Author may select project licensing before distribution/reuse.

## R00 preflight — 2026-12-11

A [synthetic QCD fixture preflight](research/R00/fixture-preflight/RESULT.md) passed all frozen local numerical checks: full SVD, finite-difference Jacobian, duplicate row, nonlinear constraint solve. This updates the initial bootstrap note only: no empirical source/covariance audit, independent review, full numerical engine or boilerplate integration has been completed. R00 and R01 remain open; roadmap 0/12. Mainline-only documentation and fixture implementation by owner instruction.

## R00 source-anchored scenario — campaign 002

[194481-point scenario and exact determinant](research/R00/sigma-envelope/RESULT.md) passed; lattice sigma-term inputs are sourced, other coefficients and boxes remain fixtures/scenarios. No empirical covariance or higher-order response validation. R00/R01 remain open, 0/12.

## External MIDDLEGROUND intake — 2026-12-19

[Clock/volume and graph identifiability intake](research/middleground-2026-12-19/README.md) records a proposed known-outcome synthetic test with explicit observation equivalences and calibration requirements. Existing research roadmap completion and empirical QCD gates are unchanged.

[MG-REL-02 observation and calibration follow-up](research/middleground-2026-12-19/mg-rel-02-session-01.md) pins the new known-outcome evidence to the source checkpoint; native fixture validation remains pending.

[Permanent findings register](FINDINGS.md) indexes the source intake and native records.


## NEXT-96 source intake — 2026-12-20

[PRISM-NEXT96-2026-12-20](research/middleground-2026-12-19/next96-identifiability.md) records the scoped source results and proposed discriminating test. Native claim status and gate accounting remain as previously recorded.
