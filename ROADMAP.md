# Fixed initial roadmap

Consult [status](STATUS.md) for accepted stages and blockers. Completion = stages with documented acceptance or defensible negative closure / 12. Report blocked separately, and do not inflate progress using new graph nodes.

| ID | Research question / method | Acceptance and output |
|---|---|---|
| R00 | Audit pinned sources, literature, prior work and boilerplate compatibility; install validated record workflow | Source ledger, provenance manifest, reproducible environment, no fake prior claims |
| R01 | Reproduce QCD-001/002 sensitivity and strange blind direction | Independent analytic/numerical derivatives, full SVD, kaon contrast, nonlinear and uncertainty checks |
| R02 | All six quarks, charged leptons, neutrino sector | Common RG convention, threshold matching, CKM/PMNS and parameter map; distinguish input from prediction |
| R03 | Nuclear response | NICEIL adapter, binding/decay sensitivities with correlated nuclear errors and benchmark |
| R04 | Atomic/molecular/nuclear clocks | Clock-ratio sensitivities with relativistic/nuclear corrections, common-mode control |
| R05 | Equivalence principle | Reproduce dilaton charges, composition degeneracy, source coupling and experimental covariance |
| R06 | Cross-domain uncertainty | Joint covariance and graph chain-rule checks; duplicate observation invariance |
| R07 | Scale-dependent information | Fixed parameter metric and matched precision, RG baseline, uncertainty bands, no inference of physical dimension from rank |
| R08 | Shared perturbation directions | Principal angles between comparable subspaces, bootstrap and null controls; distinguish causal explanation |
| R09 | Experiment design | Compare conditional E/D-optimal or information-gain selection against random/cheap baseline on held-out simulations |
| R10 | Minimal mechanisms | Compare reduced physical models to existing FN, modular, scalar/dilaton and SM baselines; account for full parameter cost |
| R11 | Independent falsification | Frozen external prediction, replication or negative/inconclusive verdict and archived artifacts |

Dependencies: R00→R01→R02; R01→R03→R04; R03→R05; R02/R04/R05→R06→R07/R08→R09→R10→R11. No cosmological solver until validated domain adapters. R07 is the main FRACTALS bridge. R01 is the first numerical pilot after R00.
