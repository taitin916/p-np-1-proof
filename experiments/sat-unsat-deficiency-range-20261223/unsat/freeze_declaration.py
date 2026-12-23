#!/usr/bin/env python3
"""Freeze section 1 (the declaration) of a session report before any run.

    python3 freeze_declaration.py SESSION.md          # freeze: writes DECLARATION.lock
    python3 freeze_declaration.py SESSION.md --check  # check: has section 1 changed?

The fingerprint covers only the text of section 1, from its heading to the
next '---' line, so the result sections can be filled in afterwards.
"""
import datetime
import hashlib
import sys
from pathlib import Path

HEAD = "## 1. Declaration"


def declaration(text):
    start = text.find(HEAD)
    if start < 0:
        sys.exit(f"no '{HEAD}' section found")
    end = text.find("\n---", start)
    return text[start:end if end > 0 else None].strip()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    report = Path(sys.argv[1])
    lock = report.with_name("DECLARATION.lock")
    block = declaration(report.read_text(encoding="utf-8"))
    if "<" in block and ">" in block:
        sys.exit("section 1 still has <placeholders>: fill every line before freezing")
    digest = hashlib.sha256(block.encode("utf-8")).hexdigest()

    if "--check" in sys.argv:
        if not lock.exists():
            sys.exit("no DECLARATION.lock: the declaration was never frozen")
        frozen = dict(line.split(": ", 1) for line in lock.read_text().splitlines() if ": " in line)
        if frozen.get("sha256") == digest:
            print(f"OK: declaration unchanged since {frozen.get('frozen_utc')}")
        else:
            sys.exit("CHANGED: section 1 differs from the frozen declaration; report this as a new session")
        return

    if lock.exists():
        sys.exit("DECLARATION.lock already exists: a frozen declaration is not overwritten")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lock.write_text(f"report: {report.name}\nfrozen_utc: {now}\nsha256: {digest}\n", encoding="utf-8")
    print(f"frozen {report.name} at {now}\nsha256 {digest}")


if __name__ == "__main__":
    main()
