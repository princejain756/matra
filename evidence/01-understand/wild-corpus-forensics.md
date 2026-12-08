# Wild corpus forensics

Stage: 01-understand  
Evidence basis: `corpus/manifest.jsonl`, all 14 diagnosis sidecars, all 14 PDF.js sidecars, and the current `src/matra/forensics.py`. The table snippets are short samples copied from the recorded extraction fields. These observations describe the recorded files and current heuristic, not repair success.

## Document overview

`matra diagnose` is represented by the `classification.diagnosis` value in each diagnosis sidecar. The true defect column distinguishes actual legacy or broken extraction evidence from signed or non-defect control cases. The newspaper row retains an email visible in the original sidecar sample; the concise sample below omits it.

| doc_id | Source provenance | Pages | Signature | Observed Devanagari or legacy fonts | Diagnose classification | True binary defect or role | PyMuPDF page 1 | pdftotext page 1 | PDF.js page 1 |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| egazette_2025_261061 | Official e-Gazette of India 2025 | 15 | Yes | Mangal-Regular, KrutiDev010Bold, Mangal, Mangal-Bold | signed_diagnose_only | Signed; contains legacy KrutiDev text with mojibake evidence | `1 456 GI/2024 (431) jftLVªh...` | `jftLVªh la- Mh,y ¼,u½...` | `1 456 GI/2024 (431) jftLVªh...` |
| jharkhand_udhd_2021 | Jharkhand Urban Development public notice | 11 | No | Kruti Dev 016 | mixed_supported_devanagari | Legacy encoding defect | `dk;kZy; dk uke %& uxj ifj”kn~...` | `dk;kZy; dk uke %& uxj ifj”kn~...` | `dk;kZy; dk uke %& uxj ifj”kn~...` |
| mace_patent_cert_2026 | Public Indian patent certificate hosted by MACE | 2 | No | KrutiDev020Bold | mixed_supported_devanagari | Legacy encoding defect | `lR;eso t;rs Øe la/SL No...` | `Øe la/SL No :044195315 lR;eso...` | `lR;eso t;rs Øe la/SL No...` |
| mahadiscom_nashik_2019 | Mahadiscom public consumer grievance notice | 6 | No | KrutiDev140,Bold, KrutiDev140 | krutidev_legacy_tt | Legacy encoding defect; unembedded fonts | `iz-daz- 60&-18 Jh- jkgqy...` | `xzkz gd xkÚgk.ks s fuokj.k...` | `iz-daz- 60&-18 Jh- jkgqy...` |
| ncert_khan101 | NCERT Hindi textbook | 14 | No | Walkman-Chanakya905Bold, Walkman-Chanakya905Normal, ChanakyaThin | other_ambiguous | Legacy encoding defect; Type1/CFF fonts | `eOkQcwy vc yM+dk ugha jgk...` | `gqlSu dh dgkuh viuh ”kckuh...` | `eOkQcwy vc yM+dk ugha jgk...` |
| ncert_lhhs103 | NCERT Hindi history textbook | 29 | No | Walkman-Chanakya905Normal, Walkman-Chanakya905NormalItalic, Walkman-Chanakya905Bold, ChanakyaThin | unembedded_or_outlined | Legacy encoding defect; Type1/CFF fonts | `53 fiNys vè;k; esa geus...` | `53 fo"k; M rhuT E T H O...` | `53 fiNys vè;k; esa geus...` |
| notarycentral_signed_sample | NotaryCentral fictional signed demo | 1 | Yes | None observed | signed_diagnose_only | Signed control, not an Indic defect | `Sample Notarized Document...` | `Sample Notarized Document...` | `Sample Notarized Document...` |
| pdfjs_21890_td | pdf.js #21890 synthetic Indic reproducer, Td | 1 | No | Poppins-Regular | devanagari_identity_h_tt | Positioning reproducer control | `सप्रणाम` | `सप्रणाम` | `सप्रणाम` |
| pdfjs_21890_tj | pdf.js #21890 synthetic Indic reproducer, TJ | 1 | No | Poppins-Regular | devanagari_identity_h_tt | Positioning reproducer control | `सप्रणाम` | `सप्रणाम` | `सप्रणाम` |
| pdfplumber_1083_17jany2024 | pdfplumber #1083 public newspaper attachment | 6 | No | SHREE-DEV7 family, 16 distinct names | clean_unicode | Legacy encoding defect; misleading ToUnicode | `OmJ¥V A§H$ 78 ~wYdma 17...` | `OmJ¥V Volume : 21 Issue: 78...` | `OmJ¥V A§H$ 78 ~wYdma 17...` |
| pymupdf_4805_hindi | PyMuPDF #4805 broken Devanagari extraction reproducer | 4 | No | Noto Sans Devanagari, Noto Sans Devanagari,Bold | devanagari_identity_h_tt | Broken Devanagari extraction | `© 2025, Inc. सर्वाधिकवर सुरधित।...` | `लत को समझना व्यसन एक स्वास्थ्य...` | `© 2025, Inc. सर्वाधिकवर सुरधित।...` |
| resultwala_krutidev_chart | Public Kruti Dev 010 shortcut chart | 1 | No | Kruti Dev 010 | mixed_supported_devanagari | Legacy encoding defect | `https://www.resultwala.com/... visit : - www.resultwala.com` | `https://www.resultwala.com/... KRUTIDEV 010 HINDI...` | `https://www.resultwala.com/... visit : - www.resultwala.com` |
| sautinsoft_signed_sample | SautinSoft public signed PDF sample | 1 | Yes | None observed | signed_diagnose_only | Signed control, not an Indic defect | `Sample Signed PDF Document Digitally signed by...` | `Sample Signed PDF Document Digitally signed by...` | `Sample Signed PDF Document` |
| typingwale_krutidev_chart | Public TypingWale Kruti Dev 010 keyboard chart | 1 | No | No font name surfaced in the sidecar inventory | clean_unicode | Type3 chart; extraction fields alone do not establish a binary text defect | `Kruti Dev 010 Hindi Keyboard Chart...` | `Kruti Dev 010 Hindi Keyboard Chart TypingWale...` | `Kruti Dev 010 Hindi Keyboard Chart...` |

