---
name: agent-state-and-handoff-manager
description: Track requirements, decisions, assumptions, evidence, issues, dependencies and progress across long-running agent work. Use when work spans sessions, context limits or agent handoffs.
license: MIT
metadata:
  author: Taha
  version: "0.1.0"
  maturity: beta
---

# Agent State and Handoff Manager

## Purpose and activation
Keep a project resumable across sessions, models, agents and execution environments. Use for work with multiple stages, material constraints, external effects, unresolved decisions or a likely interruption. For a short self-contained task, keep state in the response.

## Inputs
Current objective, active requirements and prohibitions, existing state artifacts, approved decisions, evidence, current branch or artifact revision, open issues and next planned action. Reuse available context and inspect referenced artifacts before asking for missing information.

## Workflow
1. Identify the authoritative state file or create a concise handoff. Record the project and artifact revision so stale state can be detected.
2. Preserve each requirement's stable ID, source, lifecycle status and verification status as separate fields. Do not silently rewrite constraints when another requirement changes.
3. Record decisions with date, status, rationale, evidence, alternatives considered and superseded decision IDs. Keep assumptions visibly unverified.
4. Track work as completed, in progress, blocked or not started. Link each completion claim to a concrete artifact or test record.
5. Before handing off, compare active requirements, decisions, evidence and open issues against the latest user messages and repository state. Surface conflicts and stale references.
6. Give the next agent a short resume order, relevant paths, commands, expected outcomes and stop conditions. Do not claim access to hidden or unavailable memory.

## Modes and outputs
Use a lightweight mode for small multi-step tasks: objective, active constraints, decisions, status, evidence, open questions and next action. Use comprehensive state files only when project duration or risk justifies them. Start from templates/handoff.md when useful.

## Safety and limits
Keep private profiles, credentials, personal records and confidential project details outside public repositories. Treat summaries as lossy until checked against source requirements. A prior pass is not current evidence when the source or artifact changed.

## Handoff acceptance
A successor can identify the active objective, unchanged constraints, latest decision, verified versus unverified work, current artifact revision, unresolved blockers and first safe next action without inferring missing facts.
