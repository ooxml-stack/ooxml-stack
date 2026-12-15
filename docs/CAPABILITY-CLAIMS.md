# Capability claims

Describe a capability by format, operation, supported objects, interface,
runtime version, and evidence level. A schema entry, generated class, passing
unit test, or historical release profile does not by itself establish
end-to-end support.

This page is a claim contract, not a live operation inventory. The selected
runtime's capability discovery and operation schemas define what it exposes;
version-bound validation evidence establishes what has actually been verified.

## Current public release scope

This documentation describes `ooxml-client 0.1.69` with
`ooxml-operation-engine 0.1.72`. The client and runtime version independently.
Use `ooxml --version` for the installed client and `ooxml status` for the
serving runtime identity.

The declared agent interface includes:

- The eight-tool Core MCP surface: `ooxml_man`, `ooxml_inspect`,
  `ooxml_locate`, `ooxml_view`, `ooxml_apply`, `ooxml_validate`,
  `ooxml_diff`, and `ooxml_render`.
- A primary/escape-hatch operation catalogue. Normal summaries expose
  `primary` operations; `include_escape_hatches=true` expands the lower-level
  `escape_hatch` surface when the primary catalogue cannot express the task.
- Batched manual lookup with `ooxml_man(topics=[...], format=...)`, which
  returns up to 20 operation manuals in one call. CLI callers can use
  `ooxml man --topics op1,op2 --format ...`.
- Compact reads: a PPTX slide spatial skeleton, paginated Markdown sheet views
  for XLSX, and block-paginated text for DOCX.
- One `ooxml_apply` mutation entry supporting an atomic multi-operation plan.
  A plan can include a `*.create` operation and later steps can refer to the
  created object through `$id` aliases in the same invocation.
- Batch primary operations for common high-turn edits: `table.set_cells` for
  DOCX and PPTX tables, `slide.set_texts` for explicit PPTX text frames, and
  `text.set_paragraphs` for DOCX paragraph and run replacement.
- Enterprise document primitives: XLSX native pivot tables and slicers
  (`pivot.create`, `slicer.add`, `table_slicer.add`), PPTX ChartEx modern charts
  (`shape.add_chartex` for Treemap, Sunburst, Waterfall, and Funnel), and DOCX
  native charts, section watermarks, and table of contents (`chart.add`,
  `section.set_watermark`, `document.add_toc`).
- XLSX save-time recalculation through `recalculate="affected"`, `"all"`, or
  `"none"`. The default is `affected`.
- A deterministic `delivery_evidence.verdict` on apply responses with the
  values `deliverable`, `inspection_only`, or `blocked`.
- Read-only `layout_geometry_facts` from
  `ooxml_validate(level="semantic")` for supported layout geometry checks.
- Multi-file workspace operations via the standalone `mcp_workspace_server`
  entrypoint (6 tools) and `ooxml workspace` / `ooxml sync` / `ooxml batch` CLI
  commands: incremental workspace indexing, cross-document search, fleet audit,
  declarative XLSX-to-DOCX/PPTX binding sync with lineage receipts, batch
  template filling, and lossless multi-source PPTX deck assembly
  (`ooxml_workspace_assemble_deck` / `ooxml workspace assemble`). All multi-file
  writes compile to atomic single-file operations and never mutate source files. The client also exposes
  `ooxml mcp-workspace`, `ooxml probe --profile workspace`, and separate
  workspace agent registration without changing the core eight-tool surface.
- Workspace hashing is strict by default. `--fast` / `--no-verify-hash` may
  reuse a matching size and modification time cache entry, but the response
  reports `hash_verified=false` and `hash_source="stat_cache"` rather than
  claiming current byte verification.
- DOCX render evidence may use the sandbox-only multi-script font profile and
  bundled Noto Emoji asset. This is renderer evidence, not native Word
  acceptance or a promise that every host font declaration will be ignored.

## Describe the behavior being measured

| Capability | What the evidence must distinguish |
| --- | --- |
| Preserve | Retained parts, relationships, unknown content and binary data; exact and compatible preservation reported separately |
| Detect | Recognition of an object or feature |
| Inspect | Correct properties, values, types, scope and usable object addresses |
| Mutate | Requested changes plus preservation of non-target content after save and reopen |
| Create | Valid new objects with their required package relationships and dependencies |
| Validate | Which structural, semantic, rendering, native-application, and benchmark checks ran and what they found |

