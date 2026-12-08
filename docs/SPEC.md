# Engineering Specification

## Glyph IR

`GlyphEvent` records page, resource path, font reference, source code bytes, optional glyph ID, text matrix, current transform, origin, advance, paint order and text state. `SemanticCluster` records NFC Unicode, its contributing glyph events, decoding method, ambiguity flag and an optional reason. An uncertain mapping is represented as ambiguous, never guessed silently.

## Minimal rewrite tiers

- Tier A updates `/ToUnicode` only.
- Tier B adds context-specific CID aliases where a CID requires distinct semantic mappings.
- Tier C performs controlled content stream rewriting and consistent `/ActualText` updates.
- Tier R refuses repair and emits a diagnostic.

`CIDFontType2` TrueType and `CIDFontType0` CFF are separate formats. CFF is unsupported by the initial repair scope.

## Acceptance and verification

`Accept = S & U & G & V & X & P`: structural validity, Unicode correctness, geometry preservation, visual equivalence, extraction consistency and policy/safety acceptance. All six gates must pass before publication.

The cross-viewer gates are G0 binary qpdf validity; G1 font hash and glyph geometry; G2 150 and 300 DPI zero-pixel raster diff across PDFium, MuPDF and PDF.js; G3 NFC extraction across PDFium, Poppler, PDF.js and PDFKit; G4 native browser PDF.js search, selection and hit geometry; G5 speech and language; G6 adversarial malformed, signed, encrypted and ambiguous inputs.

## 48-hour Go/No-Go falsification gate

From Dec 8 through Dec 10, 2026, evaluate eight falsification points before expanding repair scope: supported font identification, independent Unicode ground truth, stable glyph geometry, raster equivalence, viewer extraction agreement, search and selection behavior, adversarial fail-closed behavior, and reproducible evidence. Any unresolved critical failure is a No-Go. Record data and decision in evidence; do not imply that planned checks have passed.
