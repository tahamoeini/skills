# Historical v0.5.0 release preparation

This is the pre-release snapshot for v0.5.0, not the current collection version or readiness checklist. See [published releases](https://github.com/tahamoeini/skills/releases) and [release process](RELEASES.md).

## Proposed collection version
**Candidate:** v0.5.0 (beta), pending maintainer review. The current tagged baseline is v0.4.0. This candidate adds 16 packages, consolidates two Iranian capabilities into existing packages, and adds shared evaluation, localization and acceptance infrastructure. Existing IDs and installation format remain stable.

The collection source does not currently have a global version field; package versions are stored in skill frontmatter. Do not treat this proposal as a tag or published release.

## Readiness checklist
- [x] Inventory and baseline captured.
- [x] All 54 skill entry points reviewed and dispositions recorded.
- [x] Standalone package resources and sibling-skill routing links reviewed and corrected.
- [x] All 34 mission capabilities traced.
- [x] Existing package IDs retained; no package removed or renamed.
- [x] New packages contain designed positive and boundary cases.
- [x] Generated catalog, registry, manifest, checksums and evaluation corpus regenerated.
- [x] No new Python dependencies introduced.
- [x] Full local unit and smoke suites pass on the latest candidate (45 unit tests and 4 smoke checks).
- [ ] Cross-platform CI matrix and dependency audit pass for this exact revision.
- [ ] Full-history Gitleaks scan is reviewed for this candidate.
- [x] Fresh archives are built and CRC/hash checked for the latest candidate (54 ZIPs, all with LICENSE; eight artifact profiles and the Persian language guide are bundled).
- [ ] Persian-language documentation receives independent native-speaker review.
- [ ] Maintainer reviews changes and authorizes release.

## Release actions still needed
Run the cross-platform CI matrix, candidate `pip-audit`, and workflow-dispatched full-history Gitleaks scan from the reviewed commit. Review current Persian wording with an independent native speaker and check representative installation and activation behavior in Codex and Claude projects. Record environment, counts, failures and limits in the versioned report. A maintainer can then review the candidate and decide whether to authorize tagging and publication. No tag or release was created.