## Defect and archetype counts

Counts below use one primary archetype per document, for 14 total. Signed PDFs are categorized as a safety/control archetype even when the Gazette also contains legacy Indic content. The two pdf.js reproducer files are positioning controls, and the TypingWale chart is an extraction and Type3 forensic case whose sidecars do not establish a corrupt text string.

| Primary archetype | Documents | Count |
| --- | --- | ---: |
| Signed, diagnose-only controls or mixed signed Gazette | egazette_2025_261061, notarycentral_signed_sample, sautinsoft_signed_sample | 3 |
| Legacy single-byte or legacy-coded Indic text | jharkhand_udhd_2021, mahadiscom_nashik_2019, ncert_khan101, ncert_lhhs103, pdfplumber_1083_17jany2024, resultwala_krutidev_chart | 6 |
| Embedded legacy KrutiDev font wrapped in Identity-H CIDFontType2 | mace_patent_cert_2026 | 1 |
| Broken Devanagari extraction under Noto Sans Devanagari Identity-H CIDFontType2 | pymupdf_4805_hindi | 1 |
| Indic positioning reproducer controls | pdfjs_21890_td, pdfjs_21890_tj | 2 |
| Type3 chart forensic case, defect not established by text samples | typingwale_krutidev_chart | 1 |

Diagnosis-classification counts, taken literally from the sidecars, are: `signed_diagnose_only` 3, `mixed_supported_devanagari` 3, `krutidev_legacy_tt` 1, `other_ambiguous` 1, `unembedded_or_outlined` 1, `devanagari_identity_h_tt` 3, and `clean_unicode` 2. These are classifier labels, not truth labels.

## Day-1 findings

### Legacy KrutiDev, Shree-Dev, and Walkman-Chanakya

- `resultwala_krutidev_chart.pdf` and `mace_patent_cert_2026.pdf` demonstrate that legacy KrutiDev is not limited to raw single-byte `/TrueType`. Their diagnosis sidecars identify `Kruti Dev 010` and `KrutiDev020Bold` respectively as `/Type0`, `/Identity-H`, descendant `/CIDFontType2`, embedded with `/FontFile2`, and carrying `/ToUnicode`. Extraction remains legacy mojibake. `forensics.py` recognizes the KrutiDev name in these cases, but the aggregate document class becomes `mixed_supported_devanagari` because other Identity-H fonts are included.
- `mahadiscom_nashik_2019.pdf` has `TrueType KrutiDev140` and `KrutiDev140,Bold` with `WinAnsiEncoding`; both are unembedded, with no `/FontFile2`. It is classified `krutidev_legacy_tt` and marked supported by the current classifier. That is overconfident: absent a locally matched font and visual comparison, repair is outside the visual-verification envelope. Mark unembedded legacy fonts unsupported or require a verified local font match.
- `pdfplumber_1083_17jany2024.pdf` has `TMOORS+SHREE-DEV7-1097` and other `SHREE-DEV7-*` TrueType fonts, each in the sidecar with `/ToUnicode` and `FontFile2`. The mappings produce Latin ASCII style text such as `OmJ¥V`, not correctly decoded Indic text. The current `elif tu_bytes ...` branch labels each such font `clean_unicode`, so the document is misclassified `clean_unicode`. A present ToUnicode stream is not evidence that the mapping is semantically valid.
- `ncert_khan101.pdf` and `ncert_lhhs103.pdf` use `Type1 Walkman-Chanakya905*` fonts with `/FontFile3`; `ncert_khan101` also includes `ChanakyaThin`. These real NCERT documents are outside the TrueType `/CIDFontType2` path. Current document classes (`other_ambiguous` and `unembedded_or_outlined`) correctly avoid claiming supported repair but do not identify this concrete Type1/CFF legacy archetype.

