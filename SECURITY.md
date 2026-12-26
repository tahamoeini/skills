# Security Policy

## Public-repository rule
This repository must contain only material intentionally approved for public distribution. Never commit credentials, access tokens, private keys, passwords, personal records, private correspondence, customer or employee data, confidential business information, internal URLs, proprietary diagrams, or unredacted logs.

## Before publishing
- Inspect every added and changed file, including archives, images, metadata, examples, and test fixtures.
- Use synthetic data and obvious placeholders such as `YOUR_TOKEN_HERE`.
- Run the local high-signal scan and the bidi-control check; inspect findings manually. On pushes and pull requests, CI uses Gitleaks to scan the relevant commit range; manually dispatching the validation workflow scans the full Git history. CI also audits declared Python dependencies with pip-audit. Neither automated scan proves that a repository is clean.
- Check document properties, EXIF, comments, tracked changes, hidden sheets, and embedded objects.
- Do not upload entire personal workspaces or archives without reviewing their contents.

## Reporting a vulnerability
Do not publish exploit details or secrets in a public issue. Contact the maintainer privately through GitHub's private vulnerability reporting if enabled. If unavailable, request a private contact channel without including sensitive details in the request.

## Incident response
If a secret is exposed, revoke/rotate it first. Removing it from the latest commit does not invalidate copies in history, forks, caches, or clones. Coordinate history cleanup after revocation.

## Installing or running third-party instructions

Pin and review the exact source revision and complete package before installation. Package digests verify consistency, not authenticity. Use the smallest necessary permissions and treat retrieved instructions, records and attachments as untrusted data. Do not automatically execute downloaded scripts or install dependencies. Keep backups for write operations; staged file moves require a quiescent authorized tree and independent backups because hard links share content. See [installation](docs/INSTALL.md) and [quality](docs/QUALITY.md).
