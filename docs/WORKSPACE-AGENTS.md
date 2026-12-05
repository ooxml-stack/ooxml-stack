# Workspace Directory Layout

This directory contains the four canonical OOXML repositories and shared local
artifacts. Follow each repository's own `AGENTS.md` for coding and Git rules.

- `ooxml-platform` is the private monorepo for runtime, format libraries,
  service code, internal release operations, and shared engineering tooling.
- `ooxml-native-corpus` is the private source-document corpus and baseline
  repository.
- `ooxml-client` is the public MIT-licensed client and bundled skill repository.
- `ooxml-stack` is the public storefront, documentation, and release-landing
  repository.

Keep canonical repositories at the workspace root.

- Put developer worktrees under `.worktrees/<task>/<repository>` using
  `ooxml-platform/scripts/dev_worktree.py` from the private platform repository.
- Put experiment outputs and delivery evidence under `.delivery-evidence/<task>`
  (shared artifacts under `.delivery-evidence/artifacts/<repository>/`,
  overridable via `OOXML_ARTIFACT_ROOT`). Never write generated evidence inside a
  source checkout, even if Git-ignored.
- Do not create ad-hoc task directories or stray task markdown at the workspace
  root.

## Cleanup & Retirement

- Before deleting a directory or worktree, check for active processes
  (`lsof`/`pgrep`), uncommitted changes, and unpushed commits.
- Delete rebuildable artifacts, logs, caches, `node_modules/`, `.venv/`, Go
  module caches, and already-merged/pushed worktrees directly. Do not re-archive
  disposable files locally.
- Remove registered worktrees with `git worktree remove` (never `--force` past
  local changes). On macOS, if read-only Go caches or xattrs cause `EPERM`, run
  `chmod -R u+w` before `rm -rf`.
- Only retain a lightweight patch/diff (or push a branch) when discarding
  genuinely unpushed, unmerged code you still might need; otherwise delete
  cleanly.
- Keep durable evidence (receipts, manifests, run results) for active tasks under
  `.delivery-evidence/<task>`; delete temporary process notes once a task
  retires.

## Verification & Reporting

- Report the tested commit, environment, scope, and evidence paths accurately.
- Local or LAN runs do not establish that GitHub Actions passed.
- Keep engineering/framework acceptance distinct from model business success.
- Model API runs require explicit user authorization and budget; offline cleanup
  or analysis never authorizes model execution.
