---
name: pdf-forensic-dump
description: Inspect PDF page resources, font objects, ToUnicode CMaps, embedded font tables, digital signatures, and sample content-stream text operators to classify Indic PDF encoding defects.
---

# pdf-forensic-dump

Inspect a PDF binary read-only and emit a deterministic `diagnosis.json` report before attempting any repair.

## When to Invoke

Use at the start of Stage `01-understand`, before running any repair tier, or when classifying newly discovered wild PDFs.

## Deterministic Command

```bash
matra diagnose <input.pdf> --json --dump-streams -o diagnosis.json
# or standalone stream inspector:
python scripts/dump_stream.py <input.pdf> --json > diagnosis.json
```

## Expected Output Schema (`diagnosis.json`)

- `schema_version`: `"1.0.0"`
- `file`: `{ path, sha256, byte_size, page_count, is_encrypted }`
- `signatures`: `{ has_signature, sig_count, sig_reasons }`
- `structure`: `{ lang, has_mark_info, has_struct_tree_root, form_xobject_count }`
- `fonts`: deduplicated array of per-font objects (`obj_id`, `subtype`, `base_font`, `encoding`, `has_to_unicode`, `descendant_subtype`, `cid_to_gid_map_type`, `embedded_stream_key`, `embedded_font_sha256`, `tt_tables`, `has_cmap`, `cmap_platforms`, `glyph_count`, `classification_hint`, `recommended_tier_hint`)
- `classification`: overall document archetype string
- `supported_p0`: boolean indicating whether the PDF fits the P0 Devanagari compatibility envelope
- `blocking_reasons`: non-empty list of explicit refusal reasons whenever `supported_p0` is `false`
- `extraction_samples`: sample extracted text from PyMuPDF, PDFium, and Poppler `pdftotext`

## Failure Conditions

- Non-zero exit code on missing path, unreadable stream, or encrypted document without key.
- Signed PDFs (`/Type /Sig` or `/AcroForm` `/SigFlags`) MUST set `has_signature: true` and block repair (`signed_diagnose_only`).
- `CFF`-backed `CIDFontType0` fonts MUST be flagged `cff_unsupported` and never routed through TrueType `/CIDToGIDMap` aliasing.
