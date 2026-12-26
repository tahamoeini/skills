# Release preparation

## Proposed collection version
**Candidate:** v0.5.0 (beta), pending maintainer review. The current tagged baseline is v0.4.0. This candidate adds 16 packages, consolidates two Iranian capabilities into existing packages, and adds shared evaluation, localization and acceptance infrastructure. Existing IDs and installation format remain stable.

The collection source does not currently have a global version field; package versions are stored in skill frontmatter. Do not treat this proposal as a tag or published release.

## Readiness checklist
- [x] Inventory and baseline captured.
- [x] All 34 mission capabilities traced.
- [x] Existing package IDs retained; no package removed or renamed.
- [x] New packages contain designed positive and boundary cases.
- [x] Generated catalog, registry, manifest, checksums and evaluation corpus regenerated.
- [x] No new Python dependencies introduced.
- [ ] Full local unit and smoke suites pass on the latest orchestrator follow-up (the earlier 45 unit tests and 4 smoke checks predate the latest package update).
- [ ] Cross-platform CI matrix and dependency audit pass for this exact revision.
- [ ] Full-history Gitleaks scan is reviewed for this candidate.
- [ ] Fresh archives are built and CRC/hash checked for the latest orchestrator follow-up.
- [ ] Persian-language documentation receives independent native-speaker review.
- [ ] Maintainer reviews changes and authorizes release.

## Release actions still needed
Run the exact commands and security jobs in docs/RELEASES.md from the reviewed commit. Record environment, counts, failures and limitations in a versioned release report. Review the generated catalog and every archive. Only after maintainer approval, update the release version/changelog, tag the reviewed commit and publish. No tag or release was created by this mission.
