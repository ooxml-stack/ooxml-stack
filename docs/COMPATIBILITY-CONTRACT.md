# OOXML Compatibility Contract

This contract defines what the OOXML Stack may claim about DOCX, PPTX and XLSX
I/O compatibility. It is intentionally narrower than "100% Office compatible".

## Supported-Valid Files

A file is supported-valid when all of these are true:

- The container is a readable ZIP OPC package.
- `[Content_Types].xml` is present, well-formed, and covers package parts.
- XML parts required for open are well-formed XML.
- Internal relationships do not require missing mandatory parts.
- The file is not encrypted or password protected.
- The package format is DOCX, PPTX or XLSX, including Transitional and Strict
  OOXML where the format supports that distinction.

Files outside this set must be classified, not counted as normal compatibility
bugs. Excluded categories include encrypted CFB containers, empty files,
corrupt ZIP members, malformed XML, missing OPC content types, macro-bearing
files when a separate macro policy applies, and non-OOXML packages saved with an
OOXML extension.

## Required Guarantees

For supported-valid files, readiness claims require machine evidence for:

- Open succeeds without an uncaught exception.
- Passive open-save roundtrip produces a readable OPC package.
- Active edit-save-reopen roundtrip succeeds for opened files.
- No missing parts, relationship loss, or binary mutation is introduced.
- Exact preserve and compatible preserve are reported separately.
- Office open gates report their numerator, denominator and application versions.
  A measured native gate requires zero repair dialogs for its supported-valid
  non-macro set; a gate that did not run is not a pass.
- Macro/security prompts are detected and reported separately from repair
  dialogs; they cannot be folded into a normal pass unless desktop Office opens
  and closes the file without enabling macros.
- Schema and structural validation report zero errors for the generated release
  artifacts under their stated rule sets and levels.
- Fresh install from release tags passes smoke validation.

For XLSX, formula execution is a separate capability. Structural validity,
package preservation and `python_xlsx_eval` recalculation do not establish
native Excel formula equivalence.

## Preserve Semantics

Exact preserve means byte-level package invariants pass. Compatible preserve is a
separate metric for documented equivalence classes, such as valid synthesis of
missing content-type declarations for otherwise byte-preserved opaque parts.

Compatible preserve must never hide exact differences. Each accepted equivalence
class needs a named machine classification and a regression test. Office save
normalization, theme-font migration, printer-settings changes and relationship
rewriting must be reported as observed classifications, not silently counted as
exact preservation.

## Current Measured Evidence

The current public evidence is bounded as follows:

- The six paired single-file benchmark tasks passed 6/6 in the MCP arm and all
  six outputs passed structural validation. This is not the full 100-case
  scenario suite.
- A six-artifact native Office run on Word 16.115.3, Excel 16.115.2 and
  PowerPoint 16.115.3 completed 6/6 open, save and reopen operations with zero
  repair dialogs, crashes or timeouts. The Office-saved outputs passed
  structural validation with zero findings.
- The two Excel 16.115 native-save samples passed strict preservation comparison
  with `content_loss=[]`.
- Strict package preservation is not claimed for the Word or PowerPoint native
  saves because their recorded Office rewrites have not been admitted as a
  complete equivalence class.

These results are version- and denominator-scoped. They are not evidence for
arbitrary documents, macro or encrypted files, every OOXML feature, rendering
parity, or native formula equivalence.

## Non-Goals

This contract does not claim:

- Byte-identical ZIP container metadata after save.
- Preservation of encrypted container bytes after decrypt/process/re-encrypt.
- Digital signature validity after modifying or rewriting a package.
- Full visual/rendering parity unless a specific render gate proves it.
- Native Excel calculation equivalence merely because XLSX recalculation ran.
- Support for corrupt, malformed, mislabeled, or non-OOXML inputs.

## Public Claim Rule

Do not claim "100% Office compatible" unless every guarantee above has current
evidence and every excluded file is machine-classified. Prefer scoped language:
"6/6 open, save and reopen for the measured native artifacts," followed by exact
preserve, compatible preserve, exclusion counts, application versions and any
strict-preservation differences. When a broader corpus has not been measured,
name the six-case scope instead of implying the full 100-case scenario suite.
