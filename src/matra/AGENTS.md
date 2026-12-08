# Package Contract

The stable IR consists of `GlyphEvent` records for source glyph identity, text state and geometry, and `SemanticCluster` records for NFC Unicode and an explicit decoding method. Ambiguous clusters must carry a reason and must not be silently accepted.

Minimal-Rewrite Tiers:

- Tier A: `/ToUnicode` only.
- Tier B: context-specific CID aliases.
- Tier C: controlled content stream rewrite with consistent `/ActualText`.
- Tier R: fail-closed diagnostic refusal.

Publish only when `Accept = S & U & G & V & X & P` is true. TrueType `CIDFontType2` is a distinct supported candidate from unsupported CFF `CIDFontType0`; never conflate their outlines or mappings.