### Broken Devanagari Identity-H CIDFontType2

- `pymupdf_4805_hindi.pdf` records `Noto Sans Devanagari` `/Type0` `/Identity-H` `/CIDFontType2` fonts alongside WinAnsi TrueType fonts. Its extraction contains the malformed sample `सर्वाधिकवर सुरधित`; current class is `devanagari_identity_h_tt`. The same PDF also exposes a class-level false positive: `SymbolMT` is `/Type0` `/Identity-H` `/CIDFontType2` and receives the identical Devanagari hint. The simple structural predicate does not establish that a font is Devanagari. The requested examples `Calibri,Bold` and `Times-Roman` are not confirmed as Identity-H fonts in this sidecar, so those names are not asserted here.
- The `pdfjs_21890_td.pdf` and `pdfjs_21890_tj.pdf` sidecars both record one PDF.js text item, `सप्रणाम`, width `109.12`, height `32`, transform `[32, 0, 0, 32, 30, 70]`, font `g_d0_f1`, and `hasEOL: false`. PyMuPDF and pdftotext also record `सप्रणाम` for both. The available sidecars therefore show identical extracted item count, string, width, and transform behavior for Td and TJ. They do not support a split-item or differing-width claim. Preserve the fixture pair and collect fresh `extract.mjs` traces if differentiating positioning behavior is required.

### Digital signatures and adversarial structures

- `egazette_2025_261061.pdf` is an official Gazette, has `signatures.has_signature: true`, and contains both `KrutiDev010Bold` and mojibake extraction. Its current class is `signed_diagnose_only`. This is real evidence that signature detection must run before every repair path and block mutation, regardless of the repairable-looking font structure.
- `typingwale_krutidev_chart.pdf` contains Type3 entries whose `encoding` JSON fields hold `pikepdf.Dictionary(...)` repr strings with large `/Differences` arrays. `forensics.py` currently uses `_name(enc) or ("Dictionary" if enc is not None else None)`. For a dictionary, `_name` can fall through to string conversion, serializing a large and unstable repr into JSON. Store a bounded structural summary instead, such as encoding kind plus Differences count and a small capped name sample. Do not serialize the whole dictionary repr.

## P0 requirements and queued heuristic fixes

1. **Signature-first fail-closed behavior:** signature presence blocks repair before font-family routing, including signed PDFs that also contain KrutiDev or broken Indic text. Preserve `signed_diagnose_only` for the Gazette and both signed controls.
2. **Validate mapping semantics:** inspect ToUnicode destinations and observed extracted text against script and font evidence. Do not promote a legacy font to clean Unicode solely because `/ToUnicode` exists. The Shree-Dev newspaper is a concrete counterexample.
3. **Separate legacy Identity-H KrutiDev from ordinary Devanagari CID fonts:** identify legacy font families before the broad Identity-H rule, including embedded `/CIDFontType2` fonts. Avoid the current mixed class when the apparent extra Devanagari hints come from ordinary Latin or symbol fonts.
4. **Require script evidence for Devanagari classification:** `/Type0` `/Identity-H` `/CIDFontType2` is not sufficient. `SymbolMT` in the PyMuPDF reproducer receives the current Devanagari hint from structure alone.
5. **Do not claim support for unembedded legacy fonts by name alone:** `mahadiscom_nashik_2019` has unembedded KrutiDev140. Require a local font match with explicit visual verification or classify as unsupported.
6. **Add explicit Type1/CFF legacy diagnostics:** capture `/FontFile3` subtype where available and report Walkman-Chanakya/Chanakya separately from the TrueType path. Keep them unsupported until the decoding and visual verification path exists.
7. **Bound and normalize structural serialization:** encode PDF dictionaries as selected structural facts, not Python or pikepdf repr strings. This avoids huge Type3 Encoding fields and makes sidecars stable and safe to review.
8. **Keep extraction evidence renderer-specific:** retain per-engine strings and PDF.js item geometry. For the Td/TJ pair, rerun the pinned `extract.mjs` workflow before asserting split-item or width differences because current recorded JSON is byte-for-byte equivalent for those item fields.

No repaired artifact, visual equivalence result, or acceptance metric is established by this corpus inventory. These findings define forensic and classifier work needed before constructing Tier A/B/C/R repair paths.
