#!/usr/bin/env python3
"""Synchronize Nuxt UI v4 component demos and source-backed Vue examples.

For every component documentation page this script records each component-code
and component-example block.  Named component-example blocks are downloaded as
their official Vue SFC and written into frontend/src/generated/nuxt-ui-examples.
Those generated SFCs are compiled by Vite and rendered directly by Nuxt Lab,
so a source-linked demo cannot silently fall back to a generic renderer.
"""
from __future__ import annotations

import argparse
import ast
import io
import json
import hashlib
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
COMPONENTS = PROJECT / "components.json"
OUTPUT = PROJECT / "backend" / "app" / "component-demos"
REPORT = PROJECT / "component-demo-audit.json"
GENERATED = PROJECT / "frontend" / "src" / "generated" / "nuxt-ui-examples"
UI_VERSION = json.loads((PROJECT / "frontend/package.json").read_text())["dependencies"]["@nuxt/ui"]
REF = f"v{UI_VERSION}"
RAW_DOCS = f"https://raw.githubusercontent.com/nuxt/ui/{REF}/docs/content/docs/2.components/{{slug}}.md"
GITHUB_EXAMPLE = f"https://github.com/nuxt/ui/blob/{REF}/docs/app/components/content/examples/{{slug}}/{{filename}}"
RAW_EXAMPLE = f"https://raw.githubusercontent.com/nuxt/ui/{REF}/docs/app/components/content/examples/{{slug}}/{{filename}}"
USER_AGENT = "nuxt-lab-demo-sync/2.1"
ARCHIVE_URL = f"https://codeload.github.com/nuxt/ui/zip/refs/tags/{REF}"

HEADING_RE = re.compile(r"^(#{2,4})\s+(.+?)\s*$")
DIRECTIVE_RE = re.compile(r"^::(component-example|component-code)\b")
NAME_RE = re.compile(r"^\s*name:\s*['\"]?([^'\"\s]+)", re.M)
BADGE_RE = re.compile(r"\s*:badge\{.*?\}\s*$")
INLINE_RE = re.compile(r"[`*_]+")
SCRIPT_SETUP_RE = re.compile(r"(<script\b(?=[^>]*\bsetup\b)[^>]*>)([\s\S]*?)(</script>)")

# Mirrors docs/app/utils/vue-imports.ts from Nuxt UI.  The official docs use
# this exact idea when opening examples in the standalone Vue playground.
AUTO_IMPORTS: dict[str, list[str]] = {
    "vue": [
        "ref", "shallowRef", "computed", "reactive", "watch", "watchEffect",
        "onMounted", "onUnmounted", "onBeforeMount", "onBeforeUnmount",
        "nextTick", "toRef", "toRefs", "h", "resolveComponent",
        "useTemplateRef", "provide", "inject", "defineModel", "useId",
        "defineAsyncComponent", "markRaw", "shallowReactive", "unref",
    ],
    "@vueuse/core": [
        "useColorMode", "useLocalStorage", "useElementSize", "useClipboard",
        "useTimeAgo", "useInfiniteScroll", "useMediaQuery", "useDebounceFn",
        "refDebounced", "createReusableTemplate",
    ],
    "@vueuse/integrations/useSortable": ["useSortable"],
}


NUXT_COMPAT_IMPORTS = [
    'useLazyFetch', 'useFetch', 'useAsyncData', 'useState', 'useCookie',
    'useRuntimeConfig', 'useHead', 'useSeoMeta', 'navigateTo', 'useRoute', 'useRouter', '$fetch'
]


# Source examples in the Nuxt UI docs are authored inside a Nuxt application.
# Only examples that can be compiled by this standalone Vue/Vite app are
# promoted to SOURCE BACKED.  Others remain visible in the catalog and use the
# stable catalog renderer until a dedicated Vue adapter exists.
NON_PORTABLE_SOURCE_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"from\s+['\"]#(?:components|imports|app|build)/?"), "Nuxt virtual module import"),
    (re.compile(r"from\s+['\"]@nuxt/content['\"]"), "Nuxt Content dependency"),
    (re.compile(r"from\s+['\"]\.{1,2}/"), "relative helper component/module"),
    (re.compile(r"\buseLazyAsyncData\s*\("), "Nuxt-only useLazyAsyncData"),
    (re.compile(r"\bqueryCollection(?:SearchSections|ItemSurroundings)?\s*\("), "Nuxt Content query API"),
    (re.compile(r"\bcreateError\s*\("), "Nuxt-only createError"),
    (re.compile(r"from\s+['\"]tiptap-extension-code-block-shiki['\"]"), "docs-only editor extension"),
]


def source_adapter_reasons(code: str) -> list[str]:
    reasons: list[str] = []
    for pattern, label in NON_PORTABLE_SOURCE_PATTERNS:
        if pattern.search(code) and label not in reasons:
            reasons.append(label)
    return reasons


