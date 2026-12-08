---
name: akshara-tj-verifier
description: Reconstruct semantic Devanagari akshara clusters from GlyphEvent streams and verify pre-repair and post-repair glyph geometry, advance widths, and (x, y) origin invariants.
---

# akshara-tj-verifier

Verify that any Tier A, Tier B, or Tier C stream/font transformation preserves exact glyph origins, advances, painting order, and text state (`G` invariant in `Accept = S & U & G & V & X & P`).

## When to Invoke

Run after constructing `GlyphEvent` -> `SemanticCluster` IR mappings or after executing Tier B / Tier C stream rewrites on a candidate PDF.

## Deterministic Input / Command

- Input: pre-repair PDF + candidate `<name>.repaired.pdf` + `SemanticCluster` IR trace.
- Command (kernel verification entrypoint once repair tiers land):
```bash
python -m matra.verify_geometry <original.pdf> <repaired.pdf> --json -o geometry-report.json
```

## Expected Output Schema (`geometry-report.json`)

- `schema_version`: `"1.0.0"`
- `total_glyph_events`: integer count of `GlyphEvent` records pre vs post
- `max_origin_delta_pt`: maximum Euclidean `(dx, dy)` drift across all rendered glyphs (must be `< 1e-4` pt)
- `font_program_sha256_match`: boolean verifying every supported embedded `/FontFile2` stream hash matches byte-for-byte
- `paint_order_preserved`: boolean verifying relative draw order for overlapping marks
- `clusters`: sample `SemanticCluster` mappings (`unicode_nfc`, `decoding_method`, `ambiguous`)
- `passed`: boolean (`true` iff all geometry, font hash, and non-ambiguity checks succeed)

## Failure Conditions

- Fails immediately (`passed: false`) if glyph count changes, any embedded `/FontFile2` SHA-256 differs, any `(x, y)` origin shifts beyond tolerance, or any cluster has `ambiguous: true`.
