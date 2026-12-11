# Conditional QCD/QED split covariance check

Prediction frozen before the derived-error calculation. This is a source-consistency check for task T-0001. It is not a PRISM physical result or an empirical likelihood.

## Question

Do the published rounded marginal errors for $T=Q+E$ constrain the covariance between the strong and electromagnetic contributions to the neutron-proton mass splitting?

## Prediction

If the reported total, QCD and QED errors describe paired distributions obeying $T=Q+E$ at the paper's stated linear order, the implied covariance is negative for both the statistical and systematic components. Allowing each printed standard error to vary over its rounding interval of $\pm0.005$ MeV should leave the sign negative. If the interval crosses zero, the printed marginals do not robustly determine even the covariance sign.

Even a robust negative sign will remain conditional because no paired sample values or per-model joint systematic samples were found in the cited paper. It will not satisfy the physical covariance input required by R02 or R03.

## Frozen calculation

Use Table 1 central marginal standard errors for $T$, $Q$ and $E$. For each component of uncertainty compute

$$\operatorname{Cov}(Q,E)=\frac{s_T^2-s_Q^2-s_E^2}{2},\qquad
\rho_{QE}=\frac{\operatorname{Cov}(Q,E)}{s_Qs_E}.$$

Repeat over all endpoint combinations of the closed rounding intervals $[s-0.005,s+0.005]$ MeV. Retain the statistical and systematic error budgets separately. No distributions, Gaussian assumptions, random draws, or cross-source independence assumptions are introduced. The additive identity is treated as a conditional first-order relation, with the source's $O(\alpha\delta m)$ separation ambiguity recorded.

## Acceptance and resource bound

The script must emit the central conditional values and exhaustive rounding envelopes, record every input and hash, use standard-library float64 arithmetic, and fail if covariance ranges fail to be negative as predicted. A pass establishes only the conditional algebra. No physical uncertainty claim is authorized from it.
