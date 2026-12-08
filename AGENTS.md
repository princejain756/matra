# Repository Guidance

## Engineering Invariants

- Never infer uncertain Unicode silently.
- Never overwrite the source PDF. Emit `<name>.repaired.pdf` or require explicit `-o`.
- Never publish an unverified repaired artifact. `Accept = S & U & G & V & X & P`.
- Never use an LLM in the runtime repair kernel.
- Never weaken tests to obtain passing CI.
- Never exclude failing cases from corpus metrics without recording the reason.

## Code Review Rules

- Flag changes that alter glyph geometry without differential verification.
- Flag context-free decoding of ambiguous glyphs.
- Flag repair paths that bypass signature detection.
- Flag unsupported extraction, PDF/UA accessibility, or visual equivalence claims.
- Flag unauthorized changes to the locked evaluation corpus (`corpus/holdout.lock`).

## Conventions

Use Python >= 3.12 and `import pymupdf` only. Do not use em dashes or en dashes in repository text or code. Public git must contain zero PII from `corpus/wild_raw/`.
