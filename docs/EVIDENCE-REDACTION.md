# Evidence and log redaction policy

Committed evidence, reports and logs must not carry credentials, personal data or
content copied out of a user's document. `scripts/check_evidence_redaction.py`
enforces the first rule and measures the third.

## Never commit

| Class | Examples | What to write instead |
| --- | --- | --- |
| Credentials | GitHub tokens (`ghp_…`, `github_pat_…`), `x-access-token:` headers, `-----BEGIN … PRIVATE KEY-----` blocks, AWS access key ids | an environment placeholder such as `${{ secrets.OOXML_STACK_TOKEN }}` |
| Personal data | names, e-mail addresses, machine hostnames in receipts | the role, not the person (`the release operator`) |
| Document content | text, cells or images lifted from a customer document | a size or hash, or a synthetic fixture the repository owns |
| Absolute home paths | a macOS or Linux user home path containing a real account name | a workspace-relative path, `${WORKSPACE}/…`, or `${TMPDIR}` |

## Enforcement

```bash
python3 scripts/check_evidence_redaction.py
```

- **Hard failure** on the credential patterns above. A match means removing the
  value *and rotating it*: the commit history still contains it.
- **Hard failure** on absolute home paths in committed evidence. Replace them
  with `${WORKSPACE}`, `${TMPDIR}`, or another documented placeholder.

## Current state

The gate scans the tracked public evidence surfaces on every pull request and
push. New and existing matches must be sanitized before the branch can pass.

## Where evidence belongs

Generated evidence lives outside the source checkout (see `docs/ARTIFACT-STORAGE.md`
where present, and the workspace rules). A path inside the repository is a
decision that has to be justified in the pull request; `reports/runs/<id>/` style
trees are normally ignored rather than committed.
