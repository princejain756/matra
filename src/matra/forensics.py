"""Deterministic, read-only PDF inspection. No repair is performed here."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

import pikepdf
import pymupdf
import pypdfium2
from fontTools.ttLib import TTFont


def _get(obj: Any, key: str, default: Any = None) -> Any:
    try:
        return obj.get(key, default)
    except Exception:
        return default


def _name(value: Any) -> str | None:
    if value is None:
        return None
    try:
        return str(value).lstrip("/")
    except Exception:
        return None


def _object_id(obj: Any) -> str:
    try:
        gen = obj.objgen
        if gen != (0, 0):
            return f"{gen[0]} {gen[1]}"
    except Exception:
        pass
    return f"direct:{id(obj)}"


def _read_stream(stream: Any) -> bytes:
    try:
        return stream.read_bytes()
    except Exception:
        try:
            return bytes(stream)
        except Exception:
            return b""


def _extract_samples(path: Path, sample_chars: int = 300) -> tuple[str, str, str]:
    mu = ""
    pdfium = ""
    poppler = ""
    try:
        with pymupdf.open(path) as doc:
            if len(doc):
                mu = doc[0].get_text()[:sample_chars]
    except Exception:
        pass
    try:
        doc = pypdfium2.PdfDocument(str(path))
        if len(doc):
            page = doc[0]
            textpage = page.get_textpage()
            pdfium = textpage.get_text_range()[:sample_chars]
            textpage.close()
            page.close()
        doc.close()
    except Exception:
        pass
    exe = shutil.which("pdftotext")
    if exe:
        try:
            result = subprocess.run([exe, "-f", "1", "-l", "1", str(path), "-"], capture_output=True, text=True, timeout=10, check=False)
            if result.returncode == 0:
                poppler = result.stdout[:sample_chars]
        except Exception:
            pass
    return mu, pdfium, poppler


def _walk_signature_objects(obj: Any, seen: set[str], found: set[str], depth: int = 0) -> None:
    if depth > 30:
        return
    ident = _object_id(obj)
    if ident in seen:
        return
    seen.add(ident)
    try:
        if isinstance(obj, pikepdf.Dictionary):
            if _name(_get(obj, "/FT")) == "Sig" or _name(_get(obj, "/Type")) == "Sig":
                found.add(ident)
            for _, value in obj.items():
                _walk_signature_objects(value, seen, found, depth + 1)
        elif isinstance(obj, (pikepdf.Array, list, tuple)):
            for value in obj:
                _walk_signature_objects(value, seen, found, depth + 1)
    except Exception:
        return


def diagnose_pdf(pdf_path: str | Path, *, sample_chars: int = 300, dump_streams: bool = False) -> dict[str, Any]:
    """Inspect a PDF without modifying it and return a JSON-serializable report."""
    path = Path(pdf_path)
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    mu_sample, pdfium_sample, poppler_sample = _extract_samples(path, sample_chars)
    fonts: dict[str, dict[str, Any]] = {}
    stream_samples: list[dict[str, Any]] = []
    form_ids: set[str] = set()
    sig_found: set[str] = set()
    sig_reasons: list[str] = []
    page_count = 0
    encrypted = False
    lang = None
    mark_info = False
    struct_tree = False
    classifications: list[str] = []
    blocking: list[str] = []
    try:
        with pikepdf.open(path, password="") as pdf:
            page_count = len(pdf.pages)
            encrypted = bool(pdf.is_encrypted)
            root = pdf.Root
            lang = str(_get(root, "/Lang")) if _get(root, "/Lang") is not None else None
            mark_info = _get(root, "/MarkInfo") is not None
            struct_tree = _get(root, "/StructTreeRoot") is not None
            acro = _get(root, "/AcroForm")
            if acro is not None and int(_get(acro, "/SigFlags", 0) or 0):
                sig_reasons.append("AcroForm SigFlags is set")
            _walk_signature_objects(root, set(), sig_found)
            if sig_found and not sig_reasons:
                sig_reasons.append("Signature field or signature dictionary found")

            def inspect_resources(resources: Any, page_num: int, path_label: tuple[str, ...], visited_forms: set[str]) -> None:
                fonts_dict = _get(resources, "/Font")
                if fonts_dict is not None:
                    try:
                        for resource_name, font in fonts_dict.items():
                            oid = _object_id(font)
                            if oid not in fonts:
                                subtype = _name(_get(font, "/Subtype"))
                                base_font = _name(_get(font, "/BaseFont"))
                                enc = _get(font, "/Encoding")
                                encoding = _name(enc) or ("Dictionary" if enc is not None else None)
                                tu = _get(font, "/ToUnicode")
                                tu_bytes = _read_stream(tu) if tu is not None else b""
                                descs = _get(font, "/FontDescriptor")
                                descendants = _get(font, "/DescendantFonts")
                                descendant = descendants[0] if descendants is not None and len(descendants) else None
                                if descs is None and descendant is not None:
                                    descs = _get(descendant, "/FontDescriptor")
                                desc_subtype = _name(_get(descendant, "/Subtype")) if descendant is not None else None
                                cidmap = _get(descendant, "/CIDToGIDMap") if descendant is not None else None
                                cidmap_type = _name(cidmap) or ("stream" if cidmap is not None else None)
                                embedded_key = next((k for k in ("/FontFile", "/FontFile2", "/FontFile3") if _get(descs, k) is not None), None)
                                embedded = _read_stream(_get(descs, embedded_key)) if embedded_key else b""
                                tables: list[str] = []
                                cmap_platforms: list[str] = []
                                glyph_count = None
                                has_cmap = False
                                if embedded_key == "/FontFile2" and embedded:
                                    try:
                                        tt = TTFont(__import__("io").BytesIO(embedded), lazy=True)
                                        tables = sorted(tt.keys())
                                        has_cmap = "cmap" in tt
                                        if has_cmap:
                                            cmap_platforms = sorted({f"{t.platformID}:{t.platEncID}" for t in tt["cmap"].tables})
                                        glyph_count = tt["maxp"].numGlyphs if "maxp" in tt else None
                                        tt.close()
                                    except Exception:
                                        tables = []
                                low = (base_font or "").lower().replace(" ", "")
                                if "krutidev" in low:
                                    hint, tier = "krutidev_legacy_tt", "A"
                                elif subtype == "Type0" and encoding == "Identity-H" and desc_subtype == "CIDFontType2":
                                    hint, tier = "devanagari_identity_h_tt", "B"
                                elif desc_subtype == "CIDFontType0" or subtype == "Type0" and desc_subtype == "CIDFontType0":
                                    hint, tier = "cff_unsupported", "R"
                                elif tu_bytes or subtype == "Type1" and base_font in {"Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique", "Times-Roman", "Times-Bold", "Times-Italic", "Times-BoldItalic", "Times-BoldItalic", "Courier", "Courier-Bold", "Courier-Oblique", "Courier-BoldOblique", "Symbol", "ZapfDingbats"}:
                                    hint, tier = "clean_unicode", "A"
                                elif not embedded:
                                    hint, tier = "unembedded_or_outlined", "R"
                                else:
                                    hint, tier = "other_ambiguous", "R"
                                fonts[oid] = {"resource_names": [], "obj_id": oid, "pages": [], "subtype": subtype,
                                    "base_font": base_font, "encoding": encoding, "has_to_unicode": bool(tu_bytes),
                                    "to_unicode_bytes": len(tu_bytes), "descendant_subtype": desc_subtype,
                                    "cid_to_gid_map_type": cidmap_type, "embedded_stream_key": embedded_key.lstrip("/") if embedded_key else None,
                                    "embedded_font_sha256": hashlib.sha256(embedded).hexdigest() if embedded else None,
                                    "embedded_font_bytes": len(embedded) if embedded else 0, "tt_tables": tables,
                                    "has_cmap": has_cmap, "cmap_platforms": cmap_platforms, "glyph_count": glyph_count,
                                    "classification_hint": hint, "recommended_tier_hint": tier}
                            entry = fonts[oid]
                            name = str(resource_name).lstrip("/")
                            if name not in entry["resource_names"]:
                                entry["resource_names"].append(name)
                            if page_num not in entry["pages"]:
                                entry["pages"].append(page_num)
                    except Exception:
                        pass
                xobjects = _get(resources, "/XObject")
                if xobjects is not None:
                    try:
                        for name, xo in xobjects.items():
                            if _name(_get(xo, "/Subtype")) != "Form":
                                continue
                            form_ids.add(_object_id(xo))
                            fid = _object_id(xo)
                            if fid in visited_forms:
                                continue
                            visited_forms.add(fid)
                            inspect_resources(_get(xo, "/Resources", resources), page_num, path_label + (str(name).lstrip("/"),), visited_forms)
                    except Exception:
                        pass

            for page_idx, page in enumerate(pdf.pages):
                inspect_resources(_get(page, "/Resources"), page_idx + 1, (), set())
                if dump_streams and page_idx == 0:
                    try:
                        for operands, operator in list(pikepdf.parse_content_stream(page))[:120]:
                            op = str(operator)
                            if op in {"Tj", "TJ", "'", '"', "Tf", "Td", "TD", "Tm", "T*", "BT", "ET"}:
                                stream_samples.append({"operator": op, "operands": [str(x) for x in operands]})
                    except Exception as exc:
                        stream_samples.append({"error": f"content stream parse failed: {type(exc).__name__}"})
    except Exception as exc:
        blocking.append(f"PDF could not be safely parsed: {type(exc).__name__}: {exc}")
        if "password" in str(exc).lower() or "encrypt" in str(exc).lower():
            encrypted = True

    devanagari = sum(1 for c in mu_sample if "\u0900" <= c <= "\u097f")
    letters = sum(1 for c in mu_sample if c.isalpha())
    ratio = round(devanagari / max(letters, 1), 4)
    latin_suspicion = any("krutidev" in str(f["base_font"]).lower() or "devlys" in str(f["base_font"]).lower() for f in fonts.values()) and devanagari == 0 and any(c.isascii() and c.isalpha() for c in mu_sample)
    hints = {f["classification_hint"] for f in fonts.values()}
    if "cff_unsupported" in hints:
        classification = "cff_unsupported"
        blocking.append("CFF CIDFontType0 is outside the supported boundary")
    elif sig_found or sig_reasons:
        classification = "signed_diagnose_only"
        blocking.append("Signed PDFs are diagnose-only")
    elif "krutidev_legacy_tt" in hints and "devanagari_identity_h_tt" in hints:
        classification = "mixed_supported_devanagari"
    elif "krutidev_legacy_tt" in hints:
        classification = "krutidev_legacy_tt"
    elif "devanagari_identity_h_tt" in hints:
        classification = "devanagari_identity_h_tt"
    elif hints and hints <= {"clean_unicode"}:
        classification = "clean_unicode"
    elif not fonts or "unembedded_or_outlined" in hints:
        classification = "unembedded_or_outlined"
    else:
        classification = "other_ambiguous"
    supported = classification in {"krutidev_legacy_tt", "devanagari_identity_h_tt", "mixed_supported_devanagari"} and not blocking
    if encrypted:
        blocking.append("Encrypted PDF cannot be processed without an explicit password workflow")
        supported = False
    return {"schema_version": "1.0.0", "file": {"path": path.name, "sha256": sha, "byte_size": len(raw), "page_count": page_count, "is_encrypted": encrypted},
        "signatures": {"has_signature": bool(sig_found or sig_reasons), "sig_count": len(sig_found), "sig_reasons": sig_reasons},
        "structure": {"lang": lang, "has_mark_info": mark_info, "has_struct_tree_root": struct_tree, "form_xobject_count": len(form_ids)},
        "fonts": sorted(fonts.values(), key=lambda f: (f["pages"], f["obj_id"])),
        "classification": {"diagnosis": classification, "supported_p0": supported, "blocking_reasons": blocking},
        "extraction_samples": {"pymupdf_page1_sample": mu_sample, "pypdfium2_page1_sample": pdfium_sample, "pdftotext_page1_sample": poppler_sample,
            "devanagari_unicode_char_ratio": ratio, "latin_ascii_in_devanagari_font_suspicion": bool(latin_suspicion)},
        **({"stream_samples": stream_samples} if dump_streams else {})}
