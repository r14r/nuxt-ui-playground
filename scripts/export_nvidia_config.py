#!/usr/bin/env python3
"""Create persistent ROOT/config/nvidia-config.json using nvidia-cli."""
from __future__ import annotations
import shutil
import subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent
OUT = ROOT / 'config' / 'nvidia-config.json'
OUT.parent.mkdir(parents=True, exist_ok=True)

if not shutil.which('nvidia-cli'):
    if OUT.exists():
        print(f'nvidia-cli not found; preserving existing {OUT}')
        raise SystemExit(0)
    print('nvidia-cli not found; NVIDIA config was not created')
    raise SystemExit(0)

cmd = [
    'nvidia-cli', 'models', '--list', '--details', '--with-api-key',
    '--json', '--save', str(OUT),
]
proc = subprocess.run(cmd, text=True)
if proc.returncode != 0:
    raise SystemExit(proc.returncode)
if not OUT.exists():
    raise SystemExit(f'nvidia-cli completed without creating {OUT}')
try:
    OUT.chmod(0o600)
except OSError:
    pass
print(f'NVIDIA config created: {OUT}')
