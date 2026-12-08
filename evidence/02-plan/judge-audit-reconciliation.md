# Round 5 Judge Audit Reconciliation

Date: 2026-12-08  
Decision: **FIX-FIRST (Retain Matra under a bounded 48-hour Go/No-Go falsification gate, Dec 8 to Dec 10, 2026)**

## Sources Reviewed

1. **ChatGPT `6.2 Extra High`** (Round 5 full 38 KB rubric audit, `council/round5_matra_rubric_chatgpt_high.md`):
   - Current evidence-backed score on Dec 8 (pre-implementation packet): `27/100` (`Lifecycle 10/30`, `Codex Fit 6/25`, `Model Discipline 3/20`, `Engineering Craft 0/15`, `Problem & Originality 8/10`).
   - Conditional 1st-place target once shipped and empirically verified: `96/100` (`29/30`, `24/25`, `19/20`, `15/15`, `9/10`).
   - Pivot verdict: **FIX-FIRST. Retain Matra.** Do not commit the full month blindly before passing the Dec 10 falsification gate.
2. **Gemini `4 Neon High` (`Extra thorough`)** (`council/round5_matra_rubric_neon_high.md`):
   - Tested across both signed-in Ultra accounts (`u/4` `zzz07822996830@gmail.com` and `u/2` `sanyeinstasan@gmail.com`, `u/0..11` confirmed no other Ultra slots). All three invocations returned upstream Gemini error messages (`"I seem to be encountering an error..."` / `"I'm having a hard time fulfilling your request..."`).
   - Historical reference retained from Round 4 (`Gemini 4 Carbon High`, `council/round4_matra_carbon_high.md`): `Matra` scored `91/100` over `Tapdead` (`71/100`) based on stronger problem differentiation, objective verification oracle, and `0` issue hits for mobile tap-target confusion across major OSS repos.

## Mandatory Engineering Upgrades Locked Into Stage 02+

1. **Product Framing & Honest Claims**:
   - Name & subtitle: `Matra: Verified Unicode Repair for Broken Indic PDFs`.
   - Output suffix: `<name>.repaired.pdf` (never claim digital signatures survive rewrites or imply full PDF/UA conformance from `/ActualText` + `/Lang`).
   - Replace unverified social-post corpus stats (`1,272/1,308`) with Matra's own reproducible wild corpus audit (`evidence/01-understand/wild-corpus-forensics.md` + `corpus/manifest.jsonl`).
2. **Fail-Closed Architecture (`Accept = S & U & G & V & X & P`)**:
   - Replace regex content-stream patching with `GlyphEvent` + `SemanticCluster` IR (`src/matra/ir.py`) and Minimal-Rewrite Tiers `A` (`/ToUnicode`), `B` (CID aliases), `C` (controlled `TJ` rewrite + `/ActualText`), `R` (diagnostic refusal).
   - Abstain cleanly (`Tier R`) on signed documents (`/Type /Sig`), `CFF CIDFontType0`, unembedded/outlined glyphs, and ambiguous glyph semantics (`0` silent corruption).
3. **Hard P0 Scope Order**:
   - P0 mandatory: (1) Embedded `KrutiDev 010` TrueType AND (2) Devanagari `Identity-H` (`CIDFontType2`).
   - Defer `DevLys`, `Chanakya`, and Tamil `Bamini` until P0 passes the locked holdout suite.
4. **7-Gate CI Verification Matrix (`G0` to `G6`) & Architecture Ablation**:
   - Expand `pdf.js` verification beyond `getTextContent()` string equality to browser-level native Ctrl+F highlight geometry, selection bounding boxes, and copy-paste (`G4`), following verified upstream findings in `mozilla/pdf.js#12237`, `#21890`, and `#22695`.
   - Benchmark Full Matra against Original PDF, legacy text-only decoder, `/ToUnicode` only, `/ActualText` only, CID aliasing without logical reordering, and OCR searchable PDF.
5. **Authentic Codex Capabilities (75% of Rubric) & Controlled Effort Study**:
   - Layered `AGENTS.md` with `## Code Review Rules` proven across `>= 6` PRs via `@codex review`.
   - Four repo-local skills under `.agents/skills/` (`pdf-forensic-dump`, `akshara-tj-verifier`, `four-viewer-matrix`, `failure-minimizer`).
   - Narrow read-only `Matra Forensics MCP` server proven in actual Codex bug-fix traces.
   - Real parallel worktrees keeping implementation and oracle tests independent.
   - Controlled reasoning-effort evaluation (`18` tasks x `3` efforts, repeated after Dec 11 `Go` -> `Plus` upgrade) logged honestly in `evidence/telemetry/model-runs.jsonl` with zero fabricated fields.
