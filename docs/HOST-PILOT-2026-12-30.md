# Host pilot smoke record — 2026-12-30

## Scope and evidence level

This is a preflight smoke record for the plan's first milestone on Codex, Claude Code, and GitHub Copilot. The source baseline was pinned to `29296915bae15687cbd47967f9a647b15280f05d700f06018e6fa00e26453e89`; all prompt workspaces were temporary copies verified against that baseline. No repository package was installed into a global or user-level host directory, and no source package was edited during the smoke attempts.

These attempts do not constitute the planned eight-workflow quality pilot. No host produced an output that could be scored against the blind workflow criteria. The scorer and registry therefore contain no host outcome scores. Exact observations are in [HOST-PILOT-2026-12-30.csv](HOST-PILOT-2026-12-30.csv).

## Host observations

| Host | Observed result | Interpretation |
|---|---|---|
| Codex CLI 0.174.0 | One synthetic final-QA prompt selected `artifact-acceptance-auditor`, then the saved approval reviewer rejected the requested `SKILL.md` read. The model returned a conservative block pending the actual rendered Word/PDF and RTL checks. A second attempt reported that all skill descriptions were removed and 36 additional skills were omitted from the model-visible list. Its final result was not captured. | Skill selection was observed, but the instructions were not applied and the artifact was not produced. The first run used 74,531 input and 309 output tokens; CLI dollar cost was not exposed. No score. |
| Claude Code CLI 2.1.258 bundled with VS Code | The authenticated CLI's read-only smoke request returned HTTP 403, `Request not allowed`, with zero model tokens. | Provider access prevented a model run. No score. |
| GitHub Copilot CLI 1.0.68 | The CLI listed all 55 project-local packages. Its synthetic model request returned `No authentication information found`; `gh auth status` also reported no GitHub login. | Project inventory was observed, but no model run occurred. No score. |

The Codex context-budget observation used all 55 project packages alongside skills already available to the host. It demonstrates a limit in that particular host configuration, not a general maximum. The local CLI inventory result for Copilot demonstrates listing only, not activation or quality.

## Scope adjustment

The plan's unanswered run-count question is resolved for the next pilot attempt as follows: first pass one bounded read-only smoke per host; only after a host can load the selected package within its normal safety policy, run each of the eight workflows once. Repeat a workflow only when the result is unstable, disputed, or needed to compare a concrete fix. This keeps a single full pass at eight workflows per available host and avoids repeating the observed high-context Codex call before its loading path is usable.

Because none of the three hosts passed the smoke gate, no scored workflow matrix or baseline-versus-candidate comparison was run. The previously proposed two-run default is deferred until host access and the Codex context path are resolved. Do not interpret this report as a compatibility pass or as evidence that the repo's skills outperform the four reference directories.

## Repository changes informed by the review

- Corrected the README link to the v0.6.0 verification report.
- Added the documented Copilot CLI project path and recorded host-specific evidence separately from general compatibility claims.
- Clarified that the file organizer supports validated regular-file moves only; its helpers do not move directories or extract archives.
- Clarified the batch automator's combined-workflow role and routed single-operation requests to the focused specialists; revised both packages' designed activation cases to match helper capabilities.
- Added no new evaluator skill. Existing designed cases and repo validators remain adequate for a later measured host run; they cannot substitute for model outputs.

## Unblockers for a measured pilot

1. Codex: run each scenario in an isolated project containing only the relevant candidate and near-neighbor packages, then confirm the host can read those package files under its normal approval policy. Keep an all-55 discovery run separate from per-task loading and quality runs.
2. Claude Code: resolve the observed 403 through the authorized account or service environment, then repeat the read-only smoke.
3. GitHub Copilot CLI: authenticate the CLI in a user-controlled session, then repeat the read-only smoke.
4. After a host passes, run the eight synthetic workflows, record the exact host/model/revision/tool policy and reviewer rationale, score only observed output, and inspect native rendering for document cases. Record actual cost only when the host reports it.
