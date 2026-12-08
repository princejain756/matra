# Test Contract

Expected outputs must be independently annotated. Implementation changes must not weaken or regenerate those expectations from the implementation under test.

The 7-gate CI matrix contract is:

- G0: Binary `qpdf` validity.
- G1: Font hash and glyph geometry.
- G2: 150 and 300 DPI zero-pixel raster diff across PDFium, MuPDF and PDF.js.
- G3: NFC Unicode extraction across PDFium, Poppler, PDF.js and PDFKit.
- G4: Native browser PDF.js search, selection and hit geometry.
- G5: Speech and language check.
- G6: Adversarial safety on malformed, signed, encrypted and ambiguous PDFs.