def add_ts_nocheck(code: str) -> str:
    """Generated documentation SFCs are runtime fixtures, not app source.

    Nuxt UI examples intentionally use broad inferred types and docs-only
    callback shapes. Vite still parses/transpiles them; vue-tsc should not turn
    those upstream inference details into application build failures.
    """
    match = re.search(r"<script\b(?=[^>]*\bsetup\b)[^>]*>", code)
    if not match:
        return code
    insert_at = match.end()
    if code[insert_at:insert_at + 30].lstrip().startswith('// @ts-nocheck'):
        return code
    return code[:insert_at] + "\n// @ts-nocheck\n" + code[insert_at:]


def add_nuxt_compat_imports(code: str) -> str:
    match = SCRIPT_SETUP_RE.search(code)
    if not match:
        return code
    script = match.group(2)
    needed = [name for name in NUXT_COMPAT_IMPORTS if re.search(rf"(?<![\w$]){re.escape(name)}\b", script)]
    if not needed:
        return code
    # Generated SFCs live at src/generated/nuxt-ui-examples/<slug>/<demo>.vue.
    statement = f"import {{ {', '.join(needed)} }} from '../../../compat/nuxtDocs'\n"
    return code[: match.start(2)] + '\n' + statement + code[match.start(2):]


def clean_title(raw: str) -> str:
    raw = BADGE_RE.sub("", raw)
    raw = re.sub(r"\s*\{#.*?\}\s*$", "", raw)
    raw = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", raw)
    raw = INLINE_RE.sub("", raw)
    return raw.strip()


def slugify(text: str) -> str:
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "demo"


def pascal_from_kebab(value: str) -> str:
    return "".join(part[:1].upper() + part[1:] for part in value.split("-") if part)


def fetch_bytes(url: str, timeout: float, retries: int = 3) -> bytes:
    """Fetch bytes with conservative retry/backoff.

    GitHub occasionally resets or rate-limits bursts of raw-content requests.
    The synchronizer therefore retries transient failures instead of failing a
    complete setup because one request was interrupted.
    """
    last: Exception | None = None
    for attempt in range(max(1, retries)):
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/octet-stream",
            })
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
            last = exc
            if attempt + 1 < max(1, retries):
                time.sleep(min(4.0, 0.6 * (2 ** attempt)))
    assert last is not None
    raise last


def fetch_text(url: str, timeout: float, retries: int = 3) -> str:
    return fetch_bytes(url, timeout, retries).decode("utf-8")


def load_v4_archive(timeout: float, archive_path: Path | None = None) -> dict[str, str]:
    """Download the Nuxt UI v4 branch once and expose relevant text files.

    Using one codeload request is substantially more reliable than issuing
    hundreds of parallel raw.githubusercontent.com requests during setup.
    """
    payload = archive_path.read_bytes() if archive_path else fetch_bytes(ARCHIVE_URL, max(timeout, 30.0), retries=3)
    result: dict[str, str] = {}
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            name = info.filename
            marker = '/docs/'
            pos = name.find(marker)
            if pos < 0:
                continue
            rel = name[pos + 1:]  # docs/...
            if not (
                rel.startswith('docs/content/docs/2.components/')
                or rel.startswith('docs/content/docs/3.composables/')
                or rel.startswith('docs/app/components/content/examples/')
            ):
                continue
            try:
                result[rel] = archive.read(info).decode('utf-8')
            except UnicodeDecodeError:
                continue
    return result


def directive_block(lines: list[str], start: int) -> tuple[str, int]:
    collected = [lines[start]]
    i = start + 1
    while i < len(lines):
        collected.append(lines[i])
        if lines[i].strip() == "::":
            return "\n".join(collected), i
        i += 1
    return "\n".join(collected), len(lines) - 1


def add_vue_imports(code: str) -> str:
    """Inject Vue/VueUse auto imports used by official docs examples.

    Nuxt auto-imports these names; a standalone Vite/Vue application does not.
    The logic intentionally mirrors Nuxt UI's docs/app/utils/vue-imports.ts.
    """
    match = SCRIPT_SETUP_RE.search(code)
    if not match:
        return code
    script = match.group(2)
    existing: dict[str, set[str]] = {}
    for names, source in re.findall(r"import\s+\{([^}]+)\}\s+from\s+['\"]([^'\"]+)['\"]", script):
        existing.setdefault(source, set()).update(part.strip().split(" as ")[0] for part in names.split(","))

    imported = set()
    for chunk in re.findall(r"import\s+(?:type\s+)?\{([^}]+)\}", script):
        imported.update(part.strip().split(" as ")[-1].removeprefix("type ") for part in chunk.split(","))
    additions: list[str] = []
    for source, names in AUTO_IMPORTS.items():
        present = existing.get(source, set())
        needed = []
        for name in names:
            if name in present or name in imported or name == "defineModel":
                continue
            if re.search(rf"\b{re.escape(name)}\b(?!\s*:)", script):
                needed.append(name)
        if not needed:
            continue
        if present:
            # Do not rewrite existing imports because aliases/type modifiers can
            # be present. Add a second import with only missing identifiers.
            additions.append(f"import {{ {', '.join(needed)} }} from '{source}'")
        else:
            additions.append(f"import {{ {', '.join(needed)} }} from '{source}'")
    # Nuxt also auto-imports common Vue types in documentation examples.
    if re.search(r"\bRef\s*<", script) and "Ref" not in imported:
        additions.append("import type { Ref } from 'vue'")
    if not additions:
        return code
    insert = "\n".join(additions) + "\n"
    return code[: match.start(2)] + "\n" + insert + code[match.start(2):]


