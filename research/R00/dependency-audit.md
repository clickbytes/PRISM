# R00 direct dependency audit

Snapshot on 2026-12-11 at PRISM commit c8c46da4d075c7f95a8a1a32891aa7924c93e5cb. All 14 direct paths in the lock were present as mode 160000 in the parent tree. For each row the locked SHA, parent gitlink and initialized checkout HEAD agreed. Every lock URL matched the corresponding URL in .gitmodules. All direct checkouts were already initialized. Scope ends at each direct gitlink.

| Checkout | Locked and verified commit | Root license evidence |
| --- | --- | --- |
| submodules/FRACTALS | 609adf5b286ded622f355f9f67ca3a590a3a39c6 | unknown |
| submodules/SEED | 69425004d1baec92c87928e0598b3451e6bcff36 | LICENSE and REUSE.toml |
| submodules/SEED-G | c0584e7f0e127f667127c2bdbb1712d8582d86e6 | LICENSE and REUSE.toml |
| submodules/MATTER | 4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7 | LICENSE and REUSE.toml |
| submodules/BABE | c7fbd185ea1dc4324cb06d5c03e0fba32f8f488a | LICENSE and REUSE.toml |
| submodules/NICEIL | 9c36a171e9bdcb4d3d167e66fa99bc1882358a37 | LICENSE and REUSE.toml |
| submodules/TRUTH | fd136de73c56f5c652c0d8c9f3189bf4a91003b5 | unknown |
| submodules/Objectivity | c9946cb371c8ea8a7d79e251bcbbe72737149b00 | LICENSE and REUSE.toml |
| submodules/time-matters | d5a13735bbb0a6959e480645c4eba931214e0908 | LICENSE and REUSE.toml |
| submodules/mass-confusion | 02534cb51fda9150e8c7dae99a30a82f09aadac7 | LICENSE and REUSE.toml |
| submodules/DESSERT | 531ad8e064572b3763bff2b9efa262b9f31e762a | unknown |
| submodules/AVED | d17643a4955079bcaeb43b0497193840912726e8 | LICENSE and REUSE.toml |
| submodules/ASAP | 6d6c13436f10b9c886d2e9b2012d045adb5c9be1 | unknown |
| submodules/research-boilerplate | 6a4b5c47813bae2562486289996d2f348b4a77fe | LICENSE and REUSE.toml |

Exact upstream URLs and intended uses are recorded in [the lock](../../submodules.lock.json). To repeat the comparison, enumerate the parent tree with git ls-tree -r HEAD submodules, then compare each locked sha to git rev-parse HEAD:<path> and git -C <path> rev-parse HEAD. Read each configured URL with git config -f .gitmodules --get submodule.<path>.url. Root license evidence records presence only. For components used in this wave the file-level review follows.

## R00 and R01 inputs

The boilerplate's LICENSE and REUSE.toml apply CC0-1.0 to its own files. REUSE.toml distinguishes third-party material. This finding applies to the upstream tools and templates. PRISM's choice of license for its own material remains open. FRACTALS supplies a pinned hypothesis reference. Its tracked tree contains no root license file and a case-insensitive search for licen or SPDX in its tracked files found process instructions only. Its reuse terms remain unknown. No source incorporation from FRACTALS is required to cite that pin.

## Migration inputs and checks

The pinned boilerplate declares Python >=3.10, zero runtime dependencies, and optional pytest for development. The inspected host runs Python 3.14.7. Its build.py validates records with tools/check.py, renders through tools/generate.py and checks generated content. research.py provides record operations through tools/cli.py and tools/records.py. templates/ contains the six record kinds. tools/hooks/pre-commit executes build.py --check. build.py --test runs unittest discovery, tools/release.py --self-test and init.py --self-test as separate processes. The last self-test explicitly skips a renamed project, so record the actual suites exercised during acceptance.

Do the migration in isolation. init.py --name edits version/project metadata, strips marked examples and walks Markdown/BibTeX below its root. Keep direct submodules outside that initialization step. Select tool and template files explicitly. The upstream claim, decision, iteration, question, source, task, example analysis, generated reports and changelog belong to the template project. Generated README and question index need PRISM inputs that preserve the bootstrap content and question history. Inspect the generated corpus against those inputs. The findings.py output contract and its dedicated test are present in the pin.

This source inspection establishes availability only. Acceptance still requires the reviewer and coordinator to independently exercise a PRISM source record through generation, rejection of a malformed record, the pre-commit gate and pre-release suites in a clean checkout. FAFO has no pin in the lock and contributes no tool to this inventory.
