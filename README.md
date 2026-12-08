# Matra: Verified Unicode Repair for Broken Indic PDFs

Restores searchable, selectable Unicode text in supported Devanagari PDFs while preserving their original rendered appearance, without OCR or document regeneration.

## Three-minute judge navigation

| Start here | What it shows |
| --- | --- |
| [Live demo](https://matra.prince.sh) | Placeholder for the live inspector |
| `matra diagnose sample.pdf --json` | One-command local diagnosis |
| [Evidence index](evidence/INDEX.md) | Stage evidence and verification status |
| [Telemetry analysis](evidence/telemetry/analysis.md) | Honest run metrics and limitations |
| [Limitations](evidence/limitations.md) | Supported and refused cases |
| [Corpus manifest](corpus/manifest.jsonl) | Evaluation corpus provenance |

## Scope and non-goals

| Priority | Scope |
| --- | --- |
| P0 | Embedded `KrutiDev 010` TrueType and Devanagari `Identity-H CIDFontType2` |
| P1 after holdout passes | `DevLys`, `Chanakya`, Tamil `Bamini` |
| Out of scope | Image scans, outlined curves, `CFF CIDFontType0`, digitally signed PDFs, silent heuristic guessing |

Diagnosis is read-only. Repair support is gated on the complete verification contract described in [the specification](docs/SPEC.md).

## Quickstart

```sh
python -m pip install -e '.[dev]'
matra diagnose path/to/document.pdf --json
```
