---
name: failure-minimizer
description: Shrink a failing real-world PDF into the smallest redacted or synthetic reproducible PDF fixture and standalone pytest regression test.
---

# failure-minimizer

Isolate why a real-world corpus PDF failed diagnosis, decoding, geometry verification, or viewer extraction, and distill it into a minimal public-safe regression fixture.

## When to Invoke

Invoke whenever a wild PDF or scheduled corpus run exposes a new edge case, parser exception, geometry drift, or PDF.js interaction defect.

## Procedure

1. Run `matra diagnose <failing.pdf> --json --dump-streams -o /tmp/fail-diag.json` to pinpoint the failing font object, stream operator, or viewer engine.
2. Isolate the single failing page and smallest operator/glyph sequence (e.g., 1 to 3 Devanagari aksharas) with zero personal names, case numbers, or PII.
3. Materialize a minimal redacted or synthetic fixture under `corpus/fixtures/` using `pikepdf` and/or fontTools subsetting so the exact binary defect reproduces offline.
4. Add a standalone regression test in `tests/` asserting either clean pass once fixed or explicit Tier R refusal if the mapping is provably ambiguous.
5. Update `evidence/` (`04-test/` or `05-review/`) linking the discovered failure to the regression commit.

## Expected Output

- Minimal non-PII PDF fixture (`corpus/fixtures/<case>.pdf`, typically `< 50 KB`)
- Standalone failing-then-passing pytest case in `tests/`

## Failure Conditions

- Never commit raw unredacted wild court/government PDFs containing PII into public `corpus/fixtures/`.
- Never silently drop a failing wild case without recording the failure mode in `evidence/limitations.md` or a regression test.
