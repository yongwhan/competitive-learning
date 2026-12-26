#!/usr/bin/env python3
"""Check local Markdown links in the teaching collection."""

from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^\s)]+)\)")


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT)
    broken = []
    for relative in tracked.decode().split("\0"):
        if not relative:
            continue
        page = ROOT / relative
        for reference in LINK.findall(page.read_text(encoding="utf-8")):
            url = urlsplit(reference)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (page.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                broken.append(f"{relative}: {reference}")
    if broken:
        print("Broken local links:\n" + "\n".join(broken), file=sys.stderr)
        return 1
    print("Teaching material links passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
