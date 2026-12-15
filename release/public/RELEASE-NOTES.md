# Release notes

## Client 0.1.69 and operation engine 0.1.72

This documentation set describes `ooxml-client 0.1.69` with
`ooxml-operation-engine 0.1.72`.

### Capability changes

- Core MCP remains the eight-tool agent interface. The operation catalogue
  separates normal `primary` operations from lower-level `escape_hatch`
  operations.
- Advanced native primitives added to the operation catalogue and verified with
  real Microsoft Office 16.115.3 open/save/reopen (4/4 zero repair dialogs,
  zero post-save structural findings):
  - PPTX motion and custom vector primitives: `animation.add` (supporting
    `on_click` numeric delays and `after_previous`/`with_previous` sequencing),
    `slide.set_transition` (auto-advance timing and native `.wav` audio
    embedding), and fixed-domain `shape.add_freeform` (`moveTo`/`lineTo`/
    `cubicBezTo`/`arcTo`/`close`).
  - XLSX native Excel 365 dynamic-array `FILTER(...)` spill (`cell.set_formula`
    with `dynamic_array=true`): `xl/metadata.xml` (`XLDAPR` / `xda:dynamicArrayProperties`),
    spill cache writeback, blocker `#SPILL!` single-cell collapse with `#VALUE!`
    legacy fallback, and metadata/spill structural validation.
  - DOCX font embedding (`font.embed`) backed by a shared pure-Python SFNT/ODTTF
    module in `ooxml-core`: `OS/2 fsType` rights enforcement, `cmap` glyph
    coverage checks, ECMA-376 ODTTF GUID XOR obfuscation/verification,
    `fontTable.xml`, and `embedTrueTypeFonts`.
- Multi-file workspace surface expanded to six tools (`ooxml_workspace_index`,
  `ooxml_workspace_search`, `ooxml_workspace_audit`, `ooxml_workspace_sync`,
  `ooxml_workspace_batch`, and `ooxml_workspace_assemble_deck`) with matching
  CLI `ooxml workspace assemble` for lossless multi-source PPTX deck assembly
  preserving slide masters, media, charts, and theme relationships.
- Heavy enterprise primitives added to the operation catalogue and documented in
  the bundled skill:
  - XLSX native pivot tables (`pivot.create`) and pivot/table slicers
    (`slicer.add`, `table_slicer.add`).
  - PPTX Office 2016+ ChartEx modern charts (`shape.add_chartex`: Treemap,
    Sunburst, Waterfall, Funnel) with leaf-first hierarchical dimensions and
    explicit chart naming.
  - DOCX enterprise document primitives: native chart creation (`chart.add`),
    section watermarks (`section.set_watermark`), and table of contents
    insertion (`document.add_toc`).
- Apply payload budgeting bounds repeated nested results and large XLSX cell
  arrays while preserving error details and `delivery_evidence.verdict`.
  Large `ooxml_locate` responses automatically deduplicate repeated
  `capabilities` via `operation_sets`.
- Multi-file workspace access includes a dedicated `ooxml mcp-workspace`
  launcher, `ooxml probe --profile workspace`, and workspace-aware agent
  registration while preserving the core `ooxml` MCP entry.
- Workspace indexing and search default to verified content hashes. Explicit
  `--fast` / `--no-verify-hash` mode may reuse a matching size and modification
  time cache entry, but reports `hash_verified=false` and
  `hash_source="stat_cache"` rather than claiming byte verification.
- Workspace responses expose runtime/build identity consistently for index,
  search, audit, sync, and batch operations. Excel error handling uses one
  canonical set across audit and sync source guards.
- DOCX rendering applies multi-script font fallback and a bundled Noto Emoji
  asset in an isolated render environment. Sealed CJK and emoji fixtures render
  without blank glyphs while the explicit-Arial trap still reports a missing
  emoji glyph instead of silently substituting it.
