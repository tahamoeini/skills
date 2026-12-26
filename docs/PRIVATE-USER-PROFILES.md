# Private user preference profiles

This repository publishes a schema and synthetic example only. Never commit an actual personal profile.

## Safe use
1. Store a real profile in a user-controlled private location outside the public repository and outside shared logs.
2. Include only preferences needed for the work: writing, visual design, hardware, budget, tools, projects or accessibility.
3. Avoid names, contact details, account identifiers, employer secrets and detailed personal history. Use a short profile ID.
4. Tell the agent when the profile is available and which parts may be used. Do not imply hidden or durable memory when no profile is accessible.
5. Review and update the profile with the user; remove stale preferences and honor the profile's retention policy.
6. Do not send profile contents to external services unless the user has authorized that transfer.

The JSON schema is schemas/private-user-profile.schema.json. The example is synthetic and uses no real user preferences. The repository's .local ignore rule is a convenience, not a privacy boundary; storing the profile outside the worktree is safer.