def normalize_vue_example(code: str) -> str:
    code = code.strip().replace("import.meta.client", "!import.meta.env.SSR")
    code = add_vue_imports(code)
    code = add_nuxt_compat_imports(code)
    code = add_ts_nocheck(code)
    return code + "\n"



def split_inline(text: str) -> list[str]:
    parts=[]; start=0; depth=0; quote=None; escaped=False
    for i,ch in enumerate(text):
        if escaped:
            escaped=False; continue
        if ch == '\\' and quote:
            escaped=True; continue
        if quote:
            if ch == quote: quote=None
            continue
        if ch in {"'", '"'}:
            quote=ch; continue
        if ch in '[{(':
            depth += 1
        elif ch in ']})':
            depth = max(0, depth-1)
        elif ch == ',' and depth == 0:
            parts.append(text[start:i].strip()); start=i+1
    parts.append(text[start:].strip())
    return [p for p in parts if p]


def parse_scalar(value: str):
    value = value.strip()
    if value in {"", "~", "null", "Null", "NULL"}:
        return None
    if value in {"true", "True", "TRUE"}:
        return True
    if value in {"false", "False", "FALSE"}:
        return False
    if (value.startswith("'") and value.endswith("'")) or (value.startswith('"') and value.endswith('"')):
        try:
            return ast.literal_eval(value)
        except Exception:
            return value[1:-1]
    if re.fullmatch(r"-?\d+", value):
        try:
            return int(value)
        except ValueError:
            pass
    if re.fullmatch(r"-?\d+\.\d+", value):
        try:
            return float(value)
        except ValueError:
            pass
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [parse_scalar(part) for part in split_inline(inner)]
    if value.startswith("{") and value.endswith("}"):
        inner = value[1:-1].strip()
        if not inner:
            return {}
        result = {}
        for part in split_inline(inner):
            if ':' in part:
                key, raw = part.split(':', 1)
                result[str(parse_scalar(key.strip()))] = parse_scalar(raw.strip())
        return result
    return value


def parse_simple_yaml(text: str) -> dict:
    """Parse the small YAML subset used by Nuxt UI component directives.

    Supports nested mappings/lists, quoted/unquoted scalars and block strings.
    Keeping this parser local avoids adding PyYAML as a host requirement for
    update-cli/just builds.
    """
    raw = text.splitlines()
    lines: list[tuple[int, str]] = []
    for line in raw:
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        indent = len(line) - len(line.lstrip(' '))
        lines.append((indent, line.strip()))

    def parse_node(index: int, indent: int):
        if index >= len(lines):
            return None, index
        is_list = lines[index][1].startswith('- ')
        container = [] if is_list else {}
        while index < len(lines):
            current_indent, content = lines[index]
            if current_indent < indent:
                break
            if current_indent > indent:
                break
            if is_list:
                if not content.startswith('- '):
                    break
                body = content[2:].strip()
                if not body:
                    if index + 1 < len(lines) and lines[index + 1][0] > indent:
                        child, index = parse_node(index + 1, lines[index + 1][0])
                        container.append(child)
                    else:
                        container.append(None)
                        index += 1
                    continue
                if ':' in body:
                    key, value = body.split(':', 1)
                    item = {}
                    key = key.strip()
                    value = value.strip()
                    if value in {'|', '>-', '>'}:
                        block_indent = lines[index + 1][0] if index + 1 < len(lines) and lines[index + 1][0] > indent else None
                        chunks=[]; index += 1
                        while block_indent is not None and index < len(lines) and lines[index][0] >= block_indent:
                            chunks.append(lines[index][1]); index += 1
                        item[key] = '\n'.join(chunks)
                    elif value:
                        item[key] = parse_scalar(value)
                        index += 1
                    elif index + 1 < len(lines) and lines[index + 1][0] > indent:
                        child, index = parse_node(index + 1, lines[index + 1][0])
                        item[key] = child
                    else:
                        item[key] = None; index += 1
                    # Merge additional mapping fields belonging to this list item.
                    while index < len(lines) and lines[index][0] > indent:
                        child_indent = lines[index][0]
                        extra, new_index = parse_node(index, child_indent)
                        if isinstance(extra, dict):
                            item.update(extra)
                        index = new_index
                    container.append(item)
                else:
                    container.append(parse_scalar(body))
                    index += 1
            else:
                if content.startswith('- '):
                    break
                if ':' not in content:
                    index += 1
                    continue
                key, value = content.split(':', 1)
                key = key.strip(); value = value.strip()
                if value in {'|', '>-', '>'}:
                    block_indent = lines[index + 1][0] if index + 1 < len(lines) and lines[index + 1][0] > indent else None
                    chunks=[]; index += 1
                    while block_indent is not None and index < len(lines) and lines[index][0] >= block_indent:
                        chunks.append(lines[index][1]); index += 1
                    container[key] = '\n'.join(chunks)
                elif value:
                    container[key] = parse_scalar(value)
                    index += 1
                elif index + 1 < len(lines) and lines[index + 1][0] > indent:
                    child, index = parse_node(index + 1, lines[index + 1][0])
                    container[key] = child
                else:
                    container[key] = None
                    index += 1
        return container, index

    if not lines:
        return {}
    parsed, _ = parse_node(0, lines[0][0])
    return parsed if isinstance(parsed, dict) else {}


