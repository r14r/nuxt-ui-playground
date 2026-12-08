#!/usr/bin/env python3
"""Synchronize ROOT/.env from current/.env.example without overwriting custom values.

Contract:
- this script lives in ROOT/current/scripts after update-cli sync
- release/project ZIP contains no runtime .env
- persistent configuration lives in ROOT/.env
"""
from __future__ import annotations

from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent
ENV = ROOT / ".env"
EXAMPLE = PROJECT / ".env.example"
VERSION_FILE = PROJECT / "VERSION"

MIGRATIONS = {
    "FRONTEND_PORT": {"58000": "58000"},
    "BACKEND_PORT": {"58001": "58100"},
    "OLLAMA_PORT": {"58002": "58434"},
    "OPENWEBUI_PORT": {"58003": "58010"},
    "LIBRECHAT_PORT": {"58004": "58020"},
    "OLLAMA_MODELS": {
        "llama3.2:1b": '"codellama:latest deepseek-r1:latest gemma3:1b gemma3:4b gemma4:e2b gemma4:latest llama3.2:1b mistral-nemo:latest mistral:latest phi4-mini-reasoning:latest phi4-mini:latest phi4-reasoning:latest qwen3.8:latest"',
        '"llama3.2:1b"': '"codellama:latest deepseek-r1:latest gemma3:1b gemma3:4b gemma4:e2b gemma4:latest llama3.2:1b mistral-nemo:latest mistral:latest phi4-mini-reasoning:latest phi4-mini:latest phi4-reasoning:latest qwen3.8:latest"',
    },
}


def parse_values(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def main() -> None:
    if not EXAMPLE.exists():
        raise SystemExit(f".env.example is missing: {EXAMPLE}")

    defaults = parse_values(EXAMPLE.read_text())
    if VERSION_FILE.exists():
        defaults["APP_VERSION"] = VERSION_FILE.read_text().strip()

    if not ENV.exists():
        text = EXAMPLE.read_text()
        if defaults.get("APP_VERSION"):
            lines = []
            replaced = False
            for line in text.splitlines():
                if line.startswith("APP_VERSION="):
                    lines.append(f"APP_VERSION={defaults['APP_VERSION']}")
                    replaced = True
                else:
                    lines.append(line)
            if not replaced:
                lines.insert(0, f"APP_VERSION={defaults['APP_VERSION']}")
            text = "\n".join(lines).rstrip() + "\n"
        ENV.write_text(text)
        print(f"Created persistent environment: {ENV}")
        return

    current_text = ENV.read_text()
    current = parse_values(current_text)
    lines = current_text.splitlines()
    changed = False

    for i, line in enumerate(lines):
        if not line.strip() or line.lstrip().startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value_stripped = value.strip()

        if key == "APP_VERSION" and defaults.get("APP_VERSION") and value_stripped != defaults["APP_VERSION"]:
            lines[i] = f"APP_VERSION={defaults['APP_VERSION']}"
            current[key] = defaults["APP_VERSION"]
            print(f"Updated APP_VERSION: {value_stripped} -> {defaults['APP_VERSION']}")
            changed = True
            continue

        migration = MIGRATIONS.get(key, {})
        if value_stripped in migration and migration[value_stripped] != value_stripped:
            lines[i] = f"{key}={migration[value_stripped]}"
            current[key] = migration[value_stripped]
            print(f"Migrated {key}: {value_stripped} -> {migration[value_stripped]}")
            changed = True

    missing = [key for key in defaults if key not in current]
    if missing:
        if lines and lines[-1] != "":
            lines.append("")
        lines.append("# Added automatically from current/.env.example")
        for key in missing:
            lines.append(f"{key}={defaults[key]}")
            print(f"Added missing {key}")
        changed = True

    if changed:
        ENV.write_text("\n".join(lines).rstrip() + "\n")
    else:
        print(f"Keeping persistent {ENV}; no migration required")


if __name__ == "__main__":
    main()
