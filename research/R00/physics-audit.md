# R00 physics source ledger

Read on 2026-12-11 for the coordinator and independent reviewer. The runnable input for Q-0001 is the [PRISM pilot protocol](../R01-qcd/PROTOCOL.md), Git blob `3ca6f9fedf67aeb563be38b9c2b1b61735e3d93c`. It attributes the construction to exploratory chat. The original conversation, a source covariance matrix and an independent physical benchmark have unknown identifiers.

## Genealogy check

The [FRACTALS pin](https://github.com/clickbytes/FRACTALS/tree/609adf5b286ded622f355f9f67ca3a590a3a39c6) describes published QCD tables as a prospective input in `docs/SCALE_BRIDGES.md`, row S0. The direct tree contains no match for the pilot labels or its distinctive constants. Reproduce the search from PRISM with the following command. An exit code of 1 means no matches. The search covers only the pinned tree and excludes nested dependencies and other revisions.

```sh
git -C submodules/FRACTALS grep -inE 'QCD-00[12]|0\.04654|0\.93299|27\.33|kaon' 609adf5b286ded622f355f9f67ca3a590a3a39c6 --
```

QCD-001/002 ancestry remains unresolved. To establish it, obtain an immutable source path, revision and distinct mapping for each label. This audit introduces no model mutation. Novelty remains unknown.

## Inputs and comparison sources

| Input and scope | Value, uncertainty and reading level | Shared evidence and limits |
|---|---|---|
| PRISM baseline at zero log offsets | Dimensionless fixed fixtures `a=0.04654`, `b=0.03046`, `k=0.93299`, `r=27.33`, read in the protocol. `1+k` determines the strong coefficient and `-k` the electromagnetic coefficient. The unit alpha row, leading pion and kaon exponents, and exponential nucleon response are model assumptions. | All four baseline rows and the kaon row share this fixture family. Their stated uncertainties are unspecified. These values apply to the toy sensitivity exercise only. |
| Agadjanov et al., two nucleon matrix elements near the physical point, lattice QCD with 2+1 flavours | Pion-nucleon sigma term 43.7 ± 3.6 MeV and strange sigma term 28.6 ± 9.3 MeV. Reading level: extract, abstract and Eqs. (30a,c). [PRL 131, 261902](https://doi.org/10.1103/PhysRevLett.131.261902) | Both come from one ensemble analysis. Dividing by a common mean nucleon mass gives the definitions of `a,b`. Numerical resemblance cannot establish the history of the chat coefficients. A paired uncertainty on both derivatives and the reference mass is required. |
| PDG 2024 with 2025 update, light quarks, strange / average light mass | 27.33 (+0.18, −0.14), dimensionless, 90% confidence level. Reading level: extract, p. 13. Light quark masses use a common renormalization convention. [PDG listing](https://pdg.lbl.gov/2025/listings/rpp2025-list-light-quarks.pdf#page=13) | Compilation of lattice determinations. The published central value equals the fixture. The asymmetric interval has its reported coverage and supplies no correlations with the sigma terms or kaon input tuning. |
| FLAG Review 2024, mass-ratio cross-check | 27.227(81), dimensionless, 2+1+1 flavours. Reading level: extract, Table 2, quark-mass section 4.1.1 in the preprint. [FLAG preprint table](https://cds.cern.ch/record/2916633/files/3f176cb1e02d418d3223c2c455fe371f.pdf#page=10) | Alternative compilation. Map the original lattice determinations, scale setting and tuning before combining any FLAG and PDG entries. Use one ratio source per scenario. |
| Borsanyi et al., neutron minus proton splitting, lattice QCD+QED | Total 1.51(16)(23), QCD 2.52(17)(24), QED −1.00(07)(14), all in MeV. Reading level: extract, Table 1, n−p row. [Science 347, 1452, Table 1](https://www.sciencemagazinedigital.org/sciencemagazine/27_march_2015?pg=78) | Three outputs of one calculation. The total and components share uncertainty. To use `k` physically requires a specified subtraction convention and consistent reference splitting. These entries do not establish the fixture value. |

Audit queries included “27.33 ms mud quark ratio PDG”, “FLAG review 2024 sigma terms nucleon quark mass ratios”, “Borsanyi neutron proton mass difference 2.52 1.00 Table 1” and “2303.08741 data correlation supplemental bootstrap”. The cited extracts establish marginal values. Availability of complete reusable joint draws or code is unverified. Licences for the underlying ensembles and reuse of supplemental files have not been established. The ledger records bibliographic facts and imports no ensemble or publication files.

## Physical handoff

Every ratio with denominator or numerator `MN=(mp+mn)/2` shares the primitive mass inputs. The splitting also consumes both masses. An alpha value used to fix the electromagnetic correction can recur as the alpha observation. Identify the pion and kaon charge states, QED subtraction, quark-mass scheme and scale, reference masses, scale-setting observations and previous kaon tuning before treating a kaon measurement as external evidence. A measured mass alone supplies no independent derivative with respect to the strange mass.

**BLOCKED for empirical uncertainties.** Obtain a matched physical-point ensemble or compatible correlated estimates for the light/strange nucleon responses, mass ratio, strong/electromagnetic decomposition, chiral corrections and calibration observables. Record correlation labels, units and transformation into the ratio basis. Propagate primitive covariance through the transformation, preserving off-diagonal terms. Until then, explicit sensitivity scenarios can test dependence on assumptions. R02 and R03 receive coordinate definitions and a synthetic derivative benchmark once validated. A physical covariance and a validated nuclear response remain outstanding.
