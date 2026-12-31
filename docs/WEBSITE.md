# Website source and publication

`index.html` is the repository's static catalog page. It has no build step, third-party JavaScript, external font dependency, or analytics. At runtime it loads the generated `skills/REGISTRY.json` and the collection `VERSION` file from the same site root.

## Preview locally

Serve the repository root so browser fetch requests can load the registry and version:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8000/`. Opening `index.html` as a `file://` URL will not load the same-origin JSON and version files.

## Keep the page aligned with the collection

The page reads skill IDs, descriptions, tags, categories, versions, maturity and evaluation metadata from `skills/REGISTRY.json`. Update source metadata in `skills/collection.json` and skill frontmatter, then run `python scripts/build_catalog.py`; use `python scripts/build_catalog.py --check` to detect drift. The page reads the collection release version from `VERSION`, so change that file only as part of a reviewed version/release update. A `main` build can contain unreleased changes while still showing the last release number; the current page does not expose its deployment commit.

The guided goal cards link to the maintained routing guide. Update both when paths or acceptance guidance change. The trust note must continue to distinguish designed cases from observed host/model results.

## Publication status

This checkout contains a root `index.html`, but it does not contain a tracked GitHub Pages deployment workflow, `CNAME`, or `.nojekyll` file. GitHub Pages may still be configured outside the repository; that setting and the live site's current deployment could not be confirmed during this review. The site source is therefore verified locally as repository content, not verified as a published website. No remote deployment was made.
