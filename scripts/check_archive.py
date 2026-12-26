#!/usr/bin/env python3
"""Run the archive compatibility checks with the released baselines."""

import argparse
from pathlib import Path
import subprocess
import sys


SCRIPTS = Path(__file__).resolve().parent
MARKDOWN_BASELINE = "567e2f31107757551975958f3be53c40bb4fe7ac"
PDF_BASELINE = "0807d38c44e5d66f0ba436d44bde619d293867da"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", action="store_true", help="check PDFs inside the slide toolchain")
    args = parser.parse_args()
    if args.pdfs:
        checks = (("check_accessible_slides.py", "--preserve-from", PDF_BASELINE),)
    else:
        checks = (("check_links.py", "--preserve-from", MARKDOWN_BASELINE),
                  ("sync_legacy_files.py", "--check"))
    for script, *flags in checks:
        completed = subprocess.run([sys.executable, str(SCRIPTS / script), *flags])
        if completed.returncode:
            return completed.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
