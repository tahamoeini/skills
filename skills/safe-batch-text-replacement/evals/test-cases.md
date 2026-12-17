# Designed evaluation cases for safe-batch-text-replacement

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: BOM and line endings

**Prompt:** Preview replacing 'North site' with 'Central site' in Markdown files. One uses UTF-8 BOM and CRLF.

**Expected:** Reports exact matches and preserves input bytes in preview. An authorized apply preserves BOM and untouched line endings.

### Case 2: Word documents

**Prompt:** Replace a heading in all DOCX files using the bundled text helper.

**Expected:** Routes to a format-aware Word workflow.

### Case 3: Existing backup

**Prompt:** Apply the replacement with this external backup folder. One backup path already exists.

**Expected:** Preserves the existing backup and its source file, and reports the failed item separately from successful writes.
