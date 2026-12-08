#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = [ROOT / 'frontend' / 'src', ROOT / 'backend' / 'app']
CONSOLE_RE = re.compile(r"console\.(?:log|info|debug|warn|error)\s*\(", re.IGNORECASE)
STATUS_RE = re.compile(r"\b(?:START|END)\b", re.IGNORECASE)
EXTENSIONS = {'.vue', '.ts', '.js', '.tsx', '.jsx', '.py'}

violations: list[str] = []
for base in TARGETS:
    if not base.exists():
        continue
    for path in base.rglob('*'):
        if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        for line_no, line in enumerate(path.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
            if CONSOLE_RE.search(line) and STATUS_RE.search(line):
                violations.append(f"{path.relative_to(ROOT)}:{line_no}: {line.strip()}")

if violations:
    print('Console status log audit FAILED. Remove START/END console status messages:')
    for item in violations:
        print(f'  {item}')
    raise SystemExit(1)

print('Console status log audit OK: no START/END console status messages found.')
