# Contributing

Contributions improve public documentation, release landing pages, and the
retained public tools. Use the [architecture](docs/ARCHITECTURE.md) to identify
the owning repository and the [maintainer guide](docs/MAINTAINING.md) for this
repository's entry points.

## Issues and examples

Describe the expected and observed behavior, component version, document format,
and a minimal reproduction. Use a synthetic or redistributable example. Avoid
customer documents, credentials, local host details, and raw private logs. A
private component's failure can be described here without copying its source or
granting access to it.

## Changes

Write public documentation, issue templates, and contributor-facing instructions
in English. Preserve executable examples and identifiers when translating.

- Keep one logical change per commit and preserve existing callers of retained
  public scripts and workflows.
- Follow [AGENTS.md](AGENTS.md) and the shared workspace rules for worktrees,
  evidence placement, and verification.
- Explain behavior changes and relevant validation. For documentation, check
  local links and consistency with current code.
- For code changes, run the applicable public tests before committing and
  pushing. The [maintainer guide](docs/MAINTAINING.md) maps the remaining suites;
  private runtime and native Office checks run in `ooxml-platform`.
- Record the tested commit, environment, and scope. A local or LAN result does
  not establish that GitHub Actions executed or that a model task succeeded.
- Keep generated evidence outside source checkouts. Preserve original failure
  outcomes and recovery information.

## Public review

Follow [the public content policy](VISIBILITY.md). Check the provenance and
license of contributed code and fixtures. Do not add secret values, private
Office files, personal machine details, or private runtime code.

Public capability statements follow [capability claims](docs/CAPABILITY-CLAIMS.md).
Historical reports, schema inventories, and test counts are not a substitute for
current, scoped product evidence. This contribution guide does not grant or
change repository or dependency licenses.

## Releases

Runtime releases and native artifacts are prepared in the private platform
repository. This repository publishes reviewed installation guidance and release
notes that point to immutable, versioned artifacts. A storefront edit does not
produce or certify a runtime release.

Release notes must name the tested runtime version and link to the corresponding
installation boundary. Tags in this repository identify documentation and
storefront revisions; they do not create runtime binaries. Every user-visible
change gets an entry in `CHANGELOG.md` under Keep a Changelog.
