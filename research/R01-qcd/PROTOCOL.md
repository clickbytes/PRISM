# R01 — QCD local identifiability pilot (planned preregistration)

Question: do four selected observables leave a local blind direction in a five-parameter leading-order response model, and does a kaon ratio lift it robustly? This is a reproduction of exploratory chat calculations, not a new physics claim. No results run in this repository yet.

Coordinates: θ=(ln(mhat/Λ3),ln(ms/Λ3),ln((md−mu)/Λ3),ln(me/Λ3),ln α); common scheme and scale, positive splitting. MN=(mp+mn)/2. Outputs f=ln(MN/me),ln(mπ/MN),ln((mn−mp)/MN),ln α, optionally ln(mK/MN). Reference inputs must be sourced at R00; chat coefficients below are synthetic rounded fixtures only.

J4 rows:
- [0.04654,0.03046,0,-1,0]
- [0.45346,-0.03046,0,0,0]
- [-0.04654,-0.03046,1.93299,0,-0.93299]
- [0,0,0,0,1]

Leading chiral mπ²∝mhat Λ, mK²∝(mhat+ms)Λ; kaon row [0.5/(1+r)−a,0.5r/(1+r)−b,0,0,0], r=ms/mhat, a=σπN/MN, b=σs/MN. Synthetic fixture r=27.33. Expected rank 4→5 (exact toy, tolerance 1e-10 σmax), null vector normalized to strange component 1 approximately (0.06717,1,0.01738,0.03359,0). Rounded expected values are not data. Verify Jv residual <1e-10 using unrounded computed v, then derive kaon response (~0.45% for 0.01 log step). Independent finite differences on explicit nonlinear surrogate: MN/MN0=exp(a θ1+b θ2), pion/pion0=exp(θ1/2), electron/electron0=exp(θ4), Δnp/Δnp0=(1+k)exp(θ3)−k exp(θ5), k=0.93299, kaon/kaon0=sqrt((exp θ1+r exp θ2)/(1+r)). All θ here are offsets; distinguish absolute coordinates. Use steps 1e-3 to 1e-6 and require derivative agreement at 1e-6 relative or 1e-8 absolute. Scan ±0.01 and ±0.05 along null vector; then solve nonlinear constraint of four observables and check residual <1e-9 in toy. Do not force zeros in outputs. Negative control duplicate a row; rank cannot increase. Positive control independent kaon row. Report exact singular values, tolerances, both null bases and residuals.

Physical upgrade: obtain lattice sigma terms with correlations, consistent light/strange mass ratios, strong/EM neutron-proton splitting and chiral corrections; include strange dependence of B0, EM and isospin effects, and uncertainty. Sample joint uncertainty, not arbitrary independent Gaussian draws where covariance absent. If source covariance unavailable, report sensitivity scenarios and BLOCKED for empirical uncertainty claims. Use covariance of transformed observables and nuisance profiling. Compare kaon, hyperon and other measurements using conditional information gain. Freeze selection and test on external benchmark. Known kaon mass is not independent confirmation of new scalar dynamics; sensitivity needs theory input.

Outputs: input manifest, reproducible script, tests, JSON matrices/SVD, nonlinear residual table, uncertainty sensitivity, iteration record with decision. No physical model confirmation inferred from fixture. Seed 20261211 for synthetic controls; CPU FP64. The numerical criteria above are pilot choices, subject to versioned preregistration before real data.
