# AI reading guide — misora.py

This directory is an AI-oriented view of one source file.

1. Read `INDEX.md` first for the part map and source line ranges.
2. Read the matching `*.context.md` before analysing a source part.
3. Treat the numbered source part as the only authoritative editable content.
4. Context excerpts and call-graph hints are informational; verify against source.
5. Do not assume a fragment cut inside a function/class is independently executable.
6. After edits, use the `join` command. By default it rejects modified parts; use `--allow-modified` only when you intentionally edited the source parts.

## Parsing and confidence

- Parser: `python_ast`
- Parse status: `valid`
- Message: none
- Token counts are rough estimates, not exact tokens for any particular AI model.

## Safety

- The generated output duplicates source code. Review for credentials/secrets before sharing.
- Output directories are marked with a tool manifest. The tool refuses to overwrite unowned directories.
- Original files are never modified by `split`.