- Multi-file workspace capabilities are exposed through a physically separate
  five-tool workspace MCP server (`mcp_workspace_server`) and CLI subcommands
  (`ooxml workspace index|search|audit`, `ooxml sync check|apply`,
  `ooxml batch fill`) without altering the core or workflow MCP profiles:
  - Out-of-tree content-hash incremental workspace indexing and cross-document
    search (text, object kind, and XLSX `defined_names`) returning addressable
    targets.
  - Fleet workspace audit summarizing structural validity, layout geometry
    facts, XLSX formula cache health, and stale cross-document bindings.
  - Declarative cross-document binding and deterministic sync (`.ooxml-bind.json`)
    from XLSX ranges into DOCX/PPTX tables, charts, and text slots compiled to
    atomic single-file plans with lineage receipts and staleness checks.
  - Batch template filling (`ooxml batch fill`) from one read-only DOCX/PPTX
    template and an XLSX/JSON dataset with staging commits, residual placeholder
    checks, layout checks, and `batch-manifest.json`.
- `ooxml_man(topics=[...], format=...)` returns up to 20 operation manuals in
  one call. The client exposes the same flow as
  `ooxml man --topics op1,op2 --format ...`.
- Compact reads provide a PPTX slide spatial skeleton, XLSX paginated Markdown
  sheet views, and DOCX block-paginated text; large batch views deduplicate
  repeated `allowed_operations` via `operation_sets`.
- `ooxml_apply` accepts an atomic multi-operation plan. A `*.create` operation
  can be followed by `$id`-aliased operations in the same call (including
  nested parameter targets such as PPTX connector endpoints and slide jumps).
- Primary batch operations include `table.set_cells`, `slide.set_texts`,
  DOCX `text.set_paragraphs`, DOCX `tracked.update_text` / `math.equation.create`
  / `math.equation.replace` / `sdt.create`, and XLSX `chart.datalabels.set_style`
  / `alternate_content.fallback.text.set`.
- XLSX apply supports `recalculate="affected" | "all" | "none"`. Affected-cell
  recalculation uses `python_xlsx_eval`, a dependency DAG, and recursive
  `defined_names` resolution. It preserves formula text and writes evaluated
  caches; unsupported formulas remain unresolved and native Excel calculation is
  not implied.
- Apply responses expose `delivery_evidence.verdict` as `deliverable`,
  `inspection_only`, or `blocked`. Semantic validation exposes read-only
  `layout_geometry_facts` for supported layout checks.

### Upgrade verification

After installing or switching runtimes, verify the installed identities and one
batched manual lookup:

```sh
ooxml --version
ooxml status
ooxml man --topics text.set_container,table.set_cells --format docx
```

The first command reports the client version. The second reports activation and
the serving runtime identity. The third confirms that the selected runtime
supports batched operation-manual lookup.

### Measured evidence boundary

- The six paired single-file benchmark tasks passed 6/6 in the MCP arm for
  DOCX, XLSX, and PPTX creation and real-file editing. All six outputs passed
  structural validation with zero findings. This is not the full 100-case
  scenario suite.
- A six-artifact native Office run on Word 16.115.3, Excel 16.115.2, and
  PowerPoint 16.115.3 completed 6/6 open, save, and reopen operations with zero
  repair dialogs, crashes, or timeouts. All six Office-saved outputs passed
  structural validation with zero findings and passed bounded Office 16.115
  package preservation with `content_loss=[]`.
- Three paired multi-file benchmark scenarios (workspace index/search/audit,
  cross-document XLSX-to-PPTX/DOCX sync, and 10-document batch mail-merge)
  passed 3/3 with zero source mutations and zero structural validation findings.

Structural validation, benchmark success, native open/save/reopen, and strict
package preservation are separate evidence levels. The results do not establish
universal Office compatibility, visual parity, or arbitrary-document support.
See [capability claims](../../docs/CAPABILITY-CLAIMS.md) and the
[compatibility contract](../../docs/COMPATIBILITY-CONTRACT.md) for the complete
claim rules.

## Artifact properties

The page-visible artifact is a Developer ID signed, notarized, and stapled installer-container DMG. It contains the standalone payload ZIP and a checksum-verifying Install.command. The ZIP is an online-notarized automation artifact and is not stapled.

The page and automation use immutable versioned artifact URLs. The latest alias is updated only after the versioned artifact, checksum, manifest, and page metadata have passed verification.

The package contains no Python source, compiled Python bytecode, wheel, sdist, source map, staging license, bearer token, private download URL, or signing private key.
