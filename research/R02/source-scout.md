# R02 physical-input source survey

**Decision for task T-0001.** Two complementary primary calculations supply relevant marginal observables. Neither supplies the complete public joint physical covariance needed to normalize and combine the R01 response coefficients.

| Input block | Candidate source | Joint information found | Missing for PRISM |
|---|---|---|---|
| Light and strange nucleon response | Agadjanov et al. 2023, CLS $N_f=2+1$ | Simultaneous fits explicitly account for sigma-term and lattice-spacing correlations. Bootstrap errors and scale-setting input are described. The near-physical E250 ensemble has $M_\pi=128$ MeV and $M_K=489$ MeV. | No published covariance matrix or paired bootstrap draws found in the inspected paper. No electromagnetic/isospin-breaking response. No joint file for $\sigma_{\pi N}$, $\sigma_s$, $m_N$, $t_0$ and the quark mass ratio. Reuse rights for ensemble data are unresolved. |
| Strong and electromagnetic neutron-proton splitting | Borsanyi et al. 2015, four-flavor QCD+QED | Reports the total, QCD and QED parts, 2000-bootstrap statistical errors and AIC histogram systematic errors. The split is convention-defined at linear order. | No paired replicas or covariance table found in the inspected article and supplement. The $O(\alpha\delta m)$ separation convention must match any scalar response. This source has no sigma terms. |
| Light-to-strange mass ratio | PDG 2025 and FLAG 2024 extracts documented in the R00 ledger | Each supplies a marginal ratio. | Compilations overlap in underlying ensembles and do not report joint covariances with the sigma calculations. Do not combine them as independent measurements. |

The source records [S-0002](../../workflow/records/sources/S-0002.md) and [S-0003](../../workflow/records/sources/S-0003.md) distinguish source support from missing paired data. The Agadjanov fit reports $\sigma_{\pi N}$ and $\sigma_s$ jointly, and says that the fit accounts for correlations among sigma terms and lattice spacing. This proves internal joint fitting, not availability of the numerical cross-covariance. Its published marginal split errors cannot reconstruct that covariance by themselves.

The Borsanyi paper's stated linear-order decomposition makes a conditional algebraic check possible. The frozen calculation is specified in [the pre-calculation prediction](split-covariance-prediction.md). If its rounding-bounded result has a stable sign, it remains a diagnostic only until paired samples and systematic-model pairings are verified.

## Required joined source package

For the lattice sigma source, request paired bootstrap or jackknife outputs for $\sigma_{\pi N}$, $\sigma_s$, $\sigma_0$, the reference nucleon mass, scale variable and quark mass ratio, plus the transformation and covariance labels. For the QCD+QED calculation, obtain paired results for the total and both split components across bootstrap samples and model variants, including the adopted subtraction convention and any mixed-order correction. For the mass ratio, select one compilation and trace its input ensembles before joining it. Record the source groups for shared scale-setting and common mass measurements.

**Current state: BLOCKED for empirical joined covariance.** The source survey narrows the request to named studies and missing columns. No value was imputed and no uncertain covariance was set to zero.
