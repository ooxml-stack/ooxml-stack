# OOXML Stack

The public storefront for OOXML Stack: documentation, compatibility contracts,
release notes, installation guidance, and the public workspace policy for Office
document tooling used by agents.

The current public client is `ooxml-client 0.1.61` and the documented runtime is
`ooxml-operation-engine 0.1.58`. Supported operations and compatibility claims
are tied to those identities and their measured evidence, not inferred from a
format name or client version alone.

The product workflow is a controlled single-file loop across DOCX, PPTX, and
XLSX:

1. Discover the operation contract with `ooxml_man`. Use
   `ooxml_man(topics=[...], format=...)` to batch operation-manual lookup.
2. Read structure and explicit targets with `ooxml_inspect`, `ooxml_locate`, and
   `ooxml_view`.
3. Apply one operation or one atomic multi-operation `plan` through
   `ooxml_apply`. A plan can start with a `*.create` operation and use `$id`
   aliases in later steps. Common batch edits include `table.set_cells`,
   `slide.set_texts`, and DOCX `text.set_paragraphs`.
4. Validate with `ooxml_validate`, inspect `delivery_evidence.verdict`, and use
   `ooxml_diff` once to check non-target preservation.
5. Render selected pages when visual evidence matters.

The Core MCP interface exposes eight tools: `ooxml_man`, `ooxml_inspect`,
`ooxml_locate`, `ooxml_view`, `ooxml_apply`, `ooxml_validate`, `ooxml_diff`,
and `ooxml_render`. The operation catalogue separates normal `primary`
capabilities from lower-level `escape_hatch` operations. Escape hatches appear
only when explicitly requested.

Compact reads provide a PPTX slide spatial skeleton, paginated Markdown sheet
views for XLSX, and block-paginated text for DOCX. `ooxml_validate(level="semantic")`
returns read-only `layout_geometry_facts` for supported layout checks.

XLSX apply defaults to `recalculate="affected"`, with `"all"` and `"none"`
available explicitly. Recalculation uses `python_xlsx_eval` over its 300+
function calculator scope, a dependency DAG, and recursive `defined_names`
resolution. It preserves formula text and writes evaluated caches, but it is
not native Excel calculation and unsupported formulas remain unresolved.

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

## Measured evidence

The current public evidence has explicit limits:

- **Structural validation:** 23 DOCX, 24 PPTX, and 63 XLSX rules under the
  declared structural rule set.
- **Paired single-file benchmark:** 6/6 tasks passed in the MCP arm for
  creation and real-file editing across DOCX, XLSX, and PPTX. All six outputs
  passed structural validation with zero findings. This is not the full 100-case
  scenario suite.
- **Native Office open/save/reopen:** 6/6 artifacts passed on Word 16.115.3,
  Excel 16.115.2, and PowerPoint 16.115.3 with zero repair dialogs, crashes, or
  timeouts. All six Office-saved outputs passed structural validation with zero
  findings.
- **Strict Excel save comparison:** the two Excel 16.115 native-save samples
  passed with `content_loss=[]`.
- **Word/PowerPoint strict package preservation:** not claimed. The native
  open/save/reopen result and strict package preservation are separate measures.

See [capability claims](docs/CAPABILITY-CLAIMS.md) and the
[compatibility contract](docs/COMPATIBILITY-CONTRACT.md) before quoting these
results or extending them to new formats, applications, or document sets.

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