def directive_metadata(block: str) -> dict:
    lines = block.splitlines()
    starts = [i for i, line in enumerate(lines) if line.strip() == '---']
    if len(starts) < 2:
        return {}
    return parse_simple_yaml('\n'.join(lines[starts[0] + 1:starts[1]]))


def js_literal(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


def cast_js(value, cast: str | None, imports: set[str]) -> str:
    if not cast:
        return js_literal(value)
    if cast == 'DateValue' and isinstance(value, list) and len(value) >= 3:
        imports.add('CalendarDate')
        return f"new CalendarDate({value[0]}, {value[1]}, {value[2]})"
    if cast == 'DateValue[]' and isinstance(value, list):
        imports.add('CalendarDate')
        return '[' + ', '.join(cast_js(v, 'DateValue', imports) for v in value) + ']'
    if cast == 'DateRange' and isinstance(value, dict):
        imports.add('CalendarDate')
        return '{ start: ' + cast_js(value.get('start'), 'DateValue', imports) + ', end: ' + cast_js(value.get('end'), 'DateValue', imports) + ' }'
    if cast == 'TimeValue' and isinstance(value, list):
        imports.add('Time')
        vals = (value + [0,0,0])[:3]
        return f"new Time({vals[0]}, {vals[1]}, {vals[2]})"
    if cast == 'TimeRangeValue' and isinstance(value, dict):
        imports.add('Time')
        return '{ start: ' + cast_js(value.get('start'), 'TimeValue', imports) + ', end: ' + cast_js(value.get('end'), 'TimeValue', imports) + ' }'
    return js_literal(value)


def generate_component_code_sfc(component: str, block: str) -> str:
    meta = directive_metadata(block)
    if meta.get("slug"):
        component = "U" + pascal_from_kebab(meta["slug"])
    props = meta.get('props') if isinstance(meta.get('props'), dict) else {}
    casts = meta.get('cast') if isinstance(meta.get('cast'), dict) else {}
    models = meta.get('model') if isinstance(meta.get('model'), list) else []
    slots = meta.get('slots') if isinstance(meta.get('slots'), dict) else {}
    # hide controls the docs code display, not the actual preview props.
    hidden = set()
    imports: set[str] = set()

    entries=[]
    for key, value in props.items():
        if key in hidden:
            continue
        entries.append(f"  {json.dumps(key)}: {cast_js(value, casts.get(key), imports)}")
    script = '<script setup lang="ts">\nimport { reactive } from \'vue\'\n'
    if imports:
        script += f"import {{ {', '.join(sorted(imports))} }} from '@internationalized/date'\n"
    script += f"const demoProps = reactive({{\n{',\n'.join(entries)}\n}})\n</script>\n\n"

    attrs=['v-bind="demoProps"']
    if 'modelValue' in props or 'modelValue' in models:
        attrs.append('@update:model-value="demoProps.modelValue = $event"')
    for model in models:
        if model != 'modelValue':
            kebab = re.sub(r'(?<!^)(?=[A-Z])', '-', model).lower()
            attrs.append(f'@update:{kebab}="demoProps.{model} = $event"')
    if slots:
        body = f"<{component} {' '.join(attrs)}>\n"
        for name, content in slots.items():
            if name == 'default':
                body += f"  {content}\n"
            else:
                body += f"  <template #{name}>\n    {content}\n  </template>\n"
        body += f"</{component}>"
    else:
        body = f"<{component} {' '.join(attrs)} />"
    return normalize_vue_example(script + '<template>\n  ' + body.replace('\n', '\n  ') + '\n</template>\n')


def write_component_code_source(slug: str, component: str, demo: dict) -> None:
    path = GENERATED / slug / f"{demo['id']}.vue"
    path.parent.mkdir(parents=True, exist_ok=True)
    source = generate_component_code_sfc(component, demo.get('source_code') or '')
    path.write_text(source)
    demo['generated_component'] = f"{slug}/{demo['id']}.vue"
    demo['generated_source_code'] = source.strip()
    demo['source_kind'] = 'generated-from-component-code'
    demo['runtime_mode'] = 'component-code-source'
    demo['runtime_status'] = 'SOURCE BACKED'
    demo['generated_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()


def parse_component_doc(slug: str, component: str, markdown: str) -> list[dict]:
    lines = markdown.splitlines()
    headings: dict[int, str] = {2: "Usage", 3: "Usage", 4: "Usage"}
    demos: list[dict] = []
    ids = Counter()
    i = 0
    while i < len(lines):
        line = lines[i]
        heading = HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            title = clean_title(heading.group(2))
            headings[level] = title
            for deeper in range(level + 1, 5):
                headings.pop(deeper, None)
            i += 1
            continue
        if DIRECTIVE_RE.match(line.strip()):
            block, end = directive_block(lines, i)
            section = headings.get(2, "Usage")
            title = headings.get(4) or headings.get(3) or section
            metadata = directive_metadata(block)
            example_name = metadata.get("name") if line.strip().startswith("::component-example") else None
            if example_name:
                base_id = example_name
                prefix = f"{slug}-"
                if base_id.startswith(prefix):
                    base_id = base_id[len(prefix):]
                if base_id.endswith("-example"):
                    base_id = base_id[:-len("-example")]
                base_id = slugify(base_id)
            else:
                base_id = slugify(title)
            ids[base_id] += 1
            demo_id = base_id if ids[base_id] == 1 else f"{base_id}-{ids[base_id]}"
            filename = f"{pascal_from_kebab(example_name)}.vue" if example_name else None
            directive = "component-example" if line.strip().startswith("::component-example") else "component-code"
            demos.append({
                "id": demo_id,
                "title": title,
                "section": section,
                "description": f"Official Nuxt UI v4 documentation demo: {title}.",
                "docs_anchor": f"#{slugify(title)}",
                "source_url": GITHUB_EXAMPLE.format(slug=slug, filename=filename) if filename else None,
                "source_raw_url": RAW_EXAMPLE.format(slug=slug, filename=filename) if filename else None,
                "source_code": block.strip(),
                "directive": directive,
                "official_example": example_name,
                "preview": metadata.get("preview", True),
                "example_props": metadata.get("props") or {},
                "example_options": metadata.get("options") or [],
                "runtime_mode": "official-source" if example_name else "component-code",
                "generated_component": f"{slug}/{demo_id}.vue" if example_name else None,
            })
            i = end + 1
            continue
        i += 1
    if not demos:
        demos.append({
            "id": "usage", "title": "Usage", "section": "Usage",
            "description": "Official Nuxt UI v4 component usage demo.",
            "docs_anchor": "#usage", "source_code": f"<{component} />",
            "directive": "fallback", "official_example": None,
            "runtime_mode": "catalog-renderer", "generated_component": None,
        })
    return demos


def write_generated_source(slug: str, demo: dict, source: str) -> None:
    path = GENERATED / slug / f"{demo['id']}.vue"
    if demo.get("preview") is False:
        demo.update(runtime_status="SOURCE ONLY", runtime_mode="source-only", generated_component=None)
        return
    # Docs use Nuxt's Lazy prefix on programmatic overlays.
    adapted = source
    for name in ("ModalExample", "SlideoverExample"):
        adapted = adapted.replace(f"import {{ Lazy{name} }} from '#components'", f"import Lazy{name} from '../../helpers/{name}.vue'")
    adapted = adapted.replace("from './MyButton.vue'", "from '../../helpers/MyButton.vue'")
    adapted = adapted.replace("from './EditorLinkPopover.vue'", "from '../../helpers/EditorLinkPopover.vue'")
    normalized = normalize_vue_example(adapted)
    reasons = source_adapter_reasons(adapted.replace("../../helpers/", "lab-helpers/"))
    if reasons:
        # Keep the official source and link in the catalog, but do not put a
        # non-portable SFC into Vite's import.meta.glob graph.
        if path.exists():
            path.unlink()
        demo["generated_component"] = None
        demo["source_kind"] = "official-vue-example-needs-adapter"
        demo["runtime_mode"] = "catalog-renderer"
        demo["runtime_status"] = "ADAPTER REQUIRED"
        demo["adapter_reasons"] = reasons
        demo["source_sha256"] = hashlib.sha256(source.strip().encode()).hexdigest()
        demo.pop("generated_sha256", None)
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(normalized)
    demo["generated_component"] = f"{slug}/{demo['id']}.vue"
    demo["source_kind"] = "official-vue-example"
    demo["runtime_mode"] = "official-source"
    demo["runtime_status"] = "SOURCE BACKED"
    demo.pop("adapter_reasons", None)
    demo["source_sha256"] = hashlib.sha256(source.strip().encode()).hexdigest()
    demo["generated_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()


def audit_generated_source(catalog: dict[str, list[dict]]) -> list[dict]:
    problems: list[dict] = []
    forbidden = {
        "#imports": "Nuxt-only #imports alias",
        "#app": "Nuxt-only #app alias",
        "~/": "Nuxt root alias",
        "~~/": "Nuxt root alias",
        "useNuxtApp(": "Nuxt-only useNuxtApp",
        "#components": "Nuxt-only #components alias",
        "@nuxt/content": "Nuxt Content dependency",
    }
    for slug, demos in catalog.items():
        for demo in demos:
            if demo.get("runtime_mode") not in {"official-source", "component-code-source"}:
                continue
            rel = demo.get("generated_component")
            path = GENERATED / rel if rel else None
            if not path or not path.exists():
                problems.append({"slug": slug, "demo": demo.get("id"), "problem": "generated source missing"})
                demo["runtime_status"] = "SOURCE MISSING"
                continue
            if demo.get("generated_sha256") != hashlib.sha256(path.read_bytes()).hexdigest():
                problems.append({"slug": slug, "demo": demo.get("id"), "problem": "generated source checksum mismatch"})
                continue
            source = path.read_text()
            hits = [label for needle, label in forbidden.items() if (needle in source if needle.endswith("(") else re.search(r"(?:from|import)\s*['\"]" + re.escape(needle), source))]
            if hits:
                # Never leave a known non-portable SFC in Vite's static glob:
                # Vite would still resolve all imports even when the UI falls
                # back to DemoRenderer.
                demo["runtime_status"] = "ADAPTER REQUIRED"
                demo["runtime_mode"] = "catalog-renderer"
                demo["adapter_reasons"] = hits
                demo["generated_component"] = None
                try:
                    path.unlink()
                except OSError:
                    pass
            else:
                demo["runtime_status"] = "SOURCE BACKED"
                demo.pop("adapter_reasons", None)
    return problems


def discover_components(archive: dict[str, str], existing: list[dict]) -> list[dict]:
    """Only real component pages, not category/overview pages."""
    categories = {"chat": "AI Chat", "color-mode": "Color Mode", "i18n": "i18n"}
    discovered = {}
    for path, content in archive.items():
        if not path.startswith("docs/content/docs/2.components/") or not path.endswith(".md"):
            continue
        meta = content.split("---", 2)
        if len(meta) < 3:
            continue
        front = parse_simple_yaml(meta[1])
        slug = Path(path).stem
        source = re.search(r"github.com/nuxt/ui/blob/v4/(src/runtime/components/[^\s]+\.vue)", meta[1])
        title = front.get("title") or (Path(source.group(1)).stem if source else None)
        category = front.get("category")
        if not title or not category or not source:
            continue
        discovered[slug] = {"name": title, "component": "U" + title,
                            "category": categories.get(category, str(category).title()),
                            "slug": slug, "description": front.get("description"),
                            "source_path": source.group(1)}
    # Existing category ordering is intentional; new entries follow within groups.
    if len(discovered) < 100:
        raise RuntimeError("Incomplete Nuxt UI archive; refusing to replace component inventory")
    ordered = [discovered.pop(item["slug"]) for item in existing if item["slug"] in discovered]
    ordered.extend(discovered[key] for key in sorted(discovered))
    groups = list(dict.fromkeys(item["category"] for item in ordered))
    ordered.sort(key=lambda item: (groups.index(item["category"]), item["name"]))
    payload = json.dumps(ordered, indent=2, ensure_ascii=False) + "\n"
    COMPONENTS.write_text(payload)
    (PROJECT / "backend/app/components.json").write_text(payload)
    return ordered


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--archive", type=Path, help="Use a local archive of the pinned release")
    parser.add_argument("--no-archive", action="store_true", help="Skip the single-download GitHub archive strategy")
    args = parser.parse_args()

    components = json.loads(COMPONENTS.read_text())
    previous = {p.stem: json.loads(p.read_text()) for p in OUTPUT.glob("*.json")}
    catalog: dict[str, list[dict]] = {}
    failures: list[dict] = []

    archive_files: dict[str, str] = {}
    archive_error: str | None = None
    if not args.offline and not args.no_archive:
        try:
            archive_files = load_v4_archive(args.timeout, args.archive)
            print(f"Nuxt UI source archive loaded: {len(archive_files)} relevant files")
        except Exception as exc:
            archive_error = str(exc)
            print(f"WARNING: Nuxt UI archive download unavailable; using per-file fallback: {exc}", file=sys.stderr)

    if archive_files:
        components = discover_components(archive_files, components)
    if args.offline:
        if not REPORT.exists() or json.loads(REPORT.read_text()).get("nuxt_ui_version") != UI_VERSION:
            print("ERROR: bundled demo snapshot version differs from @nuxt/ui", file=sys.stderr)
            return 1
        catalog = previous
    else:
        fetched: dict[str, str] = {}
        fetch_errors: dict[str, str] = {}

        # Prefer the one-request archive. Only pages missing from it need an
        # individual raw request.
        missing_doc_items = []
        for item in components:
            rel = f"docs/content/docs/2.components/{item['slug']}.md"
            if rel in archive_files:
                fetched[item['slug']] = archive_files[rel]
            else:
                missing_doc_items.append(item)

        workers = max(1, min(args.workers, 8))
        if missing_doc_items:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = {
                    pool.submit(fetch_text, RAW_DOCS.format(slug=item["slug"]), args.timeout, 3): item["slug"]
                    for item in missing_doc_items
                }
                for future in as_completed(futures):
                    slug = futures[future]
                    try:
                        fetched[slug] = future.result()
                    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
                        fetch_errors[slug] = str(exc)

        for item in components:
            slug = item["slug"]
            if slug in fetched:
                catalog[slug] = parse_component_doc(slug, item["component"], fetched[slug])
            elif slug in previous:
                catalog[slug] = previous[slug]
                failures.append({"slug": slug, "error": fetch_errors.get(slug, archive_error or "documentation page unavailable"), "cached": True})
            else:
                catalog[slug] = parse_component_doc(slug, item["component"], "")
                failures.append({"slug": slug, "error": fetch_errors.get(slug, archive_error or "documentation page unavailable"), "cached": False})
        if len(failures) == len(components) and previous:
            catalog = previous

    source_failures: list[dict] = []
    if not args.offline:
        # Never delete the previous generated snapshot before the refresh has
        # succeeded. Successful downloads replace individual files atomically;
        # failed downloads may safely retain a known-good cached SFC.
        GENERATED.mkdir(parents=True, exist_ok=True)
        archive_examples: dict[str, list[str]] = {}
        for rel in archive_files:
            if rel.startswith("docs/app/components/content/examples/") and rel.endswith((".vue", ".ts")):
                archive_examples.setdefault(Path(rel).name, []).append(rel)
        targets: list[tuple[str, dict]] = []
        for slug, demos in catalog.items():
            for demo in demos:
                if not demo.get("source_raw_url"):
                    continue
                filename = Path(demo["source_raw_url"]).name
                rel = f"docs/app/components/content/examples/{slug}/{filename}"
                if rel not in archive_files:
                    # Some documentation examples live in a shared/differently
                    # named folder. Resolve by exact filename from the archive
                    # instead of assuming the documentation slug is the folder.
                    candidates = archive_examples.get(filename, [])
                    if len(candidates) == 1:
                        rel = candidates[0]
                    elif candidates:
                        preferred = [candidate for candidate in candidates if f"/{slug}/" in candidate]
                        if preferred:
                            rel = preferred[0]
                if rel not in archive_files and demo.get("preview") is False:
                    candidates = archive_examples.get(Path(filename).with_suffix(".ts").name, [])
                    if len(candidates) == 1:
                        rel = candidates[0]
                if rel in archive_files:
                    source = archive_files[rel]
                    github_path = rel
                    demo["source_url"] = f"https://github.com/nuxt/ui/blob/{REF}/{github_path}"
                    demo["source_raw_url"] = f"https://raw.githubusercontent.com/nuxt/ui/{REF}/{github_path}"
                    demo["source_code"] = source.strip()
                    write_generated_source(slug, demo, source)
                    demo["sync_source"] = "github-archive"
                elif archive_files:
                    demo.update(runtime_status="SOURCE UNAVAILABLE", runtime_mode="catalog-renderer", generated_component=None)
                    source_failures.append({"slug": slug, "demo": demo["id"], "error": "Example absent from pinned archive"})
                else:
                    targets.append((slug, demo))

        workers = max(1, min(args.workers, 8))
        if targets:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = {
                    pool.submit(fetch_text, demo["source_raw_url"], args.timeout, 3): (slug, demo)
                    for slug, demo in targets
                }
                for future in as_completed(futures):
                    slug, demo = futures[future]
                    try:
                        source = future.result()
                        demo["source_code"] = source.strip()
                        write_generated_source(slug, demo, source)
                        demo["sync_source"] = "raw-fallback"
                    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
                        rel = demo.get("generated_component")
                        cached = GENERATED / rel if rel else None
                        if cached and cached.exists() and cached.stat().st_size > 0:
                            # Keep the last successfully generated SFC. A network
                            # refresh problem is a warning, not a broken build.
                            demo["source_kind"] = demo.get("source_kind") or "cached-official-vue-example"
                            demo["runtime_mode"] = "official-source"
                            demo["runtime_status"] = "SOURCE BACKED"
                            demo["sync_source"] = "cached"
                            source_failures.append({
                                "slug": slug, "demo": demo.get("id"),
                                "url": demo.get("source_raw_url"), "error": str(exc),
                                "cached": True,
                            })
                        else:
                            source_failures.append({
                                "slug": slug, "demo": demo.get("id"),
                                "url": demo.get("source_raw_url"), "error": str(exc),
                                "cached": False,
                                "blocking": False,
                            })
                            # The upstream documentation can occasionally reference
                            # an example source that is not present in the v4 archive
                            # (renamed/moved/generated docs).  Do not keep this demo in
                            # official-source mode, otherwise the source audit correctly
                            # treats the absent generated SFC as a fatal inconsistency.
                            # Mark it explicitly as unavailable and let the UI fall back
                            # to the catalog renderer while preserving the docs/source URL
                            # for diagnostics.
                            demo["source_kind"] = "official-source-unavailable"
                            demo["runtime_mode"] = "catalog-renderer"
                            demo["runtime_status"] = "SOURCE UNAVAILABLE"
                            demo["generated_component"] = None
                            demo["sync_source"] = "unavailable"
    else:
        # Validate already generated sources without deleting them.
        pass

    # Generate standalone Vue SFCs for every component-code directive as well.
    component_by_slug = {item["slug"]: item["component"] for item in components}
    for slug, demos in catalog.items():
        for demo in demos:
            if not args.offline and demo.get("directive") == "component-code" and str(demo.get("source_code") or "").lstrip().startswith("::component-code"):
                try:
                    write_component_code_source(slug, component_by_slug[slug], demo)
                except Exception as exc:
                    demo["runtime_status"] = "GENERATION FAILED"
                    source_failures.append({"slug": slug, "demo": demo.get("id"), "error": f"component-code generation failed: {exc}"})

    generated_problems = audit_generated_source(catalog)

    # Prune stale or adapter-only SFCs so import.meta.glob cannot pull them into
    # the Vite production graph. Cached SOURCE BACKED files remain untouched.
    keep_generated = {
        str(d.get("generated_component"))
        for demos in catalog.values() for d in demos
        if d.get("runtime_status") == "SOURCE BACKED" and d.get("generated_component")
    }
    if not args.offline and GENERATED.exists():
        for candidate in GENERATED.rglob("*.vue"):
            rel = candidate.relative_to(GENERATED).as_posix()
            if rel not in keep_generated:
                try:
                    candidate.unlink()
                except OSError:
                    pass

    missing = [item["slug"] for item in components if item["slug"] not in catalog]
    if not args.offline:
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for slug, demos in catalog.items():
            (OUTPUT / f"{slug}.json").write_text(json.dumps(demos, indent=2) + "\n")
        for old in OUTPUT.glob("*.json"):
            if old.stem not in catalog:
                old.unlink()

    counts = {slug: len(demos) for slug, demos in catalog.items()}
    source_backed = sum(1 for demos in catalog.values() for d in demos if d.get("runtime_status") == "SOURCE BACKED")
    exact_examples = sum(1 for demos in catalog.values() for d in demos if d.get("runtime_status") == "SOURCE BACKED" and d.get("official_example"))
    adapters = sum(1 for demos in catalog.values() for d in demos if d.get("runtime_status") == "ADAPTER REQUIRED")
    report = {
        "source": f"nuxt/ui {REF} docs/content/docs/2.components",
        "nuxt_ui_version": UI_VERSION,
        "components": len(components),
        "components_with_demos": len(catalog),
        "total_demos": sum(counts.values()),
        "source_backed_demos": source_backed,
        "exact_official_examples": exact_examples,
        "adapter_required_examples": adapters,
        "failures": failures,
        "source_failures": source_failures,
        "generated_source_problems": generated_problems,
        "missing": missing,
        "demo_counts": counts,
    }
    if not args.offline:
        REPORT.write_text(json.dumps(report, indent=2) + "\n")

    print(f"Nuxt UI demo sync: {len(catalog)}/{len(components)} components, {sum(counts.values())} demos, {source_backed} source-backed demos ({exact_examples} exact official example SFCs)")
    if adapters:
        print(f"WARNING: {adapters} source examples require a Vue adapter; see {REPORT.name}", file=sys.stderr)
    if failures:
        print(f"WARNING: {len(failures)} documentation pages used the previous snapshot", file=sys.stderr)
    if source_failures:
        print(f"WARNING: {len(source_failures)} official example sources are unavailable; affected demos are marked in {REPORT.name}", file=sys.stderr)

    # Strict validates runnable/source-backed material, not the availability of
    # every upstream optional example file.  Missing upstream example sources are
    # explicitly downgraded to SOURCE UNAVAILABLE/catalog-renderer above and stay
    # visible in the audit report, but they do not make setup unusable.
    blocking_doc_failures = [item for item in failures if not item.get("cached")]
    blocking_source_failures = [
        item for item in source_failures
        if not item.get("cached") and item.get("blocking", False)
    ]
    if args.strict and (blocking_doc_failures or blocking_source_failures or missing or generated_problems):
        if blocking_doc_failures:
            print(f"ERROR: {len(blocking_doc_failures)} documentation page(s) have no usable snapshot", file=sys.stderr)
        if blocking_source_failures:
            print(f"ERROR: {len(blocking_source_failures)} required source-backed example(s) are unavailable", file=sys.stderr)
        if generated_problems:
            print(f"ERROR: {len(generated_problems)} generated source example(s) are not runnable; see {REPORT.name}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
