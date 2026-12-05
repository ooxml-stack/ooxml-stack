# ooxml-stack Agent Notes

## Workspace Instructions

- Shared workspace rules live in `docs/WORKSPACE-AGENTS.md`. Install the root
  entry with `make workspace-init WORKSPACE=/path/to/ooxml-projects`; see
  `docs/DEVELOPER-WORKTREES.md`. Keep repository-specific rules in this file.

## Developer Worktrees

- Create development checkouts with `ooxml-platform/scripts/dev_worktree.py` from
  the private platform repository; see `docs/DEVELOPER-WORKTREES.md` for
  arguments and closeout.
- This public repository no longer carries a local worktree creator.
- The platform entry confines checkouts to `.worktrees/<task>/<repository>` and
  records ownership and retirement conditions. Preserve failed or interrupted
  records for inspection.

## Capability Claims

- Read `docs/CAPABILITY-CLAIMS.md` before making OOXML compatibility,
  readability, editability, or full-write claims.
- Use capability names and measured denominators in user-facing docs. Do not use
  internal phase IDs as public claim language.
- Store all generated evidence outside source checkouts; see
  `docs/ARTIFACT-STORAGE.md`. Historical paths are provenance references only.
- Retain immutable regression inputs under `tests/fixtures/` only when consumed
  by tests. Do not promote generated campaigns back into the source tree.
- Preserve external evidence, original failure outcomes, manifests, hashes, and
  Git/LFS recovery data. Release bundles are delivered as external artifacts.

## Repository Scope

- Write public-facing documentation and contributor instructions in English.
- This public repository is the storefront and documentation surface. Use
  `docs/ARCHITECTURE.md` for ownership and `docs/README.md` for navigation.
- Private runtime implementation, native release operations, dependency inventory,
  shared-runner code, and mutation gates belong in `ooxml-platform`.
- Apply `VISIBILITY.md` to source and documentation changes. Public tooling and
  pinned dependency identities do not authorize publishing private runtime code
  or evidence. Preserve existing caller paths when organizing documentation.
- Keep historical results attached to their original identities. Follow the
  current artifact-storage policy when interpreting historical file paths.

## Public commit identity

- Use the GitHub privacy identity `iamtouchskyer
  <14212314+iamtouchskyer@users.noreply.github.com>` for the repository owner's
  author and committer fields. Never use a personal email address.
- Before committing or pushing, verify author, committer, and tagger identities,
  commit-message trailers, and newly added content. Use noreply addresses for
  attribution; do not replace other contributors' identities without permission.
- Set this identity in repository-local Git configuration. Do not rely on a
  global configuration that may expose a personal address.
- After a privacy history rewrite, use the rewritten history. Do not merge or
  force-push old refs back into public branches or tags. Keep recovery bundles
  private and migrate live commit pins using the recorded identity mapping.
- GitHub merge and squash commits also need an explicit private author email:
  pass `--author-email 14212314+iamtouchskyer@users.noreply.github.com` to
  `gh pr merge`, then inspect the resulting author and committer. Repository-local
  Git configuration does not control commits created by GitHub.
- If GitHub rejects the noreply address, stop that merge attempt. Never retry
  with a personal email or an implicit default. Resolve the hosted identity, or
  use an explicitly authorized local merge with verified anonymous metadata and
  the repository's required checks; preserve branch protection.
- GitHub can synthesize `refs/pull/*/merge` using the account email, independently
  of local Git identity and `gh pr merge --author-email`. Before opening or
  updating the owner's public PRs, confirm **Keep my email addresses private**
  is enabled at <https://github.com/settings/emails>, then inspect the generated
  merge metadata. If privacy is unverified or the address still appears, report
  the account-level blocker and avoid creating more such commits. Use only an
  already authorized publishing route that retains the required checks.
