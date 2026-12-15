# Pressure identifiability and geometry mismatch

2026-12-15 · External exploratory research intake. No native claim ID, release, preregistration, or accepted solver is asserted. [Canonical hypothesis and limits](https://github.com/clickbytes/OBJECTIVITY/blob/main/docs/middle-ground.md) · [Raw evidence and replay](https://github.com/clickbytes/HARMONY/tree/main/research/experiments) · [Lab coordination](https://github.com/clickbytes/clickbytes/blob/main/physics/MIDDLE_GROUND_HANDOFF.md).

P-08–P-12: recover centre from n=∇P/|∇P|, D=I−nnᵀ, solve (ΣD)C=ΣDX; require diverse normals. For ellipsoids q=f((X−C)ᵀA(X−C)), SPD A, tr A=3, solve D(AX+b)=0, C=−A⁻¹b. Noiseless rank 7/8 one plane, 8/8 two planes in test family. At 30° tilt median centre error 62.556% R (assumed vertical) vs 0.634% R full fit, random orientation set 0.895% R; synthetic ±0.01% multiplicative readout noise, 200 positions/plane with ±0.01R offsets in each axis, not actual telescope measurements. Third plane angles ignore direction sign. P-12 threshold 1° chosen after P11, 100 fresh configurations per separation: 77/100 at 1.5R, 100/100 at 1.75R, 0/100 at R. Non-rejection ≠ uniqueness, rejection ≠ source count. N-07 variable-density TOV twins u=0.36,0.237985 match q at 0.5R and 0.8R below 3e-13, max over 1,001 points≈3.87e-5; absolute central pressure with known R discriminates better. Local full rank does not rule out global alternatives. Next: preregister new blind sets, multiple geometries/noise/partial observability, singular values and profile likelihood, independent validation plane and uncertainty intervals. Compare explicit alternative models and record false positives/negatives. [Mathematics](../../docs/MATHEMATICS.md). Priority 10/10.

## Integration gate

Preserve original findings, nulls and evidence lineage. Imported IDs refer to the dated handoff, not this repo's registry. Native tests/build, allocation of IDs and fresh frozen protocol are pending; do not promote or change existing status until those gates and review pass. No code, generated registers, pins, or release versions changed by this intake.

## Identifiability under a change of measurement

15 December 2026 · External exploratory follow-up · [Physical property inheritance and emergence](https://github.com/clickbytes/HARMONY/tree/b26041f075ef99eaebfa29c7800c3da161c0b605/research/experiments/R-PROPERTY-INHERITANCE). The linked HARMONY archive contains the cited paths, assumptions, proofs, numerical controls and negative results.

Fix the forward model, apparatus, latent alternatives and metric before fitting. For a bounded real target at one retained record, half its range is the least possible worst absolute error if all real estimates are allowed. A colliding pair only supplies a lower bound unless the full support is known.

Test two controls from the archive.

1. For the four-body fixture S = 306, F = W² belongs to {0,576}. A midpoint predictor incurs 288 and predicts an impossible configuration. A predictor restricted to the support incurs 576 in the worst case. The signed third-line projection separates the alternatives.
2. In radio/spectral.md the response at displacement d has form C_d + X_d cos δ + Y_d sin δ for a constant phase. At the centre Y vanishes. At +10 cm, phases ±π/2 give 2.495238 and 1.630443 ps. The two-point ambiguity alone imposes a 0.432397 ps lower bound. Frequency-dependent phase defeats the same pair of measurements.

Compare singular values, noise amplification, wrong-family refusals and discrimination on a held-out position. No empirical instrument accuracy follows.

**Evidence status.** Imported reference only. Reproduction in the source package does not confer native validation, independent peer review or release status. No accepted claim, version or runtime behaviour changes.
