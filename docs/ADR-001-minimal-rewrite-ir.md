# ADR-001: Minimal Rewrite and Glyph IR

Status: Accepted for Stage 1 and Stage 2 foundation.

## Decision

Represent source glyph events and semantic clusters separately. Diagnosis remains read-only. Future repair uses the least invasive valid tier: A `/ToUnicode` only, B context-specific CID aliases, C controlled stream rewrite with consistent `/ActualText`, or R fail-closed refusal.

## Acceptance

Publish only when `Accept = S & U & G & V & X & P`. Verification covers G0 qpdf binary validity, G1 font hash and glyph geometry, G2 PDFium/MuPDF/PDF.js raster equality at 150 and 300 DPI, G3 NFC extraction in PDFium/Poppler/PDF.js/PDFKit, G4 browser search and selection geometry, G5 speech/language and G6 adversarial safety.

TrueType `CIDFontType2` and CFF `CIDFontType0` remain distinct. CFF, signed documents and uncertain mappings receive refusal or diagnosis only.

The Dec 8 to Dec 10, 2026 48-hour Go/No-Go gate tests eight falsification points documented in `docs/SPEC.md` before broader scope is approved.
