# OOXML macOS arm64 release

This release documents `ooxml-client 0.1.61` with
`ooxml-operation-engine 0.1.58`. The client and runtime are installed and
version independently.

This is a mixed native package with an embedded CPython runtime. It does not require a separately installed Python runtime.

Verify the DMG or ZIP with the checksum sidecar before installation. The DMG is a signed and notarized installer container: open it and run Install.command. The script verifies the embedded ZIP SHA-256 and expands the complete OOXML runtime under `$HOME/.local/ooxml` by default. The standalone ZIP contains the same runtime with its top-level OOXML directory. Keep `bin`, `lib`, and `docs` together; copying only the launchers is unsupported.

Activation requires an entitlement supplied through the public activation channel. The archive contains only the public verification key. A missing or invalid license fails closed.

## Verify the installed client and runtime

Run these checks before using an agent workflow:

```sh
ooxml --version
ooxml status
ooxml man --topics text.set_container,table.set_cells --format docx
```

`ooxml --version` reports the installed client version. `ooxml status` reports
the activation state and serving runtime identity when available. The batched
`ooxml man --topics` command fetches several operation manuals in one runtime
call; replace the example topics and format with the operation actually needed.

## Agent interface

MCP core exposes eight tools: `ooxml_man`, `ooxml_inspect`, `ooxml_locate`,
`ooxml_view`, `ooxml_apply`, `ooxml_validate`, `ooxml_diff`, and
`ooxml_render`. The workflow profile exposes ten workflow tools. Operation
discovery defaults to the `primary` catalogue; lower-level `escape_hatch`
operations are available only when explicitly requested.

Use `ooxml_apply` for a single explicit operation or an atomic plan. XLSX apply
defaults to `recalculate="affected"`; `"all"` and `"none"` are explicit choices.
The default uses the `python_xlsx_eval` compatible engine and is not native
Excel calculation. Inspect `delivery_evidence.verdict` before describing a
saved result as deliverable.

File rendering still depends on the selected external Office or LibreOffice
provider. Rendering and native Office open/save acceptance are separate checks.

Uninstall by removing the installed OOXML directory and the user activation file. Agent-owned MCP registrations must be removed through the agent application.
