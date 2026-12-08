#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
CATALOG = PROJECT / "components.json"
RENDERER = PROJECT / "frontend" / "src" / "components" / "DemoRenderer.vue"
OUTPUT = PROJECT / "component-audit.json"
DEMOS = PROJECT / "backend" / "app" / "component-demos"
OFFICIAL_RENDERER = PROJECT / "frontend" / "src" / "components" / "OfficialDemoRenderer.vue"
DEMO_SYNC = PROJECT / "scripts" / "sync_nuxt_ui_demos.py"
GENERATED = PROJECT / "frontend" / "src" / "generated" / "nuxt-ui-examples"


def source_path(item: dict[str, str]) -> str:
    if item.get("source_path"):
        return item["source_path"]
    category, name = item["category"], item["name"]
    if category == "Content":
        return f"src/runtime/components/content/{name}.vue"
    if category == "Color Mode":
        return f"src/runtime/components/color-mode/{name}.vue"
    if category == "i18n":
        return f"src/runtime/components/locale/{name}.vue"
    return f"src/runtime/components/{name}.vue"


def main() -> int:
    items = json.loads(CATALOG.read_text())
    renderer = RENDERER.read_text()
    mapped = set(re.findall(r"name==='([^']+)'", renderer))
    names = [item["name"] for item in items]
    slugs = [item["slug"] for item in items]
    errors: list[str] = []
    if items != json.loads((PROJECT / "backend/app/components.json").read_text()):
        errors.append("Backend catalog differs from component inventory")
    if len(names) != len(set(names)):
        errors.append("duplicate component names")
    if len(slugs) != len(set(slugs)):
        errors.append("duplicate component slugs")
    missing = sorted(set(names) - mapped)
    if missing:
        errors.append(f"missing live demo renderers: {', '.join(missing)}")

    configured_demos = {p.stem: json.loads(p.read_text()) for p in DEMOS.glob("*.json")}
    missing_demo_catalog = sorted(set(slugs) - set(configured_demos))
    if missing_demo_catalog:
        errors.append(f"missing demo catalog entries: {', '.join(missing_demo_catalog)}")
    table_demos = configured_demos.get("table", [])
    accordion_demos = configured_demos.get("accordion", [])
    if len(table_demos) < 30:
        errors.append(f"Table demo coverage incomplete: expected at least 30, found {len(table_demos)}")
    if len(accordion_demos) < 13:
        errors.append(f"Accordion demo coverage incomplete: expected at least 13, found {len(accordion_demos)}")
    accordion_renderer = PROJECT / "frontend" / "src" / "components" / "AccordionDemoRenderer.vue"
    if not accordion_renderer.exists() or "useSortable" not in accordion_renderer.read_text():
        errors.append("Accordion drag-and-drop renderer is missing the official useSortable implementation")
    duplicate_demo_ids = []
    for slug, demos in configured_demos.items():
        ids = [demo.get("id") for demo in demos]
        if len(ids) != len(set(ids)):
            duplicate_demo_ids.append(slug)
    if duplicate_demo_ids:
        errors.append(f"duplicate demo ids: {', '.join(sorted(duplicate_demo_ids))}")

    official_renderer_text = OFFICIAL_RENDERER.read_text() if OFFICIAL_RENDERER.exists() else ""
    if "import.meta.glob('../generated/nuxt-ui-examples/**/*.vue')" not in official_renderer_text:
        errors.append("official source-backed demo renderer is missing")
    sync_text = DEMO_SYNC.read_text() if DEMO_SYNC.exists() else ""
    for marker in ("add_vue_imports", "generate_component_code_sfc", "audit_generated_source"):
        if marker not in sync_text:
            errors.append(f"demo sync source-fidelity stage missing: {marker}")

    source_backed = 0
    warning_demos = []
    fatal_demo_statuses = []
    generated_missing = []
    for slug, demos in configured_demos.items():
        for demo in demos:
            status = demo.get("runtime_status")
            if status == "SOURCE BACKED":
                source_backed += 1
                rel = demo.get("generated_component")
                if rel and not (GENERATED / rel).exists():
                    generated_missing.append(f"{slug}/{demo.get('id')}")
            elif status in {"ADAPTER REQUIRED", "SOURCE UNAVAILABLE", "SOURCE MISSING"}:
                warning_demos.append(f"{slug}/{demo.get('id')}:{status}")
            elif status in {"GENERATION FAILED", "BROKEN", "NOT RUNNABLE"}:
                fatal_demo_statuses.append(f"{slug}/{demo.get('id')}:{status}")
    if fatal_demo_statuses:
        errors.append("non-working synchronized demos: " + ", ".join(fatal_demo_statuses[:20]))
    if generated_missing:
        errors.append("generated demo files missing: " + ", ".join(generated_missing[:20]))

    rows = []
    for item in items:
        path = source_path(item)
        rows.append({**item,
            "docs_url": f"https://ui.nuxt.com/docs/components/{item['slug']}",
            "github_url": f"https://github.com/nuxt/ui/blob/v4.13.1/{path}",
            "source_path": path,
            "live_demo": item["name"] in mapped,
            "demo_count": len(configured_demos.get(item["slug"], [])) or 1,
        })
    OUTPUT.write_text(json.dumps({"count": len(rows), "items": rows}, indent=2) + "\n")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    total_demos = sum(len(configured_demos.get(item["slug"], [])) or 1 for item in items)
    print(f"Component audit OK: {len(rows)}/{len(rows)} components; {total_demos} catalog demos; {source_backed} source-backed generated demos; Table {len(table_demos)}; Accordion {len(accordion_demos)}")
    if warning_demos:
        print("Component audit warnings: " + ", ".join(warning_demos[:20]))
    print(f"Audit matrix: {OUTPUT.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
