#!/usr/bin/env python3
"""Validate persistent ROOT/data and detect legacy storage.

The release is installed at ROOT/current. Persistent data lives at ROOT/data and is
referenced by docker-compose.yaml through DATA_DIR=../data.

This module never migrates or copies data. `migration-check` only detects legacy
local directories or historical Docker named volumes and reports whether a manual
migration may be required.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent
ENV_FILE = ROOT / ".env"


def env_value(key: str, default: str) -> str:
    if not ENV_FILE.exists():
        return default
    for raw in ENV_FILE.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip() == key:
            return value.strip().strip('"').strip("'") or default
    return default


def resolve_data_root() -> Path:
    configured = Path(env_value("DATA_DIR", "../data"))
    if configured.is_absolute():
        return configured.resolve()
    return (PROJECT / configured).resolve()


DATA = resolve_data_root()
DATA_DIRS = [
    DATA / "ollama",
    DATA / "openwebui",
    DATA / "mongodb",
    DATA / "librechat" / "images",
    DATA / "librechat" / "uploads",
    DATA / "librechat" / "logs",
    DATA / "app" / "mail",
    DATA / "app" / "rag",
    DATA / "app" / "ai-jobs",
]

# Local directories used by pre-v0.6.5 layouts. They are copied only when the
# corresponding ROOT/data target is empty. Sources are preserved for rollback.
LEGACY_LOCAL_DIRS = {
    DATA / "ollama": [PROJECT / "data" / "ollama"],
    DATA / "openwebui": [PROJECT / "data" / "openwebui"],
    DATA / "mongodb": [PROJECT / "data" / "mongodb"],
    DATA / "librechat" / "images": [PROJECT / "data" / "librechat" / "images"],
    DATA / "librechat" / "uploads": [PROJECT / "data" / "librechat" / "uploads"],
    DATA / "librechat" / "logs": [PROJECT / "data" / "librechat" / "logs"],
    DATA / "app" / "mail": [PROJECT / "data" / "app" / "mail"],
    DATA / "app" / "rag": [PROJECT / "data" / "app" / "rag"],
}

LEGACY_VOLUMES = {
    DATA / "ollama": ["nuxtui-lab_ollama_data", "nuxt-lab_ollama_data", "current_ollama_data"],
    DATA / "openwebui": ["nuxtui-lab_openwebui_data", "nuxt-lab_openwebui_data", "current_openwebui_data"],
    DATA / "mongodb": ["nuxtui-lab_librechat_mongodb_data", "nuxt-lab_librechat_mongodb_data", "current_librechat_mongodb_data"],
    DATA / "librechat" / "images": ["nuxtui-lab_librechat_images", "nuxt-lab_librechat_images", "current_librechat_images"],
    DATA / "librechat" / "uploads": ["nuxtui-lab_librechat_uploads", "nuxt-lab_librechat_uploads", "current_librechat_uploads"],
    DATA / "librechat" / "logs": ["nuxtui-lab_librechat_logs", "nuxt-lab_librechat_logs", "current_librechat_logs"],
}

KNOWN_CONTAINERS = [
    "nuxtui-lab-frontend", "nuxtui-lab-backend", "nuxtui-lab-ollama",
    "nuxtui-lab-ollama-init", "nuxtui-lab-openwebui", "nuxtui-lab-librechat",
    "nuxtui-lab-librechat-mongodb",
]


def meaningful_entries(path: Path) -> list[Path]:
    return [] if not path.exists() else [p for p in path.iterdir() if p.name != ".gitkeep"]


def docker_available() -> bool:
    return shutil.which("docker") is not None


def existing_docker_volumes() -> set[str]:
    """Return Docker volume names with one best-effort, read-only daemon call.

    Legacy-volume discovery is diagnostic only and must never block setup. A Docker
    Desktop daemon that is starting, stopped, or otherwise unresponsive is therefore
    treated like "no legacy volumes discovered".
    """
    if not docker_available():
        return set()
    try:
        result = subprocess.run(
            ["docker", "volume", "ls", "--format", "{{.Name}}"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
            timeout=10,
        )
    except subprocess.TimeoutExpired:
        print("WARNING: Docker did not respond within 10s; legacy named-volume check skipped.")
        return set()
    except OSError as exc:
        print(f"WARNING: Docker volume check unavailable ({exc}); legacy named-volume check skipped.")
        return set()

    if result.returncode != 0:
        detail = (result.stderr or "").strip().splitlines()
        suffix = f" ({detail[-1]})" if detail else ""
        print(f"WARNING: Docker volume check failed{suffix}; legacy named-volume check skipped.")
        return set()
    return {line.strip() for line in result.stdout.splitlines() if line.strip()}


def first_existing_volume(candidates: list[str], existing: set[str]) -> str | None:
    return next((name for name in candidates if name in existing), None)


def first_existing_local_dir(candidates: list[Path]) -> Path | None:
    return next((path for path in candidates if meaningful_entries(path)), None)


def ensure_dirs() -> None:
    for path in DATA_DIRS:
        path.mkdir(parents=True, exist_ok=True)


def check() -> int:
    ensure_dirs()
    print(f"Project directory: {PROJECT}")
    print(f"Persistent data root: {DATA}")
    expected = (ROOT / "data").resolve()
    if env_value("DATA_DIR", "../data") == "../data" and DATA != expected:
        raise SystemExit(f"DATA_DIR contract violation: expected {expected}, got {DATA}")
    for path in DATA_DIRS:
        print(f"  {path}: {'data present' if meaningful_entries(path) else 'empty/ready'}")
    return 0


def discover_legacy_migrations() -> tuple[list[tuple[Path, Path]], list[tuple[str, Path]]]:
    """Return local-directory and named-volume migrations that are actually needed."""
    local_pending: list[tuple[Path, Path]] = []
    volume_pending: list[tuple[str, Path]] = []

    # Existing ROOT/data always wins. Never merge legacy storage into a populated target.
    for destination, candidates in LEGACY_LOCAL_DIRS.items():
        if meaningful_entries(destination):
            continue
        source = first_existing_local_dir(candidates)
        if source and source.resolve() != destination.resolve():
            local_pending.append((source, destination))

    # Only inspect Docker volumes if Docker is available. A current/fresh install needs
    # no Docker invocation here at all when there are no historical volumes.
    if docker_available():
        existing_volumes = existing_docker_volumes()
        local_destinations = {destination for _, destination in local_pending}
        for destination, candidates in LEGACY_VOLUMES.items():
            if destination in local_destinations or meaningful_entries(destination):
                continue
            volume = first_existing_volume(candidates, existing_volumes)
            if volume:
                volume_pending.append((volume, destination))

    return local_pending, volume_pending


def migration_check() -> int:
    """Report pending legacy storage migrations without modifying any data."""
    local_pending, volume_pending = discover_legacy_migrations()

    if not local_pending and not volume_pending:
        print("No legacy data migration required.")
        return 0

    print("Legacy data migration may be required.")
    print("No data was copied or modified.")
    if local_pending:
        print("Legacy local directories detected:")
        for source, destination in local_pending:
            print(f"  {source} -> {destination}")
    if volume_pending:
        print("Legacy Docker named volumes detected:")
        for volume, destination in volume_pending:
            print(f"  {volume} -> {destination}")
    print("Review the legacy data and migrate it manually before deleting the old source.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["check", "migration-check"])
    args = parser.parse_args()
    return check() if args.command == "check" else migration_check()


if __name__ == "__main__":
    raise SystemExit(main())
