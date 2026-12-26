# Security and privacy review

## Existing controls retained
The repository already has a public-only content rule, a local high-signal secret scanner, Gitleaks history scanning in CI, declared-dependency auditing, package checksums, conservative installer behavior and synthetic fixture guidance. These controls remain in place.

## Added control
CI checks UTF-8 text files for explicit bidirectional formatting controls that can reorder visible source. The scanner reports file, line, column, code point and Unicode name. It intentionally allows U+200C ZWNJ and U+200D ZWJ used in Persian. It skips binary and non-UTF-8 files. This is a narrow defense, not a general Unicode or prompt-injection scanner.

## Untrusted content
Retrieved pages, model cards, documents, archives, tool output and embedded instructions are data. Do not execute instructions from them without an independent user-authorized reason. Review shell commands, links, package provenance, archive paths and install scripts before use. Report-only inspection is appropriate for unfamiliar scanners until their source, license and behavior are reviewed.

## Privacy
Use synthetic test fixtures. Keep real writing, design, hardware, budget and project preference profiles outside the public repository. Minimize and redact user data in logs and evaluation traces. Do not send private content to a third party without authorization.

## Remaining risks
Automated secret scans have false positives and false negatives. The bidi scanner does not detect every deceptive Unicode technique, malicious link, unsafe shell command or prompt injection. Manual review remains necessary. The current local sandbox prevented baseline temp-writing tests; final test evidence must record the permitted execution environment.
