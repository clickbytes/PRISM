# PRISM — Physical Relations, Invariants & Scale Mapping

**Research programme, not an established theory.** Initialization 2026-12-11. No validated discoveries.

PRISM asks which physical parameter combinations are independently measurable across scales, which are exactly equivalent descriptions, and which remain hidden by limited experiments. FRACTALS supplies scale-flow hypotheses; PRISM measures information and designs discriminating tests; SEED asks whether fewer mechanisms explain the data. PRISM does not replace domain solvers or infer a fundamental dimension from a matrix rank.

```mermaid
flowchart TD
 S[SEED / FOUNDATION] --> G[SEED-G: dependencies]
 F[FRACTALS] --> J[PRISM: sensitivity and information]
 G --> J
 M[MATTER / BABE / NICEIL] --> J
 O[Objectivity / Time Matters] --> J
 J --> N[Exact equivalences vs blind directions]
 N --> E[Experimental design]
 E --> T[TRUTH / ASAP: independent tests]
 T --> G
```

## Start here

- [Hypothesis](HYPOTHESIS.md) — competing explanations and falsifiers.
- [Research protocol](docs/RESEARCH_PROTOCOL.md) — execution, statistics and reporting.
- [Mathematics](docs/MATHEMATICS.md) — quotient, Jacobian, Fisher, nuisance and scale flow.
- [Roadmap](ROADMAP.md) — R00–R11 and acceptance criteria.
- [Laboratory assignments](graphs/LAB_PLAN.md) and [packet register](graphs/lab-plan.json).
- [Mutation graph](graphs/graph.json) and [graph guide](graphs/README.md) — D6 campaign.
- [Dependency contracts](docs/SUBMODULES.md) and [lock](submodules.lock.json).
- [R01 preregistration](research/R01-qcd/PROTOCOL.md) — first executable research specification.
- [Literature](docs/LITERATURE.md), [agent rules](AGENTS.md), [status](STATUS.md).

Clone without recursive traversal; initialize only needed direct dependencies:
```sh
git clone https://github.com/clickbytes/PRISM.git
cd PRISM
git submodule update --init submodules/FRACTALS submodules/SEED-G
git submodule status
```
Do not fetch nested submodules automatically. The [record workflow](workflow/README.md) builds the [current report](workflow/REPORT.md) from PRISM inputs using the pinned research-boilerplate. [Status](STATUS.md) records accepted stages and outstanding physical inputs.

## Cross-programme research checkpoint

[Material Time — current research handoff](docs/material-time.md): scoped findings, limitations, local next steps and upstream revision.
