import hashlib
import json
import subprocess
import sys

import pikepdf
from pikepdf import Name
from click.testing import CliRunner

from matra.cli import main
from matra.forensics import diagnose_pdf


def pdf_base(path):
    pdf = pikepdf.Pdf.new()
    page = pdf.add_blank_page()
    page.obj.Resources = pikepdf.Dictionary()
    pdf.save(path)
    pdf.close()


def test_clean_type1_pdf_and_cli(tmp_path):
    path = tmp_path / "clean.pdf"
    pdf_base(path)
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        font = pdf.make_indirect(pikepdf.Dictionary(Type=Name.Font, Subtype=Name.Type1, BaseFont=Name.Helvetica, Encoding=Name.WinAnsiEncoding))
        pdf.pages[0].obj.Resources = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font))
        pdf.save(path)
    result = diagnose_pdf(path)
    assert result["classification"]["diagnosis"] == "clean_unicode"
    assert result["file"]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    cli = CliRunner().invoke(main, ["diagnose", str(path), "--json"])
    assert cli.exit_code == 0
    assert json.loads(cli.output)["schema_version"] == "1.0.0"


def test_signature_detection(tmp_path):
    path = tmp_path / "signed.pdf"
    pdf_base(path)
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        sig = pdf.make_indirect(pikepdf.Dictionary(Type=Name.Sig))
        field = pdf.make_indirect(pikepdf.Dictionary(FT=Name.Sig, T="Signature1", V=sig))
        pdf.Root.AcroForm = pikepdf.Dictionary(SigFlags=3, Fields=pikepdf.Array([field]))
        pdf.save(path)
    result = diagnose_pdf(path)
    assert result["signatures"]["has_signature"] is True
    assert result["classification"]["diagnosis"] == "signed_diagnose_only"


def test_krutidev_embedded_font_hash(tmp_path):
    path = tmp_path / "legacy.pdf"
    pdf_base(path)
    data = b"simulated-font-bytes"
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        stream = pdf.make_stream(data)
        descriptor = pikepdf.Dictionary(Type=Name.FontDescriptor, FontName=Name("/ABCDE+KrutiDev010"), FontFile2=stream)
        font = pdf.make_indirect(pikepdf.Dictionary(Type=Name.Font, Subtype=Name.TrueType, BaseFont=Name("/ABCDE+KrutiDev010"), FontDescriptor=descriptor))
        pdf.pages[0].obj.Resources = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font))
        pdf.save(path)
    result = diagnose_pdf(path)
    assert result["classification"]["diagnosis"] == "krutidev_legacy_tt"
    assert result["fonts"][0]["embedded_font_sha256"] == hashlib.sha256(data).hexdigest()
    assert result["fonts"][0]["tt_tables"] == []


def test_cff_cidfont_is_unsupported(tmp_path):
    path = tmp_path / "cff.pdf"
    pdf_base(path)
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        descendant = pdf.make_indirect(pikepdf.Dictionary(Type=Name.Font, Subtype=Name.CIDFontType0, BaseFont=Name.Example))
        font = pdf.make_indirect(pikepdf.Dictionary(Type=Name.Font, Subtype=Name.Type0, BaseFont=Name.Example, Encoding=Name.IdentityH, DescendantFonts=pikepdf.Array([descendant])))
        pdf.pages[0].obj.Resources = pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font))
        pdf.save(path)
    result = diagnose_pdf(path)
    assert result["classification"]["diagnosis"] == "cff_unsupported"
    assert result["classification"]["supported_p0"] is False


def test_dump_stream_script_outputs_json(tmp_path):
    path = tmp_path / "input.pdf"
    pdf_base(path)
    proc = subprocess.run([sys.executable, "scripts/dump_stream.py", str(path)], text=True, capture_output=True, check=False)
    assert proc.returncode == 0, proc.stderr
    assert "stream_samples" in json.loads(proc.stdout)
