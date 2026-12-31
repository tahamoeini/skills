# Corpus coverage method

Use this mode when the user asks whether a defined document collection or knowledge base has been inventoried and substantively reviewed. It reports the limits of a scoped audit; it does not establish that an open-ended repository has no missing files or topics.

## Fix the scope and snapshot

Record a stable capture ID and UTC time, the requested roots/folder IDs and drives, the account or permission context at a non-sensitive level, inclusion/exclusion rules, filters, and version policy. Record the source and meaning of every expected file count. Keep counts from different dates, folder scopes, query filters, trash policies, or version rules separate until reconciled.

Do not calculate a corpus-wide percentage from conflicting counts. For example, a reported 3,324 versus 4,713 files is an unresolved denominator until the inventories are shown to cover the same scope and snapshot under the same rules.

## Inventory folders and files

For Google Drive, use only an authorized integration that is actually available; otherwise audit a supplied export and label its limits. Consult the official [`files.list` reference](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/list) and record the request scope and relevant parameters, including `corpora`, `driveId`, shared-drive flags, `q` filters, and whether trashed files are included. Drive returns trashed files by default; when excluding them, record the `trashed=false` rule.

Follow `nextPageToken` until it is absent and record the page count. A populated token means more results remain. Record `incompleteSearch`; if true, the result set may omit files. Narrow the search scope when appropriate, rerun, and preserve both the earlier limitation and the new request details. Never treat a single page or a successful HTTP response as proof of exhaustive inventory.

Record a traversal row for every in-scope root and discovered subfolder. Do not infer that all nested folders were inspected from a total file count. Use these traversal statuses:

- `complete`: listing finished, pagination ended, and no incomplete-search or access error remains for this folder.
- `partial`: some pages/items were read but pagination, query completeness, or a required subfolder remains unresolved.
- `inaccessible`: access was attempted and denied or the folder could not be opened.
- `not_attempted`: the folder is in scope but was not traversed.
- `excluded`: intentionally outside the audit after applying a documented exclusion rule.

Keep an error/status record for inaccessible, partial, and unattempted folders. Their unseen contents are unknown, not zero.

## Separate coverage measures

Report these measures independently; each row needs a numerator, denominator, scope, snapshot, and status:

| Measure | What it answers | Denominator rule |
|---|---|---|
| Folder traversal | Were the in-scope folders actually listed? | Count only a known folder universe. If an inaccessible folder may contain unlisted subfolders, mark the universe incomplete instead of claiming a complete percentage. |
| File inventory | What share of expected files was enumerated? | Use an expected count only when its scope, date, trash policy, and version semantics match the snapshot. Otherwise give the enumerated count and state that the expected denominator is unresolved. |
| Document content review | What share of enumerated document versions had their contents reviewed? | Count distinct in-scope file-ID/version pairs with complete content review over distinct enumerated in-scope pairs. Metadata, names, links, and previews are not content review. Label this as known-inventory coverage if any folder is unresolved. |
| Topic/claim coverage | Which defined topics or claims have adequate evidence? | Define the topic/claim universe and adequacy criteria first. Assess claim evidence from inspected content and exact locators; do not derive topic coverage from the number of files opened. |

If one folder is inaccessible, the corpus-wide file denominator and corpus-wide document/content coverage remain unknown unless an independent source proves their totals. You may report a bounded known subset—for example, “1 of 4 linked documents fully reviewed (25% of the known linked subset); corpus-wide coverage unknown.” Never relabel this as 25% of the whole corpus or as 100% because every listed link opened.

## Track versions and claim evidence

Use stable file IDs plus available version/revision identifiers as the source key; do not deduplicate by filename alone. Record modified time and checksum only when available from an authorized source. Keep separate versions separate when they could change a claim. If only the current version was inspected, state that historical versions were not reviewed.

Map every material claim to a topic ID, source key/version, and exact page/section/table/row or other locator. Use claim statuses such as `supported`, `contradicted`, `mixed`, `insufficient`, and `not_assessed`, with a short rationale. A file that is merely inventoried or linked cannot support a claim until its relevant content is inspected.

## Optional data-quality handoff

When the manifest is large or the counts conflict, use `data-quality-validation-auditor` for structural checks on the inventory and claim tables: required fields, valid status values, duplicate source keys, count reconciliation, and denominator consistency. Keep this handoff within the authorized data boundary. Structural validation can show that the ledger is internally consistent; it cannot establish that listed sources contain the claimed evidence.

Use the [folder inventory](../templates/folder-inventory.csv), [source coverage](../templates/source-coverage.csv), and [claim evidence](../templates/claim-evidence.csv) templates. Keep sensitive identifiers and raw private content out of any report that leaves the source's permitted handling boundary.
