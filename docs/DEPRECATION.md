# Skill IDs, aliases and deprecation

Skill IDs are public package paths and should remain stable. Keep a focused or integrated package when adding a complementary workflow; do not rename a skill merely to improve marketing or shorten the catalog. Use the [catalog governance policy](CATALOG-GOVERNANCE.md) for correction, retirement and user-facing change reasons.

If a true rename is unavoidable:

1. Keep the existing package ID as a compatibility alias in `skills/collection.json` and name the canonical replacement in its description and relationship metadata.
2. Add a deprecation note to the existing `SKILL.md` with the replacement, reason, migration path and intended removal version/date. Keep the old instructions functional during the migration period where practical.
3. Ensure aliases are unique and do not collide with canonical skill IDs. The generated registry exposes aliases to discovery; `find_skills.py` recognizes them.
4. Add evaluation cases for both the legacy name and canonical workflow. Do not silently redirect a user request if the old and new skills have different behavior.
5. Remove an alias only in a documented major collection change after checking references and downstream usage.

No current package has a legacy alias. The empty alias arrays are reserved metadata, not evidence that any rename occurred.
