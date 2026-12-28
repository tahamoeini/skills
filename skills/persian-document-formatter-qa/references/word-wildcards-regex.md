# Word Wildcards versus regular expressions

Microsoft Word's **Use wildcards** engine is not PCRE, Python `re`, or the JavaScript regex engine used by VS Code. Do not copy patterns between them without translation and testing.

## Common Word Wildcard operators

| Purpose | Word pattern | Notes |
|---|---|---|
| Any single character | `?` | Word wildcard operator. |
| Any sequence | `*` | Greedy; can match across more text than expected. Bound it carefully. |
| One or more of the preceding character/pattern | `@` | Useful after a character class. |
| Start of word | `<` | Word's wildcard word-boundary operator. |
| End of word | `>` | Word's wildcard word-boundary operator. |
| Character set | `[abc]` | Matches one character from the set. |
| Negated character set | `[!abc]` | Matches one character not in the set. |
| Capture group | `(pattern)` | Can be referenced in Replace with `\1`. |
| Preserve the entire match | `^&` | Used in Replace with; retains matched text while replacement formatting can be applied. |
| Paragraph mark | `^13` in wildcard Find | In Replace with, `^p` inserts a paragraph mark. |
| Manual line break | `^l` | Distinct from a paragraph mark. |

## Bounded examples for Word

Enable **Use wildcards** in Find and Replace and test each pattern with **Find Next** before Replace All.

- Broad Arabic-script word candidate: `[ء-ی]@`
- Candidate including ZWNJ: `[ء-ی‌]@`
- Latin alphabetic word: `<[A-Za-z]@>`

These are candidate patterns, not language classifiers. `[ء-ی]@` includes Arabic letters and may match Arabic quotations. The ZWNJ may be treated as a boundary in some contexts; test compounds such as `می‌خواهم` and `کتاب‌ها` in the actual Word version. Word wildcard ranges are not Unicode script properties.

To change proofing language without changing matched text, use `^&` in Replace with, then set **Format > Language** on the replacement formatting. Verify the matched scope first. This operation does not set RTL/LTR direction or fonts.

## Word language formatting of punctuation and spaces

Spaces (U+0020), full stops (U+002E) and many neutral punctuation marks **do not have a Persian Unicode variant**. Correct Word proofing-language metadata, not glyphs. Use a working copy.

1. Clear stale Find and Replace formatting and check whether Use wildcards is enabled.
2. Preview a bounded, **verified Persian range**. Broad Arabic-script wildcard patterns match only their character class: they do not reliably include spaces, punctuation, all Persian letters or exclude Arabic quotations.
3. In Replace with, ^& preserves the matched text. Apply **Format > Language > Persian** to the replacement; a Persian-word-only Find cannot repair separately stored punctuation-only or space-only runs.
4. Where appropriate select the full known Persian sentence (including spaces and punctuation) and set its Word language, then explicitly restore/retain embedded English references and Arabic quotations.
5. Inspect one space, comma and period individually in Word after saving and reopening. Word UI language verification cannot be inferred from a syntactically valid wildcard or an XML tag alone.
6. Never apply Replace All across URLs, DOI, code, dates or citations without inspecting representative matches and language attributes.

## VS Code regex examples

Enable the `.*` regular-expression toggle in VS Code.

| Goal | Find | Replace / effect |
|---|---|---|
| Any one character except CR or LF | `[^\r\n]` | Excludes both carriage return and line feed. |
| One or more characters except CR/LF | `[^\r\n]+` | One or more non-newline characters. |
| Preserve the first character after two literal asterisks and add a line break | `\n\*\*([^\r\n\s])` | `\n**\n$1` |

In VS Code replacement text, use `$1` for the first capture group. `\1` is a Find-side backreference, not the normal replacement-group syntax. In a JavaScript-style regex, `.` normally excludes line terminators unless dotAll mode is enabled; `[^\r\n]` makes the exclusion explicit.

## Safety rules

1. Confirm which application and regex engine the user is using.
2. Clear stale Find/Replace formatting before creating a new formatting rule.
3. Preview multiple matches, including punctuation, ZWNJ, hyphens, digits, URLs, and references.
4. Use a copy of the document for bulk replacement.
5. Do not use one global pattern to classify Persian versus Arabic, or English versus identifiers.
6. Report the exact pattern, engine, options, and replacement format used.

## Primary references

- Microsoft Learn, [Find.MatchWildcards](https://learn.microsoft.com/en-us/office/vba/api/word.find.matchwildcards).
- Microsoft Learn, [Finding and replacing text or formatting](https://learn.microsoft.com/en-us/office/vba/word/concepts/customizing-word/finding-and-replacing-text-or-formatting).
- Microsoft Learn, [Find.Execute](https://learn.microsoft.com/en-us/office/vba/api/word.find.execute).
- Visual Studio Code, [Search and replace](https://code.visualstudio.com/docs/editing/codebasics#_search-and-replace).
