# Security Policy

## Reporting a vulnerability

Please **do not** open a public issue for security issues. Instead, report via
GitHub's private security advisory:
https://github.com/huzjie/reviewgate/security/advisories/new

We aim to acknowledge within 48 hours and triage within 7 days.

## Supported versions

| Version | Supported |
|---|---|
| 0.1.x   | ✅ |

## Notes

`reviewgate` detects hardcoded secrets in reviewed code; it never stores the
secrets it finds beyond the in-memory finding message/snippet. Be mindful that
review reports may contain snippets of source — avoid committing reports with
sensitive content to public repos.
