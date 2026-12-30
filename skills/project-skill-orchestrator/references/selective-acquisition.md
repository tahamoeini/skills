# Selective package acquisition

Use an available GitHub connector/API when it can retrieve the manifest and complete package tree. Otherwise, use Git with sparse checkout; adapt this Bash example to the selected source/ref and environment:

```bash
set -eu
tmpdir="$(mktemp -d)"
trap 'rm -rf -- "$tmpdir"' EXIT
source_url="https://github.com/tahamoeini/skills.git"
source_ref="main"  # Replace with the selected branch or tag.
git clone --filter=blob:none --depth 1 --sparse --branch "$source_ref" -- "$source_url" "$tmpdir/registry"
git -C "$tmpdir/registry" sparse-checkout set --no-cone /LICENSE /skills/README.md /skills/MANIFEST.csv  # Default-registry paths; adapt to the verified registry layout.
git -C "$tmpdir/registry" rev-parse HEAD
# Compare HEAD to the exact commit used for catalog inspection; abort on mismatch.
# After validating the package ID and package root from the catalog/manifest:
skill_id="research-resource-discovery"
package_root="skills/$skill_id"  # Derive from the verified registry layout.
git -C "$tmpdir/registry" sparse-checkout add "/$package_root/"
```

- Fetch to a temporary directory outside the project. The example uses an automatically created directory and a shell exit trap to remove it; do not substitute a user-controlled path.
- Validate each skill ID against the manifest before using it in a path; record the resolved source commit.
- Avoid credentials in URLs and logs. Do not copy root documentation, unrelated skills, or the temporary checkout into the project.
For this registry, a reviewed clean, pinned full checkout may use the root `scripts/install_skill.py` with an explicit target and commit, preview first, then `--apply`. Review checksums; preserve the MIT license for distribution. A sparse checkout or connector-only workflow may instead copy reviewed files manually.
