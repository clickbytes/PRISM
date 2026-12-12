# Dependency ownership and adapter contracts

Direct gitlinks below pin snapshots; they do not imply verified APIs or scientific endorsement. Initialize non-recursively and only as required. Each adapter must read upstream AGENTS, record commit and exact source paths, expose parameters/units/scheme/scale/validity, observables and derivatives with uncertainties, covariance source IDs, and missing/error status. No direct import until license and executable benchmark checked. No cross-repo mutations by PRISM. Avoid cycles (particularly upstream FRACTALS references); no recursive clone. Update pins only in separate reviewed iterations and rerun affected benchmarks.

| Path | Repository | Pinned commit | Responsibility |
|---|---|---|---|
| submodules/FRACTALS | [FRACTALS](https://github.com/clickbytes/FRACTALS/tree/609adf5b286ded622f355f9f67ca3a590a3a39c6) | `609adf5b286d` | Scale flows, QCD-001/002 hypotheses and 8D+F; reproduce rather than inherit claims |
| submodules/SEED | [SEED](https://github.com/clickbytes/SEED/tree/69425004d1baec92c87928e0598b3451e6bcff36) | `69425004d1ba` | UV parameters, FOUNDATION conditions, parameter-reduction candidates |
| submodules/SEED-G | [SEED-G](https://github.com/clickbytes/SEED-G/tree/c0584e7f0e127f667127c2bdbb1712d8582d86e6) | `c0584e7f0e12` | Typed dependency graph and formula provenance |
| submodules/MATTER | [MATTER](https://github.com/clickbytes/MATTER/tree/4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7) | `4c7fbd0b5ddc` | Relational state and coarse-graining contracts |
| submodules/BABE | [BABE](https://github.com/clickbytes/BABE/tree/c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a) | `c7fbd185ea1d` | 8D+F domains and effective matter evolution |
| submodules/NICEIL | [NICEIL](https://github.com/clickbytes/NICEIL/tree/9c36a171e9bdcb4d3d167e66fa99bc1882358a37) | `9c36a171e9bd` | Nuclear binding, isotope and electronic response |
| submodules/TRUTH | [TRUTH](https://github.com/clickbytes/TRUTH/tree/fd136de73c56f5c652c0d8c9f3189bf4a91003b5) | `fd136de73c56` | Observation operators, instrumental bias and falsification |
| submodules/Objectivity | [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/tree/c9946cb371c8ea8a7d79e251bcbbe72737149b00) | `c9946cb371c8` | Exact representation equivalences; test rather than assume |
| submodules/time-matters | [time-matters](https://github.com/clickbytes/time-matters/tree/d5a13735bbb0a6959e480645c4eba931214e0908) | `d5a13735bbb0` | Clock and phase response, relativistic controls |
| submodules/mass-confusion | [mass-confusion](https://github.com/clickbytes/mass-confusion/tree/02534cb51fda9150e8c7dae99a30a82f09aadac7) | `02534cb51fda` | Relative mass variation and recombination |
| submodules/DESSERT | [dessert](https://github.com/clickbytes/dessert/tree/531ad8e064572b3763bff2b9efa262b9f31e762a) | `531ad8e06457` | EFT thresholds, scalar sectors and RG |
| submodules/AVED | [AVED](https://github.com/clickbytes/AVED/tree/d17643a4955079bcaeb43b0497193840912726e8) | `d17643a49550` | Scalar potentials and cosmological hypotheses |
| submodules/ASAP | [ASAP](https://github.com/clickbytes/ASAP/tree/6d6c13436f10b9c886d2e9b2012d045adb5c9be1) | `6d6c13436f10` | Spectroscopy and observational cross-checks |
| submodules/research-boilerplate | [research-boilerplate](https://github.com/clickbytes/research-boilerplate/tree/6a4b5c47813bae2562486289996d2f348b4a77fe) | `6a4b5c47813b` | Pinned tools and templates required by workflow/run.py for the records profile |

FAFO is a methodological reference only: repository lookup returned not found. FOUNDATION is a SEED research direction, not a fabricated separate submodule. Optional future external tools remain references until R00 verifies compatibility. No adapter implemented yet.

The graph profile checks the local plan with no nested checkout. The r01 profile requires PRISM history through commit b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0 for the archived numerical replay.
