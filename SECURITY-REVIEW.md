# Security Review

## Summary

- Repository review completed on 2026-12-26.
- The previous MySQL credential must be considered compromised and revoked or
  rotated because it was exposed on GitHub.
- The current Git history reviewed does not contain a populated database
  password or another real secret.
- The local `.env` file is ignored and must not be committed.

## Findings

| Severity | Location | Finding | Status |
|---|---|---|---|
| HIGH | `.env` | A populated local database password could be the credential previously exposed on GitHub. | Requires credential rotation outside the repository |
| MEDIUM | `.gitignore` | Environment variants such as `.env.local` were not ignored. | Fixed |

## Remediation

The repository configuration now ignores `.env` and environment-specific
`.env.*` variants while retaining `.env.example` as an explicitly allowed
template.

Before deployment or pushing the repository:

1. Rotate or revoke the MySQL password that was exposed.
2. Update the local `.env` with the new credential.
3. Confirm no remote is added that retains the old exposed history.
4. Use a secret-scanning service or GitHub push protection for final verification.
