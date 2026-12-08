# Repository-Local Skills Evidence

Four repository-local skills are defined under `.agents/skills/`:

1. `pdf-forensic-dump`: Read-only font, signature, and content-stream diagnostic extraction (`diagnosis.json`).
2. `akshara-tj-verifier`: Pre/post `GlyphEvent` geometry and `/FontFile2` SHA-256 verification (`geometry-report.json`).
3. `four-viewer-matrix`: Cross-viewer `G0` to `G6` verification across PDFium, MuPDF, Poppler, unmodified `pdf.js`, PDFKit, and `qpdf`.
4. `failure-minimizer`: Reduces failing wild PDFs into minimal redacted/synthetic fixtures plus regression tests.

Status: authored on Day 1; live invocation logs and sample outputs will be linked in Stage `03-build` and `04-test`.
