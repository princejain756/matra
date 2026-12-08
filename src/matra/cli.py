"""Command line interface for Matra."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import click

from .forensics import diagnose_pdf


@click.group()
def main() -> None:
    """Inspect supported Indic PDF structures."""


@main.command("diagnose")
@click.argument("pdf_path", type=click.Path(path_type=Path, exists=True, dir_okay=False), required=False)
@click.option("--json", "json_output", is_flag=True, help="Emit machine-readable JSON.")
@click.option("--dump-streams", is_flag=True, help="Include first-page text operators.")
@click.option("-o", "output", type=click.Path(path_type=Path), help="Write report to this path.")
def diagnose(pdf_path: Path | None, json_output: bool, dump_streams: bool, output: Path | None) -> None:
    """Read-only forensic diagnosis for PDF_PATH."""
    if pdf_path is None:
        click.echo("Usage: matra diagnose PDF_PATH [--json] [--dump-streams] [-o OUTPUT]", err=True)
        raise click.exceptions.Exit(2)
    try:
        report = diagnose_pdf(pdf_path, dump_streams=dump_streams)
        rendered = json.dumps(report, ensure_ascii=False, indent=2) if json_output or output else json.dumps(report, ensure_ascii=False, indent=2)
        if output:
            output.write_text(rendered + "\n", encoding="utf-8")
        else:
            click.echo(rendered)
    except (OSError, ValueError) as exc:
        click.echo(f"matra: {exc}", err=True)
        raise click.exceptions.Exit(1) from exc


if __name__ == "__main__":
    main()
