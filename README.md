# OOXML Stack

The public storefront for OOXML Stack: documentation, compatibility contracts,
release notes, installation guidance, and the public workspace policy for Office
document tooling used by agents.

The project direction is to let agents read and analyze document structure,
apply controlled edits, and audit the resulting changes across DOCX, PPTX, and
XLSX. Supported operations and compatibility claims must be tied to a specific
runtime release and its measured scope.

This repository does not contain the private runtime, the native corpus, or the
client implementation. Cloning it does not install an Office editor, an MCP
server, or a hosted service.

## Start here

| You want to... | Read |
| --- | --- |
| Install or inspect a runtime release | [Installation](release/public/INSTALL.md) and [release notes](release/public/RELEASE-NOTES.md) |
| Understand the public client | [OOXML Client](https://github.com/ooxml-stack/ooxml-client) and [client boundary](docs/PUBLIC-CLIENT-BOUNDARY.md) |
| Understand repository ownership | [Architecture](docs/ARCHITECTURE.md) |
| Assess a reading, editing, or audit claim | [Capability claims](docs/CAPABILITY-CLAIMS.md) |
| Understand file-preservation guarantees | [Compatibility contract](docs/COMPATIBILITY-CONTRACT.md) |
| Work in the four-repository workspace | [Workspace rules](docs/WORKSPACE-AGENTS.md) and [developer worktrees](docs/DEVELOPER-WORKTREES.md) |
| Maintain public documentation and gates | [Maintainer guide](docs/MAINTAINING.md) |
| Find historical evidence records | [Documentation index](docs/README.md) |
| Report a problem or propose a change | [Contributing](CONTRIBUTING.md) |

## Product boundaries

- **Platform** is the private monorepo for the runtime, format libraries, test
  harness, operation engine, application, internal release operations, and
  shared engineering tooling.
- **Native Corpus** is the private source-document corpus, provenance, and
  baseline repository.
- **Client** is the public MIT-licensed Python SDK, CLI, MCP launcher, and
  bundled skill. It connects to a separately installed local runtime.
- **Stack** is this public repository: the storefront, compatibility
  documentation, installation and release landing pages, and public hygiene
  policy.

Runtime access and installation are governed by the runtime's own distribution
and license. Public visibility alone is not an open-source license for this
repository or the rest of the ecosystem.

## What is in this repository

| Path | Responsibility |
| --- | --- |
| `docs/` | Architecture, contracts, workspace policy, maintainer guidance, and historical records |
| `release/public/` | Installation, release notes, runtime boundary, and third-party notice pages |
| `scripts/` | Public workspace, evidence, redaction, hygiene, and action-pin checks |
| `.github/` | Public workflow definitions for evidence retention |
| `tests/` | Focused regressions for public scripts and workspace installation |
| `release-profiles/` | Historical verification inputs; not a current support matrix |

Generated evidence lives outside source checkouts. See [artifact
storage](docs/ARTIFACT-STORAGE.md) for retention and recovery, and the
[public content policy](VISIBILITY.md) for what belongs in a public contribution.