Reading or preserving a feature does not establish that it can be edited or
created. Document analysis may combine structured facts, search and comparison;
business conclusions still require the caller's task-specific reasoning.

## XLSX recalculation boundary

XLSX `ooxml_apply` uses the `python_xlsx_eval` provider when recalculation is
enabled. The provider includes a 300+ function calculator scope, builds a
workbook formula dependency DAG, recalculates affected cells in topological
order, and recursively resolves `defined_names` before evaluation. Formula text
is preserved and evaluated values are written as auditable caches.

Unsupported functions or formula constructs remain in `unresolved_formulas`.
This path is compatible-engine recalculation, not native Excel calculation and
not a claim of complete Excel formula semantics. Native Excel behavior must be
measured separately.

## Delivery verdict boundary

`delivery_evidence.verdict=deliverable` means the current saved-output checks
required by the runtime passed: mutation, save, unchanged source hash, target
readback, and structural validation. `inspection_only` lists checks that did not
run. `blocked` means a required check failed.

The verdict does not prove visual fidelity, native Office compatibility, or
business-task success. Treat `blocked` as failure and do not describe
`inspection_only` as a completed edit.

## Evidence required for a claim

Record the runtime/package identity, format and input scope, operation, output
identity, checks actually executed, provider/environment where relevant, and
unsupported or unavailable cases. Derive denominators from those records.
Separate failures, skips, exclusions and missing evidence from passes.

A document audit should let a caller determine what changed, what was checked
and what remains unknown. Missing readback, an unavailable renderer or an absent
native check must not be presented as successful validation.

## Measured evidence levels

The following evidence is version-bound and bounded by its recorded inputs.

| Evidence level | Current measured statement |
| --- | --- |
| Structural validation | DOCX uses 23 rules, PPTX 24 rules, and XLSX 63 rules. This checks the declared structural rule set; it is not visual or native Office acceptance. |
| Paired single-file benchmark | With `ooxml-operation-engine 0.1.58` and `ooxml-client 0.1.61`, the six paired single-file tasks (DOCX, XLSX and PPTX creation plus real-file editing) passed 6/6 in the MCP arm. All six outputs also passed structural validation with zero findings. This is not the full 100-case scenario suite and does not establish universal document coverage. |
| Native Office open/save/reopen | In a six-artifact run on Word 16.115.3, Excel 16.115.2 and PowerPoint 16.115.3, all 6/6 cases opened, saved and reopened with zero repair dialogs, crashes or timeouts. All six Office-saved outputs passed structural validation with zero findings. |
| Excel strict save comparison | The two Excel 16.115 native-save samples pass the strict preservation classifier with `status=pass` and `content_loss=[]`. This is limited to those measured samples and the exercised content. |
| Word/PowerPoint strict save comparison | Open/save/reopen compatibility passed under the native denominator above, but strict package preservation is not claimed for Word or PowerPoint. Office-side serialization and relationship rewrites remain recorded separately rather than hidden in a compatibility pass. |

Native Office results are tied to the stated application versions, six
artifacts, and exercised operations. They do not establish universal Office
compatibility, visual parity, macro support, encrypted-file behavior, or
support for arbitrary documents.

## Compatibility scope

The [compatibility contract](COMPATIBILITY-CONTRACT.md) defines a
DOCX/PPTX/XLSX supported-valid-file contract for preservation, open/save
behavior, and claim language. A listed format does not by itself establish
renderer parity, native Excel recalculation, or full Office compatibility.

Historical counts remain attached to their original revisions. Public summaries
may cite a reviewed, version-bound result, but must not turn schema coverage,
fixture counts or historical closeouts into an unqualified support guarantee.

## Claim-writing rules

Prefer statements with an explicit scope and denominator, for example:

- "6/6 paired single-file benchmark tasks passed under the stated versions;
  this is not the full 100-case scenario suite."
- "6/6 measured Office artifacts opened, saved and reopened without repair
  dialogs on the stated Word, Excel and PowerPoint versions."
- "The two measured Excel 16.115 native-save samples passed strict preservation
  comparison."
- "XLSX recalculation uses the `python_xlsx_eval` compatible engine; native
  Excel calculation is not implied."

Do not claim "100% Office compatible", "all OOXML features complete", universal
render fidelity, or a completed native Office pass outside the recorded
denominator and application versions.
