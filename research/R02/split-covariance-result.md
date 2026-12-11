# Conditional covariance from rounded QCD/QED split errors

**State:** corrected interval analysis independently reviewed and accepted as a conditional diagnostic. This is not an empirical covariance or a PRISM physical result.

The calculation follows the prediction frozen in [the preregistered note](split-covariance-prediction.md) at commit `c7ac51bfdee837bb7955cf5224f8c1ef1527cf30`. Its marginals are from Table 1 of [Borsanyi et al. (2015)](https://doi.org/10.1126/science.1257050), recorded as source [S-0003](../../workflow/records/sources/S-0003.md). The paper reports total, QCD and QED neutron–proton splitting errors. Its decomposition is first order in the isospin-breaking parameters and has an ambiguity at order $O(\alpha\delta m)$.

Assuming the total and its two components refer to the same paired distribution and obey $T=Q+E$, the covariance identity is

$$\operatorname{Cov}(Q,E)=\frac{s_T^2-s_Q^2-s_E^2}{2},\qquad
\rho_{QE}=\frac{\operatorname{Cov}(Q,E)}{s_Qs_E}.$$

| Error budget | $s_T$ (MeV) | $s_Q$ (MeV) | $s_E$ (MeV) | Conditional covariance (MeV$^2$) | Rounding interval (MeV$^2$) | Conditional correlation | Rounding interval |
|---|---:|---:|---:|---:|---:|---:|---:|
| Statistical | 0.16 | 0.17 | 0.07 | -0.00410 | [-0.0061125, -0.0021125] | -0.3445 | [-0.4759, -0.1969] |
| Systematic | 0.23 | 0.24 | 0.14 | -0.01215 | [-0.0152125, -0.0091125] | -0.3616 | [-0.4283, -0.2872] |

Correlation interval endpoints in the table are rounded outward to four decimal places.

The frozen prediction passed: both covariance intervals remain strictly negative, and the correlation intervals remain within $[-1,1]$. The endpoints allow each published standard error to vary by $\pm0.005$ MeV. The calculation retained statistical and systematic budgets separately and used no random draws.

An independent review caught an error in the first written proof: correlation is not decreasing with the QED error across the entire statistical box. The numerical interval from the first run was still correct, but its proof was incomplete. The corrected analysis uses $\partial\rho/\partial s_T>0$ and $\partial\rho/\partial s_Q<0$ throughout both boxes, placing the extrema at the total/QCD boundaries. At those boundaries, the statistical lower correlation increases with $s_E$ and reaches its minimum at $s_E=0.065$ MeV, while the statistical minimum covariance uses $s_E=0.075$ MeV. The systematic lower correlation decreases with $s_E$ and reaches its minimum at $s_E=0.145$ MeV. At both upper total/QCD boundaries, correlation decreases with $s_E$ and reaches its maximum at the lower QED endpoint. The corrected script checks these analytic boundary reductions and includes any interior stationary point in $s_E$ before reporting the exact interval.

## Limits and next step

The published marginal errors do not establish that total, QCD and QED values were paired sample by sample. The source describes 2000 bootstrap samples for statistical errors and an AIC-weighted histogram for systematic errors, but the inspected paper and supplement did not provide the paired split samples or the joint systematic-model draws. The calculation therefore cannot be treated as an observed covariance. The source's mixed-order split convention also needs to match any response coefficients before the values could be combined.

The first run is retained at [`runs/split-summary-v1`](runs/split-summary-v1/conditional-covariance.json) as a preliminary audit record. Its metadata records the implementation hash, but the original source snapshot is unavailable, so that run is not relied on as the reproducible result. The corrected and independently reviewed run is [`runs/split-summary-v2`](runs/split-summary-v2/conditional-covariance.json), with its tabular summary and verified implementation, input and output hashes alongside it. The generating script is at [`compute_split_covariance.py`](compute_split_covariance.py). Both runs check the same frozen input blobs before calculating.

Task [T-0001](../../workflow/records/tasks/T-0001.md) remains open. Request paired statistical replicas and paired systematic-model results with the adopted split convention and reuse terms. Until those inputs are available and reviewed, empirical physical covariance is unavailable and R02/R03 remain blocked.
