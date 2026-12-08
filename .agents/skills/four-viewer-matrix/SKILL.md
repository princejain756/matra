---
name: four-viewer-matrix
description: Run the 7-gate cross-viewer verification matrix across PDFium, MuPDF, Poppler pdftotext, unmodified PDF.js, macOS PDFKit, and qpdf.
---

# four-viewer-matrix

Execute the full 7-gate acceptance matrix (`G0` through `G6`) on an original + candidate repaired PDF pair against an independent reference text oracle.

## When to Invoke

Required in Stage `04-test`, before promoting any PR on `main`, and for every corpus benchmark run.

## Deterministic Checks (`G0` to `G6`)

- `G0` (Binary): `qpdf --check` passes and protected objects match.
- `G1` (Glyph Preservation): embedded font SHA-256 match + bounded `(x, y)` geometry trace.
- `G2` (Raster): zero changed pixels at 150 DPI and 300 DPI across PDFium, MuPDF, and PDF.js.
- `G3` (Unicode Extraction): NFC extracted text matches independently annotated ground-truth oracle across PDFium, Poppler (`pdftotext`), unmodified `pdfjs-dist`, and macOS `PDFKit`.
- `G4` (Native Interaction): browser-level unmodified `pdf.js` search count, selection, highlight bounding-box geometry, and native copy-paste match.
- `G5` (Accessibility): `/Lang` tag and screen-reader speech check on tested passages (without overclaiming full PDF/UA conformance).
- `G6` (Adversarial Safety): signed, encrypted, malformed, CFF, and ambiguous PDFs abstain cleanly via Tier R (`accepted: false`).

## Expected Artifacts

- JUnit XML test report
- Viewer extraction JSON matrix + pixel diff PNGs (when any gate fails)
- Machine-readable `AcceptVerdict` summary (`S`, `U`, `G`, `V`, `X`, `P`)

## Failure Conditions

- Any non-zero pixel diff in `G2`, missing search/selection geometry in `G4`, mismatch with the independent Unicode oracle in `G3`, or silent repair of an adversarial `G6` input.
