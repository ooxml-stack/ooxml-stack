# Maintainer guide

This repository is the public storefront and documentation surface. Runtime,
release operations, and internal engineering tooling live in the private
`ooxml-platform` monorepo.

## Workspace and inputs

Use [developer worktrees](DEVELOPER-WORKTREES.md) for recorded task checkouts.
Keep generated outputs in the external [artifact store](ARTIFACT-STORAGE.md).
Public clones do not grant access to private sibling repositories.

The storefront owns published contracts, installation and release landing pages,
workspace policy, and public hygiene gates. It does not own runtime dependency
inventory, shared-runner implementations, native release operations, or mutation
gates.

## Verification entry points

Run project tests on the designated test host/environment. Local file, Git, and
Markdown checks suffice for documentation-only changes under the shared workspace
rules. Record the tested identity, environment, scope, and original outcomes.

| Scope | Entry point | Environment |
| --- | --- | --- |
| Public script and workspace regressions | `PYTHONPATH=. pytest` | Python 3.12 |
| Generated evidence placement | `make evidence-hygiene` | Python standard library |
| Public lint and hygiene checks | `make lint` | Python 3.12; `uvx` for formatting when changed Python files exist |
| Workspace instruction installation | `make workspace-init WORKSPACE=/path/to/ooxml-projects` | Python standard library |

The workflow files in [`.github/workflows`](../.github/workflows/) are the
execution definitions. A local command result does not establish that a remote
workflow ran. Report blocked checks separately rather than marking them passed.

Private runtime checks are owned and run from `ooxml-platform`. Do not recreate
their implementation in this public repository or infer a runtime result from a
documentation test.

## Documentation and publication

Keep the [documentation index](README.md) current. Product-facing instructions
belong in the overview and architecture; public contracts belong in their
owning documents. Historical records keep original identities and are labeled as
history, not reused as current installation or readiness instructions.

Follow the [public content policy](../VISIBILITY.md). In particular, an
untracked or ignored file, an LFS classification, or a passing path-hygiene check
is not a publication license or a complete disclosure review.

## Change handoff

Record the changed behavior or documentation scope, validation performed,
unresolved findings, evidence location, and checkout disposition. Preserve source
identities, immutable fixtures, and original run results. Changes to shared entry
points require review of downstream callers; moving a script just to reorganize
directories can break pinned consumers.
