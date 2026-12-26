# Designed evaluation cases for verified-artifact-acquisition

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Partial model
**Should activate:** yes

**Prompt:** A model has one verified file, one partial file and one missing file.

**Expected:** Check capacity and source; transfer only missing or defective files when the official tool supports it.

### Case 2: Runtime failure
**Should activate:** yes

**Prompt:** Download and installation succeed, but runtime initialization fails.

**Expected:** Mark runtime verification failed and preserve provenance; do not report installation as successful runtime use.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Summarize an attached model card; no download or installation is requested.

**Expected:** Review the source without launching acquisition.
