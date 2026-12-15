# Mathematical contract

Use dimensionless coordinates θ, e.g. log(mq/ΛQCD) in a consistent renormalization scheme; record domain, scale, frame and reference. For signed/zero observables use a stated transformation instead of log. Let f(θ,η) be predicted transformed observables, η nuisance, y measured in the same coordinates, C their covariance including correlated theory errors. A positive definite C=LLᵀ gives whitened Jw=L⁻¹∂f/∂θ. For singular C isolate exact constraints, work on supported subspace and disclose dropped modes; never silently invert. Fixed-C Gaussian Fisher I=JwᵀJw; for parameter-dependent C include 1/2 tr(C⁻¹C_,i C⁻¹C_,j) and use the actual likelihood for non-Gaussian data.

## Identifiability
Compute full SVD Jw=UΣVᵀ, including null basis for wide matrices. Separate algebraic rank, tolerance-dependent numerical rank, statistical sensitivity and global identifiability. Parameter units/metric matter: use θ=θ0+S z with declared invertible S (or prior metric), analyze Jw S; report sensitivity to S, tolerance and uncertainty. Local null vectors need nonlinear profile scans, finite perturbations and disjoint branches to test global degeneracy. Exact equivalence requires a proved transformation preserving all observables of a specified theory, not merely the selected dataset.

If W spans proven redundant tangent directions, construct an orthonormal complement Q (in the declared metric); use Jw Q, and require Jw W≈0 as a diagnostic, not proof. For a linear scale operator A, compatibility with a fixed quotient requires P A W=0, P=QQᵀ. Nonlinear flows require projectability on equivalence classes; scale-dependent bases need the derivative of the projector. A change of physical scale must be invariantly defined.

Profile nuisance via Schur complement Iθθ−Iθη(Iηη+Iprior)⁻¹Iηθ when applicable; otherwise use likelihood profiling or marginalization with explicit priors. Do not double count shared data or calibration. Posterior correlation is not causal evidence.

## Scale and design
At matched θ, scale and parameter metric, calculate entropy effective rank exp(−Σ wi ln wi), wi=λi/Σλi for nonnegative eigenvalues of information. Zero total information is undefined (report separately); zero eigenvalues contribute zero. This is a dataset/model-specific effective rank, not Hausdorff or spectral dimension. Compare identical budgets, nuisance, precision and parameter basis across scales. Test ordinary RG and crossovers before any log-periodic alternative; fit on discovery, evaluate on held-out scales with look-elsewhere controls.

Rank proposed measurements using conditional covariance given existing data, projected sensitivity along weak directions, E-optimality (minimum eigenvalue), D-optimality (log determinant with declared prior or fixed identifiable subspace), or expected information gain per cost. Validate rankings using simulated repeated measurements; correlated duplicates must not count as independent. Report uncertainty of ranks and design decisions.

## Compression
Compare full models versus reduced physical mechanisms with all charges, discrete choices, priors, hyperparameters and search costs accounted for. A low-rank approximation or sufficient statistic is not a physical explanation. Require a symmetry/dynamics or explicit effective-law derivation and a withheld observable. Use likelihood ratios only with valid calibration; compare predictive scores and complexity with common data. Control multiple testing by replaying the entire selection pipeline on null simulations. No p-value if calibration is unaffordable.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](../research/pressure-identifiability/README.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
