# PRISM record workflow

Run the following from the PRISM checkout with Git and Python 3.10 or later. The recorded development interpreter is CPython 3.14.7. The workflow uses the Python standard library.

```sh
git submodule update --init -- submodules/research-boilerplate
python workflow/run.py build
python workflow/run.py check
python workflow/run.py test
```

`build` reads the parent gitlink and lock, extracts the pinned tools into a temporary directory, validates the PRISM records and regenerates [the report](REPORT.md). `check` repeats the build and fails if the checked-in report is stale. Use it as the pre-commit gate. `test` adds the pinned validator, CLI, findings and release suites, tests rejection of a malformed PRISM source, and exercises the initializer in a separate pristine temporary checkout. The release self-test uses disposable local branches and tags. These commands produce no PRISM release.

The workflow reads the seed hypothesis and existing question files directly. The remaining record inputs are in [records](records/). Register each new record in [the ledger](records/IDS.txt) after the coordinator reserves its identifier. The record metadata uses the bootstrap draft version. The report links to the canonical record for each entry.

The code for generation and validation comes from the direct [research-boilerplate dependency](../submodules.lock.json). Its own code carries CC0-1.0 at the pinned revision. The audit identifies the tools, evidence and limits of this integration. [Dependency audit](../research/R00/dependency-audit.md)
