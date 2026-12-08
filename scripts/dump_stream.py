#!/usr/bin/env python3
"""Print a deterministic forensic report with text stream samples."""
import argparse
import json
from pathlib import Path

from matra.forensics import diagnose_pdf


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    print(json.dumps(diagnose_pdf(args.pdf, dump_streams=True), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
