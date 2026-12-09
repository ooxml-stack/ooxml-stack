# Documentation

## Product and evidence contracts

- [Architecture](ARCHITECTURE.md): product surfaces, repository owners, and
  execution boundaries.
- [Public clients and runtime distribution](PUBLIC-CLIENT-BOUNDARY.md): intended
  open-source boundary, source exposure, and delivery sequence.
- [Capability claims](CAPABILITY-CLAIMS.md): how to describe reading, editing,
  preservation, and audit evidence.
- [Compatibility contract](COMPATIBILITY-CONTRACT.md): the DOCX/PPTX/XLSX
  supported-valid-file contract, measured evidence, and its limits.
- [Public content policy](../VISIBILITY.md): publication, provenance, and licenses.

## Maintainer entry points

- [Maintainer guide](MAINTAINING.md): public verification commands and scope.
- [Developer worktrees](DEVELOPER-WORKTREES.md): workspace initialization and
  the platform-owned recorded checkout command.
- [Shared workspace rules](WORKSPACE-AGENTS.md): rules installed at workspace
  root.
- [Artifact storage](ARTIFACT-STORAGE.md): current placement and recovery rules.
- [Evidence redaction](EVIDENCE-REDACTION.md): credential and path handling for
  evidence exports.
- [Evidence artifact store](EVIDENCE-ARTIFACT-STORE.md): deduplication within an
  external evidence store.
- [Artifact archive index](ARTIFACT-ARCHIVE-INDEX.json): provenance of previously
  tracked artifacts, not a new verification run.

## Release landing pages

- [Installation](../release/public/INSTALL.md)
- [Release notes](../release/public/RELEASE-NOTES.md)
- [Runtime boundary](../release/public/RUNTIME-BOUNDARY.md)
- [Third-party notices](../release/public/THIRD-PARTY-NOTICES.md)

## Historical records

These records keep their original paths for citations and replay. Counts,
commands, and conclusions describe their recorded revisions and environments.
Use the current storage and public-content rules when handling their artifacts.

| Record | Recorded scope |
| --- | --- |
| [Mutation coverage closeout](P97-PHASE-CLOSEOUT-NEXT-STEPS.md) | Selected compliance-rule mutation evidence |
| [Additional mutation coverage](P98-PHASE-CLOSEOUT.md) | Further rule families, coverage budget, and native-check limitations |
| [Public-release hygiene review](P99-PHASE-CLOSEOUT.md) | Historical current-tree and history audit; an export proposal, not current publication clearance |
| [Local integration, 2026-09-26](LOCAL-INTEGRATION-20260926.md) | Mutation-fixture and budget verification |
| [Release profiles](../release-profiles/) | Historical verification inputs with retained identities |

Historical package paths may refer to files now held externally or in the
private platform. The P97/P98 mutation commands and fixture paths are original
recorded identifiers; they are not replayable from the current public storefront
or guaranteed to have a same-path equivalent in the platform monorepo. Their
absence from a clone is not a passing result. See
[artifact storage](ARTIFACT-STORAGE.md) for recovery before attempting a replay.
