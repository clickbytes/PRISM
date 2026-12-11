# R00 — source-anchored QCD sensitivity envelope

2026-12-11. **PASS for the declared leading-order surrogate and scenario box; not empirical identifiability.** Frozen [PLAN.md](PLAN.md) at ff447d6f3df4893ecf7b8ff056727a2e54e7b5ab. This is a continuation of R00 numerical preflight; R00 and R01 remain open. No new physical mutation.

## Inputs and provenance

The published values 43.7 ± 3.6 MeV and 28.6 ± 9.3 MeV for the pion-nucleon and strange sigma terms were verified in the abstract of Agadjanov et al., [PRL 131, 261902 (2023)](https://doi.org/10.1103/PhysRevLett.131.261902). The physical average nucleon rest energy is constructed from [CODATA proton rest energy](https://physics.nist.gov/cgi-bin/cuu/Value?mpc2mev) and [neutron-proton difference](https://physics.nist.gov/cgi-bin/cuu/Value?mnmmpc2mev). Using this average with isosymmetric lattice derivatives is an approximation. [FLAG Review 2024](https://doi.org/10.1103/nfzp-p5dn), published 2026, has been identified at abstract level. No joint sigma covariance, consistently matched chiral/EM response, or independent physical response data have been obtained. r=27.33 and k=0.93299 remain fixture values; r=[25,30] and k=[0.5,1.5] are chosen scenarios, not measurements. The two quoted-uncertainty boxes are deterministic ranges, not a simultaneous confidence region.

## Analytic result within the model

Let a=σπN/MN, b=σs/MN, r=ms/mhat, k be the splitting coefficient of the existing R01 surrogate. For a≠1/2, k≠-1, the normalized null vector of J4 is

$$v=(x,1,x/[2(1+k)],x/2,0)^T,\qquad x=b/(1/2-a).$$

The kaon row applied to v equals

$$s_K= \frac{r}{2(1+r)}(1-x).$$

Direct symbolic determinant:

$$\det J_5=\frac{r(1+k)}{4(1+r)}[1-2(a+b)].$$

For r>0 and k>-1 this matrix becomes singular precisely at a+b=1/2. At the explicit negative control a=.2,b=.3, the rank is four. These are algebraic properties of the model, not fundamental QCD identities.

For strange log offset S=.01, enforce X=xS, E=X/2, Z=0, D=log((exp(E)+k)/(1+k)). Evaluating all four nonlinear constraints gives maximum log residual 6.67e-16 over the grid. The exact surrogate kaon ratio relative to baseline is sqrt((1+r exp(S-X))/(1+r)). With positive a,b and x<1 in the declared box, response and finite shift decrease as a,b increase and increase as r increases. Thus those extrema occur at opposite corners (not merely the sampled grid). The SVD extrema reported are grid extrema, not rigorous continuous singular value bounds.

## Executed result

| Quantity | Value |
|---|---:|
| Grid points (21^4) | 194481 |
| J4 rank | 4 throughout |
| J5 rank | 5 throughout |
| Negative control rank | 4 |
| s_K central | 0.4499493830 |
| s_K deterministic range | 0.4265539655 to 0.4726950701 |
| Determinant range | 0.2852294110 to 0.5449293728 |
| Smallest unweighted J5 singular value, grid range | 0.3931378821 to 0.4493900773 |
| Kaon ratio shift at S=.01, central | +0.4510373724% |
| Same shift range | +0.4275378931% to +0.4738886413% |
| Maximum linear null residual | 1.39e-17 |
| Maximum nonlinear log residual | 6.67e-16 |

Run: OPENBLAS_NUM_THREADS=1 python research/R00/sigma-envelope/run.py (Python 3.13.5, NumPy 2.3.5, SymPy 1.14.0; CPU float64, no random draw). [Code](run.py), [stdout JSON](result.json). Local executed code Git blob 240f4ce83b6c7530911d22ffd845914dc4ca604a; stdout blob 877b4ebb48cbde927570071cd1f00ed5353addcf. All assertions passed.

## Next discriminating calculation

If the first four rows stay fixed and the kaon response acquires a higher-order correction δj, cancellation requires δj·v=-s_K (at central values about -0.450). A correction solely to the strange logarithmic derivative of the kaon row would need -0.450. If the pion or other four rows also change, v itself must be recomputed; no quantitative higher-order chiral bound is asserted here. Obtain an internally consistent lattice/χPT response and its covariance, including mass-ratio, splitting and EM conventions. Compare identifiable directions after whitening and nuisance profiling. A measured central kaon mass is not independent evidence for a new mechanism.

Decision: useful robust toy-model benchmark, not a confirmed physical model. R00/R01 completion remains 0/12. Missing covariance and physical matching are explicit blockers; independent review and research-boilerplate integration remain open.
