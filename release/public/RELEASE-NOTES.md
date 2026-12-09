# Release notes

## Client 0.1.61 and operation engine 0.1.58

This documentation set describes `ooxml-client 0.1.61` with
`ooxml-operation-engine 0.1.58`.

### Capability changes

- Core MCP remains the eight-tool agent interface. The operation catalogue
  separates normal `primary` operations from lower-level `escape_hatch`
  operations.
- `ooxml_man(topics=[...], format=...)` returns up to 20 operation manuals in
  one call. The client exposes the same flow as
  `ooxml man --topics op1,op2 --format ...`.
- Compact reads provide a PPTX slide spatial skeleton, XLSX paginated Markdown
  sheet views, and DOCX block-paginated text.
- `ooxml_apply` accepts an atomic multi-operation plan. A `*.create` operation
  can be followed by `$id`-aliased operations in the same call.
- Primary batch operations include `table.set_cells`, `slide.set_texts`, and
  DOCX `text.set_paragraphs`.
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
  structural validation with zero findings.
- The two Excel 16.115 native-save samples passed strict preservation with
  `content_loss=[]`. Strict package preservation is not claimed for the measured
  Word and PowerPoint saves.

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
