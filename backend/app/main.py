from datetime import date, datetime, timedelta
import json
import os
import urllib.error
import urllib.request
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
import csv
import io
import re
import sqlite3
import uuid

from app.ai_jobs import AIJobManager, create_router as create_ai_jobs_router

APP_VERSION = os.getenv("APP_VERSION", "0.10.0")
app = FastAPI(title="Nuxt Lab API", version=APP_VERSION)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class ChatMessageInput(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    model: str | None = None
    messages: list[ChatMessageInput] = Field(default_factory=list)


COMPONENTS = json.loads(Path(__file__).with_name("components.json").read_text())

USERS = [
    {"id": 1, "name": "Ada Lovelace", "email": "ada@example.com", "role": "Architect", "status": "active", "avatar": "https://i.pravatar.cc/96?img=47"},
    {"id": 2, "name": "Grace Hopper", "email": "grace@example.com", "role": "Engineer", "status": "active", "avatar": "https://i.pravatar.cc/96?img=48"},
    {"id": 3, "name": "Alan Turing", "email": "alan@example.com", "role": "Researcher", "status": "pending", "avatar": "https://i.pravatar.cc/96?img=12"},
    {"id": 4, "name": "Margaret Hamilton", "email": "margaret@example.com", "role": "Lead", "status": "active", "avatar": "https://i.pravatar.cc/96?img=49"},
]


COMPONENT_DESCRIPTIONS = {
    "Layout": "Structural Nuxt UI component for application layout and responsive page composition.",
    "Element": "Foundational Nuxt UI element for common interface presentation and interaction.",
    "Form": "Interactive Nuxt UI form control with Vue model binding and accessible input behavior.",
    "Data": "Nuxt UI component for displaying, navigating or organizing structured data.",
    "Navigation": "Nuxt UI navigation component for wayfinding and application navigation.",
    "Overlay": "Interactive overlay component for dialogs, menus, popovers and contextual actions.",
    "Page": "High-level page building block from Nuxt UI for product, marketing and content layouts.",
    "Dashboard": "Specialized Nuxt UI dashboard primitive for application shells and workspaces.",
    "AI Chat": "Nuxt UI conversational interface component for AI assistant and chat experiences.",
    "Editor": "TipTap-powered Nuxt UI rich-text editor component or editor extension.",
    "Content": "Nuxt UI documentation/content navigation component; Nuxt Lab supplies representative data in plain Vue.",
    "Color Mode": "Nuxt UI component for light/dark appearance behavior.",
    "i18n": "Nuxt UI locale-selection component for internationalized applications.",
}


def component_docs_url(item: dict) -> str:
    return f"https://ui.nuxt.com/docs/components/{item['slug']}"


def component_source_path(item: dict) -> str:
    if item.get("source_path"):
        return item["source_path"]
    if item["category"] == "Content":
        return f"src/runtime/components/content/{item['name']}.vue"
    if item["category"] == "Color Mode":
        return f"src/runtime/components/color-mode/{item['name']}.vue"
    if item["category"] == "i18n":
        return f"src/runtime/components/locale/{item['name']}.vue"
    return f"src/runtime/components/{item['name']}.vue"


def component_github_url(item: dict) -> str:
    return f"https://github.com/nuxt/ui/blob/v4.13.1/{component_source_path(item)}"


def component_example_code(item: dict) -> str:
    name = item["name"]
    component = item["component"]
    examples = {
        "Header": '<UHeader title="Nuxt Lab">\n  <UNavigationMenu :items="items" />\n  <template #right><UButton icon="i-lucide-search" /></template>\n</UHeader>',
        "Button": '<UButton icon="i-lucide-plus" @click="createItem">Create</UButton>',
        "Input": '<UInput v-model="value" placeholder="Enter text" />',
        "Select": '<USelect v-model="selected" :items="items" />',
        "SelectMenu": '<USelectMenu v-model="selected" :items="items" searchable />',
        "Table": '<UTable :data="rows" :columns="columns" />',
        "Modal": '<UButton @click="open = true">Open</UButton>\n<UModal v-model:open="open" title="Live demo">\n  <template #body>Modal content</template>\n</UModal>',
        "DropdownMenu": '<UDropdownMenu :items="actions">\n  <UButton label="Actions" trailing-icon="i-lucide-chevron-down" />\n</UDropdownMenu>',
        "Form": '<UForm :state="state" @submit="save">\n  <UFormField label="Name" name="name">\n    <UInput v-model="state.name" />\n  </UFormField>\n  <UButton type="submit">Save</UButton>\n</UForm>',
        "Calendar": '<UCalendar v-model="date" />',
        "Tree": '<UTree :items="tree" />',
        "Tabs": '<UTabs :items="tabs" />',
        "ChatMessages": '<UChatMessages :messages="messages" />',
        "ChatPrompt": '<UChatPrompt v-model="prompt" placeholder="Ask anything..." />',
        "Editor": '<UEditor v-model="content" content-type="html" />',
        "DashboardGroup": '<UDashboardGroup>\n  <UDashboardSidebar />\n  <UDashboardPanel />\n</UDashboardGroup>',
        "PageHero": '<UPageHero title="Nuxt Lab" description="Vue + Nuxt UI + FastAPI" />',
        "PricingPlans": '<UPricingPlans>\n  <UPricingPlan v-for="plan in plans" :key="plan.title" v-bind="plan" />\n</UPricingPlans>',
    }
    return examples.get(name, f'<{component}>\n  {name} live example\n</{component}>')



def component_demos(item: dict) -> list[dict]:
    demos_file = Path(__file__).with_name("component-demos") / f"{item['slug']}.json"
    configured = {}
    if demos_file.exists():
        try:
            configured = {item["slug"]: json.loads(demos_file.read_text())}
        except (OSError, json.JSONDecodeError):
            configured = {}
    demos = configured.get(item["slug"])
    if demos:
        result = []
        for demo in demos:
            entry = dict(demo)
            entry["docs_url"] = component_docs_url(item) + entry.get("docs_anchor", "")
            if entry.get("generated_source_code"):
                entry["source_code"] = entry["generated_source_code"]
            result.append(entry)
        return result
    return [{
        "id": "default",
        "title": "Documentation example",
        "section": "Usage",
        "description": "Interactive Vue example adapted for Nuxt Lab from the Nuxt UI v4 component API.",
        "docs_url": component_docs_url(item),
        "source_code": component_example_code(item),
    }]

@app.get("/api/health")
def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat() + "Z"}

@app.get("/api/components")
def component_catalog():
    return {
        "count": len(COMPONENTS),
        "items": [
            {**item, "docs_url": component_docs_url(item), "github_url": component_github_url(item)}
            for item in COMPONENTS
        ],
    }

@app.get("/api/components/{slug}")
def component_detail(slug: str):
    item = next((x for x in COMPONENTS if x["slug"] == slug), None)
    if not item:
        raise HTTPException(404, "Unknown component")
    return {
        **item,
        "description": item.get("description") or COMPONENT_DESCRIPTIONS.get(item["category"], "Nuxt UI component live example."),
        "docs_url": component_docs_url(item),
        "github_url": component_github_url(item),
        "example_code": component_example_code(item),
        "demos": component_demos(item),
        "data": demo_data(item["name"]),
    }

@app.get("/api/users")
def users(): return USERS

@app.get("/api/stats")
def stats():
    return [
      {"label": "Requests", "value": 12842, "change": 12.4},
      {"label": "Users", "value": 1248, "change": 4.1},
      {"label": "Jobs", "value": 318, "change": -2.3},
      {"label": "Success rate", "value": 99.7, "change": 0.2},
    ]

@app.get("/api/timeline")
def timeline():
    now=date.today()
    return [{"date": str(now-timedelta(days=i)), "title": t, "description": d} for i,(t,d) in enumerate([
      ("Release created","Nuxt UI demo image built"),("API deployed","FastAPI health checks passing"),("Data imported","Sample users and products loaded")])]

@app.get("/api/tree")
def tree():
    return [{"label":"Applications","defaultExpanded":True,"children":[{"label":"Frontend","children":[{"label":"Vue 3"},{"label":"Nuxt UI"}]},{"label":"Backend","children":[{"label":"FastAPI"},{"label":"Pydantic"}]}]}]

@app.get("/api/chat")
def chat():
    return [
      {"id":"1","role":"user","content":"Show the current API status."},
      {"id":"2","role":"assistant","content":"All backend services are healthy and the component catalog is available."},
    ]

def demo_data(name: str):
    common = {
      "title": f"{name} demo",
      "description": "Data supplied by FastAPI for this Nuxt UI component example.",
      "users": USERS,
      "options": ["Vue 3", "Nuxt UI", "FastAPI", "Docker Compose"],
      "tags": ["vue", "nuxt-ui", "fastapi"],
      "progress": 68,
    }
    if name == "Tree": common["tree"] = tree()
    if name in ("Timeline","ChangelogVersion","ChangelogVersions"): common["timeline"] = timeline()
    if name in ("ChatMessage","ChatMessages","ChatPalette","ChatPrompt","ChatPromptSubmit","ChatReasoning","ChatShimmer","ChatTool"): common["messages"] = chat()
    return common

DEMO_APPS = [
    {
        "slug": "operations-dashboard",
        "name": "Operations Dashboard",
        "description": "A service operations dashboard with KPIs, health indicators, activity and team data.",
        "icon": "i-lucide-gauge",
        "category": "Dashboard",
    },
    {
        "slug": "ai-assistant",
        "name": "AI Assistant",
        "description": "A local-AI chat workspace demonstrating Nuxt UI chat components and model status.",
        "icon": "i-lucide-bot",
        "category": "AI",
    },
    {
        "slug": "knowledge-base",
        "name": "Knowledge Base",
        "description": "A RAG-style knowledge base with collections, document ingestion and retrieval settings.",
        "icon": "i-lucide-library-big",
        "category": "AI",
    },
    {
        "slug": "job-monitor",
        "name": "Job Monitor",
        "description": "A background-task console showing queued, running and completed processing jobs.",
        "icon": "i-lucide-activity",
        "category": "Operations",
    },
    {
        "slug": "customer-crm",
        "name": "Customer CRM",
        "description": "A compact SaaS CRM with customer metrics, filtering, status and subscription data.",
        "icon": "i-lucide-users",
        "category": "Business",
    },
    {
        "slug": "product-catalog",
        "name": "Product Catalog",
        "description": "A product administration application with inventory cards and tabular product data.",
        "icon": "i-lucide-package-search",
        "category": "Commerce",
    },
    {"slug":"mail-client","name":"Mail Client","description":"Multi-provider mailbox demo with unified inbox, folders and compose workflow.","icon":"i-lucide-mail","category":"Productivity"},
    {"slug":"rag-assistant","name":"RAG Assistant","description":"Upload documents, build a persistent knowledge base and ask Ollama grounded questions.","icon":"i-lucide-database-zap","category":"AI"},
    {"slug":"ai-research-studio","name":"AI Research Studio","description":"Plan and synthesize research tasks with a local Ollama model and structured evidence prompts.","icon":"i-lucide-telescope","category":"AI"},
    {"slug":"document-intelligence","name":"Document Intelligence","description":"Extract summaries, entities, risks and actions from business documents with local AI.","icon":"i-lucide-file-search-2","category":"AI"},
    {"slug":"ai-data-analyst","name":"AI Data Analyst","description":"Analyze tabular CSV data, calculate profiling statistics and ask an Ollama analyst for findings.","icon":"i-lucide-chart-no-axes-combined","category":"AI"},
    {"slug":"agent-workflow-studio","name":"Agent Workflow Studio","description":"Turn an objective into a multi-step agent plan and execute each stage with Ollama.","icon":"i-lucide-workflow","category":"AI"},
]


def demo_app_data(slug: str):
    if slug == "operations-dashboard":
        return {
            "metrics": [
                {"label": "API requests", "value": "12,842", "change": "+12.4%"},
                {"label": "Active users", "value": "1,248", "change": "+4.1%"},
                {"label": "Running jobs", "value": "18", "change": "3 queued"},
                {"label": "Success rate", "value": "99.7%", "change": "+0.2%"},
            ],
            "services": [
                {"name": "FastAPI", "value": 100},
                {"name": "PostgreSQL", "value": 98},
                {"name": "Ollama", "value": 93},
                {"name": "Worker queue", "value": 88},
            ],
            "request_history": [
                {"label": "08:00", "value": 620},
                {"label": "10:00", "value": 940},
                {"label": "12:00", "value": 1280},
                {"label": "14:00", "value": 1120},
                {"label": "16:00", "value": 1510},
                {"label": "18:00", "value": 1840},
            ],
            "activity": [
                {"date": "Now", "title": "Deployment completed", "description": "frontend-v0.3.0 is healthy"},
                {"date": "12 min", "title": "Knowledge import finished", "description": "128 documents indexed"},
                {"date": "38 min", "title": "Model loaded", "description": "llama3.2 available through Ollama"},
            ],
            "users": USERS,
        }

    if slug == "ai-assistant":
        return {"runtime": "ollama", "route": "/apps/ai-assistant"}

    if slug == "knowledge-base":
        return {
            "metrics": [
                {"label": "Documents", "value": "428", "change": "+12 today"},
                {"label": "Chunks", "value": "6,842", "change": "indexed"},
                {"label": "Collections", "value": "18", "change": "active"},
                {"label": "Retrieval p95", "value": "142 ms", "change": "vector search"},
            ],
            "tree": [
                {"label": "Engineering", "defaultExpanded": True, "children": [{"label": "Architecture"}, {"label": "APIs"}, {"label": "DevOps"}]},
                {"label": "AI", "children": [{"label": "LLMs"}, {"label": "RAG"}, {"label": "Agents"}]},
                {"label": "Products", "children": [{"label": "Requirements"}, {"label": "Release notes"}]},
            ],
            "documents": [
                {"id": 1, "title": "System Architecture.md", "type": "Markdown", "chunks": 42, "status": "indexed"},
                {"id": 2, "title": "API Guide.pdf", "type": "PDF", "chunks": 86, "status": "indexed"},
                {"id": 3, "title": "RAG Evaluation.md", "type": "Markdown", "chunks": 31, "status": "indexed"},
                {"id": 4, "title": "Release Notes.docx", "type": "DOCX", "chunks": 18, "status": "processing"},
            ],
            "embedding_models": ["nomic-embed-text", "bge-m3", "mxbai-embed-large"],
            "settings": {"top_k": 8, "chunk_size": 768},
        }

    if slug == "job-monitor":
        jobs = [
            {"id": 1, "name": "Import documentation", "type": "ingestion", "status": "running", "progress": 72, "updated_at": "20:42", "message": "Embedding chunk 5,921 of 8,164"},
            {"id": 2, "name": "Generate product PDF", "type": "publishing", "status": "running", "progress": 46, "updated_at": "20:41", "message": "Rendering pages"},
            {"id": 3, "name": "Sync models", "type": "provider", "status": "completed", "progress": 100, "updated_at": "20:39", "message": "12 models synchronized"},
            {"id": 4, "name": "Create thumbnails", "type": "media", "status": "queued", "progress": 0, "updated_at": "20:38", "message": "Waiting for worker"},
            {"id": 5, "name": "Evaluate retrieval", "type": "evaluation", "status": "completed", "progress": 100, "updated_at": "20:32", "message": "Score 0.91"},
        ]
        return {
            "metrics": [
                {"label": "Running", "value": "2", "change": "active"},
                {"label": "Queued", "value": "1", "change": "waiting"},
                {"label": "Completed", "value": "28", "change": "today"},
                {"label": "Failed", "value": "0", "change": "today"},
            ],
            "jobs": jobs,
        }

    if slug == "customer-crm":
        customers = [
            {"id": 1, "company": "Nordlicht Systems", "contact": "Anna Becker", "plan": "Enterprise", "mrr": "€2,400", "status": "Active"},
            {"id": 2, "company": "Baltic Data", "contact": "Martin Schulz", "plan": "Pro", "mrr": "€690", "status": "Active"},
            {"id": 3, "company": "Alpine AI", "contact": "Sophie Wagner", "plan": "Enterprise", "mrr": "€3,100", "status": "Trial"},
            {"id": 4, "company": "Rhine Labs", "contact": "Daniel Klein", "plan": "Pro", "mrr": "€890", "status": "At risk"},
            {"id": 5, "company": "Cloud Werk", "contact": "Mia Fischer", "plan": "Starter", "mrr": "€190", "status": "Active"},
        ]
        return {
            "metrics": [
                {"label": "Customers", "value": "184", "change": "+8 this month"},
                {"label": "MRR", "value": "€48.2k", "change": "+6.8%"},
                {"label": "Trials", "value": "14", "change": "7 convert soon"},
                {"label": "Churn", "value": "1.8%", "change": "30 days"},
            ],
            "customers": customers,
        }

    if slug == "product-catalog":
        products = [
            {"id": 1, "name": "Private AI Assistant", "category": "AI", "price": "€1,490", "stock": 18, "status": "Active"},
            {"id": 2, "name": "Knowledge Base Starter", "category": "AI", "price": "€890", "stock": 32, "status": "Active"},
            {"id": 3, "name": "Media Studio", "category": "Media", "price": "€1,190", "stock": 11, "status": "Active"},
            {"id": 4, "name": "DevOps Toolkit", "category": "Developer", "price": "€590", "stock": 47, "status": "Active"},
            {"id": 5, "name": "Analytics Dashboard", "category": "Business", "price": "€790", "stock": 22, "status": "Draft"},
            {"id": 6, "name": "Publishing Suite", "category": "Content", "price": "€1,290", "stock": 9, "status": "Active"},
        ]
        return {
            "metrics": [
                {"label": "Products", "value": "24", "change": "6 categories"},
                {"label": "Active", "value": "21", "change": "published"},
                {"label": "Inventory", "value": "139", "change": "licenses"},
                {"label": "Revenue", "value": "€18.4k", "change": "this month"},
            ],
            "categories": ["All", "AI", "Media", "Developer", "Business", "Content"],
            "products": products,
        }

    if slug in {"mail-client", "rag-assistant", "ai-research-studio", "document-intelligence", "ai-data-analyst", "agent-workflow-studio"}:
        return {"route": f"/apps/{slug}", "runtime": "fastapi+ollama"}

    raise HTTPException(404, "Unknown demo application")


@app.get("/api/apps")
def demo_apps():
    return {"count": len(DEMO_APPS), "items": DEMO_APPS}


@app.get("/api/apps/{slug}")
def demo_app(slug: str):
    item = next((x for x in DEMO_APPS if x["slug"] == slug), None)
    if not item:
        raise HTTPException(404, "Unknown demo application")
    return {**item, "data": demo_app_data(slug)}


# --- Local AI service integration -------------------------------------------------
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434").rstrip("/")
OLLAMA_DEFAULT_MODEL = os.getenv("OLLAMA_DEFAULT_MODEL", "llama3.2:1b")
OPENWEBUI_URL = os.getenv("OPENWEBUI_URL", "http://openwebui:8080").rstrip("/")
LIBRECHAT_URL = os.getenv("LIBRECHAT_URL", "http://librechat:3080").rstrip("/")
PUBLIC_BACKEND_URL = os.getenv("PUBLIC_BACKEND_URL", "http://localhost:58100").rstrip("/")
PUBLIC_OLLAMA_URL = os.getenv("PUBLIC_OLLAMA_URL", "http://localhost:58434").rstrip("/")
PUBLIC_OPENWEBUI_URL = os.getenv("PUBLIC_OPENWEBUI_URL", "http://localhost:58010")
PUBLIC_LIBRECHAT_URL = os.getenv("PUBLIC_LIBRECHAT_URL", "http://localhost:58020")

AI_SERVICES = [
    {
        "slug": "ollama",
        "name": "Ollama",
        "description": "Local model runtime and OpenAI-compatible inference service.",
        "icon": "i-lucide-brain-circuit",
        "internal_url": OLLAMA_URL,
        "public_url": PUBLIC_OLLAMA_URL,
        "admin": True,
    },
    {
        "slug": "ollama-init",
        "name": "Ollama Init",
        "description": "One-shot bootstrap service that pulls configured models after Ollama becomes healthy.",
        "icon": "i-lucide-download-cloud",
        "internal_url": None,
        "public_url": None,
        "admin": False,
    },
    {
        "slug": "openwebui",
        "name": "Open WebUI",
        "description": "Feature-rich local AI web interface connected to Ollama.",
        "icon": "i-lucide-message-square-text",
        "internal_url": OPENWEBUI_URL,
        "public_url": PUBLIC_OPENWEBUI_URL,
        "admin": False,
    },
    {
        "slug": "librechat",
        "name": "LibreChat",
        "description": "Multi-provider chat UI configured with Ollama as a local endpoint.",
        "icon": "i-lucide-messages-square",
        "internal_url": LIBRECHAT_URL,
        "public_url": PUBLIC_LIBRECHAT_URL,
        "admin": False,
    },
]


def _http_json(url: str, method: str = "GET", payload: dict | None = None, timeout: float = 2.5):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(url, data=body, method=method)
    if body is not None:
        request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        raw = response.read()
        if not raw:
            return {}
        return json.loads(raw.decode("utf-8"))


def _service_status(service: dict):
    slug = service["slug"]
    result = {k: v for k, v in service.items() if k != "internal_url"}
    result["status"] = "unknown"
    result["detail"] = None
    if slug == "ollama-init":
        # Compose init is a one-shot service; successful completion is visible via
        # the initialized models in Ollama rather than through a long-running port.
        try:
            models = _http_json(f"{OLLAMA_URL}/api/tags").get("models", [])
            result["status"] = "completed" if models else "pending"
            result["detail"] = f"{len(models)} model(s) available"
        except Exception as exc:
            result["status"] = "unavailable"
            result["detail"] = str(exc)
        return result

    health_paths = {
        "ollama": "/api/tags",
        "openwebui": "/health",
        "librechat": "/api/health",
    }
    try:
        _http_json(f"{service['internal_url']}{health_paths[slug]}")
        result["status"] = "online"
    except urllib.error.HTTPError as exc:
        # A reachable service that protects a health route is still running.
        result["status"] = "online" if exc.code in (401, 403, 404) else "degraded"
        result["detail"] = f"HTTP {exc.code}"
    except Exception as exc:
        result["status"] = "offline"
        result["detail"] = str(exc)
    return result


@app.get("/api/runtime/config")
def runtime_config():
    """Browser-safe runtime configuration derived from Compose/.env values."""
    return {
        "version": APP_VERSION,
        "title": f"Nuxt Lab {APP_VERSION}",
        "backend_url": PUBLIC_BACKEND_URL,
        "api_docs_url": f"{PUBLIC_BACKEND_URL}/docs",
        "services": {
            "ollama": PUBLIC_OLLAMA_URL,
            "openwebui": PUBLIC_OPENWEBUI_URL,
            "librechat": PUBLIC_LIBRECHAT_URL,
        },
    }


@app.get("/api/ai/services")
def ai_services():
    items = [_service_status(service) for service in AI_SERVICES]
    return {
        "count": len(items),
        "items": items,
        "online": sum(item["status"] in ("online", "completed") for item in items),
    }




@app.get("/api/ai/chat/config")
def ai_chat_config():
    """Return the live Ollama chat configuration and installed models."""
    try:
        models = _http_json(f"{OLLAMA_URL}/api/tags", timeout=10).get("models", [])
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Ollama is unavailable: {exc}") from exc
    names = [item.get("name") or item.get("model") for item in models]
    names = [name for name in names if name]
    default_model = OLLAMA_DEFAULT_MODEL if OLLAMA_DEFAULT_MODEL in names else (names[0] if names else None)
    return {
        "provider": "ollama",
        "endpoint": f"{OLLAMA_URL}/api/chat",
        "stream_endpoint": f"{PUBLIC_BACKEND_URL}/api/ai/chat/stream",
        "default_model": default_model,
        "models": sorted(names, key=str.lower),
        "model_count": len(names),
    }


@app.post("/api/ai/chat")
def ai_chat(request: ChatRequest):
    """Send a conversation directly to the configured Ollama /api/chat endpoint."""
    model = (request.model or OLLAMA_DEFAULT_MODEL).strip()
    if not model:
        raise HTTPException(status_code=400, detail="No Ollama model selected")

    # Verify the requested model is really installed in this Ollama instance.
    try:
        installed = _http_json(f"{OLLAMA_URL}/api/tags", timeout=10).get("models", [])
        installed_names = {item.get("name") or item.get("model") for item in installed}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Ollama is unavailable: {exc}") from exc
    if model not in installed_names:
        raise HTTPException(
            status_code=409,
            detail=f"Model '{model}' is not installed in the configured Ollama instance ({OLLAMA_URL})",
        )

    history = [message.model_dump() for message in request.messages]
    history.append({"role": "user", "content": request.message.strip()})
    payload = {"model": model, "messages": history, "stream": False}
    try:
        data = _http_json(
            f"{OLLAMA_URL}/api/chat",
            method="POST",
            payload=payload,
            timeout=300,
        )
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace") if exc.fp else str(exc)
        raise HTTPException(status_code=503, detail=f"Ollama chat failed: {detail}") from exc
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Ollama is unavailable: {exc}") from exc

    message = data.get("message") or {}
    content = message.get("content", "")
    if not content:
        raise HTTPException(status_code=502, detail="Ollama returned an empty assistant response")
    return {
        "provider": "ollama",
        "endpoint": f"{OLLAMA_URL}/api/chat",
        "model": data.get("model", model),
        "message": {"role": "assistant", "content": content},
        "done": data.get("done", True),
        "total_duration": data.get("total_duration"),
        "load_duration": data.get("load_duration"),
        "prompt_eval_count": data.get("prompt_eval_count"),
        "eval_count": data.get("eval_count"),
        "eval_duration": data.get("eval_duration"),
    }


def _validate_ollama_model(model: str) -> None:
    try:
        installed = _http_json(f"{OLLAMA_URL}/api/tags", timeout=10).get("models", [])
        installed_names = {item.get("name") or item.get("model") for item in installed}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Ollama is unavailable: {exc}") from exc
    if model not in installed_names:
        raise HTTPException(
            status_code=409,
            detail=f"Model '{model}' is not installed in the configured Ollama instance ({OLLAMA_URL})",
        )


@app.post("/api/ai/chat/stream")
def ai_chat_stream(request: ChatRequest):
    """Proxy Ollama /api/chat NDJSON chunks directly to the browser.

    Each non-empty line produced by Ollama is yielded immediately without wrapping it
    in SSE. This preserves Ollama's native chunk boundary and payload shape.
    """
    model = (request.model or OLLAMA_DEFAULT_MODEL).strip()
    if not model:
        raise HTTPException(status_code=400, detail="No Ollama model selected")
    _validate_ollama_model(model)

    history = [message.model_dump() for message in request.messages]
    history.append({"role": "user", "content": request.message.strip()})
    payload = {"model": model, "messages": history, "stream": True}

    def chunk_stream():
        body = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(f"{OLLAMA_URL}/api/chat", data=body, method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/x-ndjson")
        try:
            with urllib.request.urlopen(req, timeout=300) as response:
                for raw_line in response:
                    if not raw_line.strip():
                        continue
                    # Preserve one Ollama JSON object per line and flush it immediately.
                    yield raw_line if raw_line.endswith(b"\n") else raw_line + b"\n"
        except Exception as exc:
            error_payload = {"error": str(exc), "done": True}
            yield (json.dumps(error_payload, ensure_ascii=False) + "\n").encode("utf-8")

    return StreamingResponse(
        chunk_stream(),
        media_type="application/x-ndjson",
        headers={
            "Cache-Control": "no-cache, no-transform",
            "X-Accel-Buffering": "no",
            "Content-Encoding": "identity",
        },
    )


@app.get("/api/ai/ollama/models")
def ollama_models():
    try:
        data = _http_json(f"{OLLAMA_URL}/api/tags")
        return {"items": data.get("models", []), "count": len(data.get("models", []))}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Ollama is unavailable: {exc}") from exc


@app.post("/api/ai/ollama/models/{model:path}/pull")
def ollama_pull_model(model: str):
    try:
        # stream=false keeps the demo API simple and returns after the pull completes.
        data = _http_json(f"{OLLAMA_URL}/api/pull", method="POST", payload={"model": model, "stream": False}, timeout=1800)
        return {"ok": True, "model": model, "result": data}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Unable to pull model {model}: {exc}") from exc


@app.delete("/api/ai/ollama/models/{model:path}")
def ollama_delete_model(model: str):
    try:
        _http_json(f"{OLLAMA_URL}/api/delete", method="DELETE", payload={"model": model}, timeout=30)
        return {"ok": True, "model": model}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Unable to delete model {model}: {exc}") from exc

# --- Interactive demo actions ----------------------------------------------------
class DemoCreateRequest(BaseModel):
    values: dict = Field(default_factory=dict)

class RetrievalSettingsRequest(BaseModel):
    embedding_model: str
    top_k: int = Field(ge=1, le=100)
    chunk_size: int = Field(ge=64, le=8192)

@app.post('/api/apps/knowledge-base/documents')
def demo_import_document(request: DemoCreateRequest):
    values = request.values
    return {
        'id': int(datetime.utcnow().timestamp()),
        'title': str(values.get('title') or 'Imported document.md'),
        'type': str(values.get('type') or 'Markdown'),
        'chunks': int(values.get('chunks') or 1),
        'status': 'indexed',
    }

@app.put('/api/apps/knowledge-base/settings')
def demo_update_retrieval_settings(request: RetrievalSettingsRequest):
    return {'saved': True, 'settings': request.model_dump()}

@app.post('/api/apps/customer-crm/customers')
def demo_create_customer(request: DemoCreateRequest):
    values = request.values
    return {
        'id': int(datetime.utcnow().timestamp()),
        'company': str(values.get('company') or 'New Customer'),
        'contact': str(values.get('contact') or 'Demo Contact'),
        'plan': str(values.get('plan') or 'Starter'),
        'mrr': str(values.get('mrr') or '€0'),
        'status': str(values.get('status') or 'Trial'),
    }

@app.post('/api/apps/product-catalog/products')
def demo_create_product(request: DemoCreateRequest):
    values = request.values
    return {
        'id': int(datetime.utcnow().timestamp()),
        'name': str(values.get('name') or 'New Product'),
        'category': str(values.get('category') or 'AI'),
        'price': str(values.get('price') or '€0'),
        'stock': int(values.get('stock') or 0),
        'status': str(values.get('status') or 'Draft'),
    }

@app.post('/api/apps/job-monitor/refresh')
def demo_refresh_jobs():
    payload = demo_app_data('job-monitor')
    now = datetime.now().strftime('%H:%M')
    for job in payload['jobs']:
        job['updated_at'] = now
        if job['status'] == 'running':
            job['progress'] = min(100, job['progress'] + 3)
    return payload

# --- Extended demo applications --------------------------------------------------
DATA_ROOT = Path(os.getenv("DATA_ROOT", "/data"))
AI_JOB_MANAGER = AIJobManager(OLLAMA_URL, OLLAMA_DEFAULT_MODEL, DATA_ROOT)
app.include_router(create_ai_jobs_router(AI_JOB_MANAGER, _validate_ollama_model))
RAG_ROOT = DATA_ROOT / "rag"
RAG_DB = RAG_ROOT / "knowledge.db"
MAIL_ROOT = DATA_ROOT / "mail"
MAIL_STATE = MAIL_ROOT / "mailbox.json"


def _ensure_demo_data_dirs():
    RAG_ROOT.mkdir(parents=True, exist_ok=True)
    MAIL_ROOT.mkdir(parents=True, exist_ok=True)


def _ollama_complete(prompt: str, model: str | None = None, system: str | None = None) -> dict:
    chosen = (model or OLLAMA_DEFAULT_MODEL).strip()
    _validate_ollama_model(chosen)
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    return _http_json(
        f"{OLLAMA_URL}/api/chat",
        method="POST",
        payload={"model": chosen, "messages": messages, "stream": False},
        timeout=300,
    )


def _ollama_text(prompt: str, model: str | None = None, system: str | None = None) -> str:
    data = _ollama_complete(prompt, model, system)
    return (data.get("message") or {}).get("content", "").strip()


# Mail client ---------------------------------------------------------------------
MAIL_PROVIDERS = [
    {"id": "gmail", "name": "Gmail", "type": "oauth", "address": "demo@gmail.com", "status": "connected", "color": "red"},
    {"id": "outlook", "name": "Microsoft Outlook", "type": "oauth", "address": "demo@outlook.com", "status": "connected", "color": "blue"},
    {"id": "imap", "name": "Generic IMAP/SMTP", "type": "imap", "address": "hello@example.org", "status": "connected", "color": "neutral"},
]
DEFAULT_MAIL = [
    {"id": "m1", "provider": "gmail", "folder": "Inbox", "from": "Nuxt UI", "to": "demo@gmail.com", "subject": "Nuxt UI release notes", "preview": "The component library has a new release...", "body": "The component library has a new release with dashboard and AI improvements.", "date": "2026-08-29 09:10", "read": False, "starred": True},
    {"id": "m2", "provider": "outlook", "folder": "Inbox", "from": "AI Platform Team", "to": "demo@outlook.com", "subject": "Agent workflow review", "preview": "Please review the attached workflow...", "body": "Please review the agent workflow before the next internal demo.", "date": "2026-08-29 08:35", "read": False, "starred": False},
    {"id": "m3", "provider": "imap", "folder": "Inbox", "from": "ops@example.org", "to": "hello@example.org", "subject": "Nightly backup completed", "preview": "All persistent volumes were backed up...", "body": "All persistent volumes were backed up successfully.", "date": "2026-08-29 06:15", "read": True, "starred": False},
    {"id": "m4", "provider": "gmail", "folder": "Sent", "from": "demo@gmail.com", "to": "team@example.org", "subject": "Nuxt Lab 0.6 roadmap", "preview": "Here is the next demo-app roadmap...", "body": "Here is the next demo-app roadmap for Nuxt Lab.", "date": "2026-08-28 18:04", "read": True, "starred": False},
]


def _load_mail():
    _ensure_demo_data_dirs()
    if not MAIL_STATE.exists():
        MAIL_STATE.write_text(json.dumps(DEFAULT_MAIL, indent=2), encoding="utf-8")
    try:
        return json.loads(MAIL_STATE.read_text(encoding="utf-8"))
    except Exception:
        return list(DEFAULT_MAIL)


def _save_mail(items):
    _ensure_demo_data_dirs()
    MAIL_STATE.write_text(json.dumps(items, indent=2), encoding="utf-8")


class MailSendRequest(BaseModel):
    provider: str
    to: str = Field(min_length=3)
    subject: str = Field(min_length=1)
    body: str = Field(min_length=1)


@app.get("/api/mail/providers")
def mail_providers():
    return {"items": MAIL_PROVIDERS, "count": len(MAIL_PROVIDERS)}


@app.get("/api/mail/messages")
def mail_messages(provider: str = "all", folder: str = "Inbox"):
    rows = _load_mail()
    rows = [r for r in rows if (provider == "all" or r["provider"] == provider) and r["folder"] == folder]
    return {"items": rows, "count": len(rows)}


@app.post("/api/mail/send")
def mail_send(req: MailSendRequest):
    provider = next((p for p in MAIL_PROVIDERS if p["id"] == req.provider), None)
    if not provider:
        raise HTTPException(404, "Unknown mail provider")
    rows = _load_mail()
    item = {
        "id": uuid.uuid4().hex,
        "provider": req.provider,
        "folder": "Sent",
        "from": provider["address"],
        "to": req.to,
        "subject": req.subject,
        "preview": req.body[:100],
        "body": req.body,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "read": True,
        "starred": False,
    }
    rows.insert(0, item)
    _save_mail(rows)
    return item


# RAG assistant -------------------------------------------------------------------
def _rag_connect():
    _ensure_demo_data_dirs()
    db = sqlite3.connect(RAG_DB)
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS documents(id TEXT PRIMARY KEY, name TEXT, content TEXT, created_at TEXT)")
    db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5(id UNINDEXED, document_id UNINDEXED, document_name UNINDEXED, content)")
    db.commit()
    return db


def _extract_upload_text(filename: str, data: bytes) -> str:
    ext = Path(filename).suffix.lower()
    if ext in {".txt", ".md", ".csv", ".json", ".yaml", ".yml", ".log", ".py", ".ts", ".js", ".vue", ".html", ".css"}:
        return data.decode("utf-8", errors="replace")
    if ext == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    if ext == ".docx":
        from docx import Document
        doc = Document(io.BytesIO(data))
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)
    raise HTTPException(415, f"Unsupported document type: {ext or 'unknown'}")


def _chunk_text(text: str, size: int = 1200, overlap: int = 180):
    clean = re.sub(r"\s+", " ", text).strip()
    out = []
    start = 0
    while start < len(clean):
        end = min(len(clean), start + size)
        out.append(clean[start:end])
        if end == len(clean):
            break
        start = max(start + 1, end - overlap)
    return out


@app.get("/api/rag/documents")
def rag_documents():
    with _rag_connect() as db:
        rows = [dict(r) for r in db.execute("SELECT id,name,created_at,length(content) AS chars FROM documents ORDER BY created_at DESC")]
    return {"items": rows, "count": len(rows)}


@app.post("/api/rag/documents")
async def rag_upload(files: list[UploadFile] = File(...)):
    result = []
    with _rag_connect() as db:
        for upload in files:
            raw = await upload.read()
            text = _extract_upload_text(upload.filename or "document.txt", raw)
            if not text.strip():
                raise HTTPException(422, f"No extractable text in {upload.filename}")
            did = uuid.uuid4().hex
            now = datetime.utcnow().isoformat() + "Z"
            db.execute("INSERT INTO documents(id,name,content,created_at) VALUES(?,?,?,?)", (did, upload.filename, text, now))
            chunks = _chunk_text(text)
            db.executemany(
                "INSERT INTO chunks(id,document_id,document_name,content) VALUES(?,?,?,?)",
                [(uuid.uuid4().hex, did, upload.filename, chunk) for chunk in chunks],
            )
            result.append({"id": did, "name": upload.filename, "chunks": len(chunks), "chars": len(text), "created_at": now})
        db.commit()
    return {"items": result, "count": len(result)}


class RagQueryRequest(BaseModel):
    question: str = Field(min_length=2)
    model: str | None = None
    top_k: int = Field(default=5, ge=1, le=20)


@app.post("/api/rag/query")
def rag_query(req: RagQueryRequest):
    terms = [term for term in re.findall(r"[A-Za-z0-9_-]{3,}", req.question.lower())][:12]
    fts = " OR ".join(f'"{term}"' for term in terms) or '"knowledge"'
    with _rag_connect() as db:
        try:
            rows = [dict(r) for r in db.execute(
                "SELECT document_name,content,bm25(chunks) AS score FROM chunks WHERE chunks MATCH ? ORDER BY score LIMIT ?",
                (fts, req.top_k),
            )]
        except sqlite3.OperationalError:
            rows = []
        if not rows:
            rows = [dict(r) for r in db.execute("SELECT document_name,content,0.0 AS score FROM chunks LIMIT ?", (req.top_k,))]
    if not rows:
        raise HTTPException(409, "Knowledge base is empty. Upload documents first.")
    context = "\n\n".join(f"SOURCE {i+1} [{r['document_name']}]:\n{r['content']}" for i, r in enumerate(rows))
    answer = _ollama_text(
        f"Question: {req.question}\n\nContext:\n{context}\n\nAnswer using only the context. Cite sources as [filename]. If the context is insufficient, say so.",
        req.model,
        "You are a precise retrieval-augmented assistant. Never invent facts not present in the supplied context.",
    )
    return {
        "answer": answer,
        "sources": [{"name": r["document_name"], "excerpt": r["content"][:360]} for r in rows],
        "model": req.model or OLLAMA_DEFAULT_MODEL,
    }


# Four researched AI demo patterns ------------------------------------------------
class PromptModelRequest(BaseModel):
    prompt: str = Field(min_length=2)
    model: str | None = None


@app.post("/api/ai-demos/research")
def ai_research(req: PromptModelRequest):
    system = "You are a research analyst. Produce: research questions, evidence needed, competing hypotheses, synthesis, uncertainties, and next steps. Clearly distinguish evidence from inference."
    return {"result": _ollama_text(req.prompt, req.model, system), "model": req.model or OLLAMA_DEFAULT_MODEL}


@app.post("/api/ai-demos/document-intelligence")
def ai_document_intelligence(req: PromptModelRequest):
    system = "You are a document intelligence engine. Return a concise summary, entities, dates, obligations/actions, risks, and open questions. Do not fabricate missing fields."
    return {"result": _ollama_text(req.prompt, req.model, system), "model": req.model or OLLAMA_DEFAULT_MODEL}


class DataAnalyzeRequest(BaseModel):
    csv_text: str = Field(min_length=3)
    question: str = "Find the most important patterns, anomalies and recommendations."
    model: str | None = None


@app.post("/api/ai-demos/data-analyst")
def ai_data_analyst(req: DataAnalyzeRequest):
    rows = list(csv.DictReader(io.StringIO(req.csv_text)))
    if not rows:
        raise HTTPException(422, "CSV contains no data rows")
    columns = list(rows[0].keys())
    profile = {"rows": len(rows), "columns": columns, "sample": rows[:8]}
    prompt = f"Dataset profile:\n{json.dumps(profile, ensure_ascii=False)}\n\nCSV input:\n{req.csv_text[:12000]}\n\nQuestion: {req.question}"
    result = _ollama_text(
        prompt,
        req.model,
        "You are a senior data analyst. Base conclusions on the supplied dataset, quantify findings when possible, mention data-quality limitations, and propose useful follow-up analyses.",
    )
    return {"profile": profile, "result": result, "model": req.model or OLLAMA_DEFAULT_MODEL}


class WorkflowRequest(BaseModel):
    objective: str = Field(min_length=3)
    model: str | None = None


@app.post("/api/ai-demos/agent-workflow")
def ai_agent_workflow(req: WorkflowRequest):
    plan = _ollama_text(
        req.objective,
        req.model,
        "You are an agent planner. Create exactly four numbered execution steps. Each step must have an action and expected output. Keep the plan concise.",
    )
    execution = _ollama_text(
        f"Objective: {req.objective}\nPlan:\n{plan}\n\nExecute the plan conceptually. For every step report status, output, assumptions, and any action requiring human approval.",
        req.model,
        "You are a cautious execution agent. Never claim to have used tools you do not have. Mark simulated actions explicitly.",
    )
    return {"plan": plan, "execution": execution, "model": req.model or OLLAMA_DEFAULT_MODEL}

# Async variants for RAG and AI demo applications ---------------------------------
@app.post("/api/rag/jobs")
def rag_query_job(req: RagQueryRequest):
    terms = [term for term in re.findall(r"[A-Za-z0-9_-]{3,}", req.question.lower())][:12]
    fts = " OR ".join(f'"{term}"' for term in terms) or '"knowledge"'
    with _rag_connect() as db:
        try:
            rows = [dict(r) for r in db.execute(
                "SELECT document_name,content,bm25(chunks) AS score FROM chunks WHERE chunks MATCH ? ORDER BY score LIMIT ?",
                (fts, req.top_k),
            )]
        except sqlite3.OperationalError:
            rows = []
        if not rows:
            rows = [dict(r) for r in db.execute("SELECT document_name,content,0.0 AS score FROM chunks LIMIT ?", (req.top_k,))]
    if not rows:
        raise HTTPException(409, "Knowledge base is empty. Upload documents first.")
    context = "\n\n".join(f"SOURCE {i+1} [{r['document_name']}]:\n{r['content']}" for i, r in enumerate(rows))
    job = AI_JOB_MANAGER.create_job(
        prompt=f"Question: {req.question}\n\nContext:\n{context}\n\nAnswer using only the context. Cite sources as [filename]. If the context is insufficient, say so.",
        model=req.model,
        system_prompt="You are a precise retrieval-augmented assistant. Never invent facts not present in the supplied context.",
        task_type="rag-assistant",
        metadata={"question": req.question, "top_k": req.top_k},
    )
    return {"job": job, "sources": [{"name": r["document_name"], "excerpt": r["content"][:360]} for r in rows]}


@app.post("/api/ai-demos/research/jobs")
def ai_research_job(req: PromptModelRequest):
    return AI_JOB_MANAGER.create_job(
        prompt=req.prompt,
        model=req.model,
        system_prompt="You are a research analyst. Produce: research questions, evidence needed, competing hypotheses, synthesis, uncertainties, and next steps. Clearly distinguish evidence from inference.",
        task_type="ai-research-studio",
    )


@app.post("/api/ai-demos/document-intelligence/jobs")
def ai_document_intelligence_job(req: PromptModelRequest):
    return AI_JOB_MANAGER.create_job(
        prompt=req.prompt,
        model=req.model,
        system_prompt="You are a document intelligence engine. Return a concise summary, entities, dates, obligations/actions, risks, and open questions. Do not fabricate missing fields.",
        task_type="document-intelligence",
    )


@app.post("/api/ai-demos/data-analyst/jobs")
def ai_data_analyst_job(req: DataAnalyzeRequest):
    rows = list(csv.DictReader(io.StringIO(req.csv_text)))
    if not rows:
        raise HTTPException(422, "CSV contains no data rows")
    columns = list(rows[0].keys())
    profile = {"rows": len(rows), "columns": columns, "sample": rows[:8]}
    prompt = f"Dataset profile:\n{json.dumps(profile, ensure_ascii=False)}\n\nCSV input:\n{req.csv_text[:12000]}\n\nQuestion: {req.question}"
    job = AI_JOB_MANAGER.create_job(
        prompt=prompt,
        model=req.model,
        system_prompt="You are a senior data analyst. Base conclusions on the supplied dataset, quantify findings when possible, mention data-quality limitations, and propose useful follow-up analyses.",
        task_type="ai-data-analyst",
        metadata={"profile": profile},
    )
    return {"job": job, "profile": profile}


@app.post("/api/ai-demos/agent-workflow/jobs")
def ai_agent_workflow_job(req: WorkflowRequest):
    prompt = (
        f"Objective: {req.objective}\n\n"
        "First create exactly four numbered execution steps. Each step must have an action and expected output. "
        "Then execute the plan conceptually. For every step report status, output, assumptions, and any action requiring human approval. "
        "Never claim to have used tools you do not have; mark simulated actions explicitly."
    )
    return AI_JOB_MANAGER.create_job(
        prompt=prompt,
        model=req.model,
        system_prompt="You are a cautious agent planner and execution assistant.",
        task_type="agent-workflow-studio",
    )

# --- Provider / model administration --------------------------------------------
NVIDIA_CONFIG_PATH = Path(os.getenv('NVIDIA_CONFIG_PATH', '/config/nvidia-config.json'))


def _load_nvidia_config() -> dict:
    try:
        return json.loads(NVIDIA_CONFIG_PATH.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return {'models': [], 'api_keys': {}}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f'Invalid NVIDIA config: {exc}') from exc


def _nvidia_api_key(config: dict | None = None, model: dict | None = None) -> str | None:
    config = config or _load_nvidia_config()
    # nvidia-cli --with-api-key may store the credential directly on each model.
    if isinstance(model, dict):
        for field in ('api_key', 'apiKey', 'apikey'):
            value = model.get(field)
            if isinstance(value, str) and value.strip():
                return value.strip()
        credential = model.get('credential') or model.get('credentials')
        if isinstance(credential, dict):
            for field in ('api_key', 'apiKey', 'apikey', 'value'):
                value = credential.get(field)
                if isinstance(value, str) and value.strip():
                    return value.strip()
    keys = config.get('api_keys') or {}
    entry = keys.get('nvidia') if isinstance(keys, dict) else None
    if isinstance(entry, dict) and entry.get('value'):
        return str(entry['value'])
    if isinstance(entry, str) and entry:
        return entry
    return os.getenv('NVIDIA_API_KEY') or None


def _model_status(provider: str, model: dict, config: dict | None = None) -> str:
    name = model.get('model') or model.get('id') or model.get('name')
    if not isinstance(name, str) or not name.strip():
        return 'NO NAME'
    if provider == 'nvidia':
        base_url = model.get('base_url')
        if not isinstance(base_url, str) or not base_url.strip():
            return 'NO URL'
        if not _nvidia_api_key(config, model):
            return 'NO APIKEY'
    elif provider == 'ollama' and not OLLAMA_URL:
        return 'NO URL'
    return 'OK'


def _nvidia_chat(model: dict, prompt: str, timeout: float = 120) -> str:
    key = _nvidia_api_key(model=model)
    if not key:
        raise HTTPException(status_code=409, detail='NVIDIA API key is not configured')
    base = str(model.get('base_url') or 'https://integrate.api.nvidia.com/v1').rstrip('/')
    payload = {
        'model': model.get('model') or model.get('id'),
        'messages': [{'role':'user','content': prompt}],
        'temperature': 0.2,
        'max_tokens': 128,
        'stream': False,
    }
    body = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(f'{base}/chat/completions', data=body, method='POST')
    req.add_header('Content-Type','application/json')
    req.add_header('Authorization', f'Bearer {key}')
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', errors='replace') if exc.fp else str(exc)
        raise HTTPException(status_code=503, detail=f'NVIDIA request failed: {detail}') from exc
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f'NVIDIA provider unavailable: {exc}') from exc
    try:
        return str(data['choices'][0]['message']['content'])
    except Exception as exc:
        raise HTTPException(status_code=502, detail='NVIDIA returned no assistant content') from exc


@app.get('/api/ai/providers')
def ai_providers_admin():
    nvidia = _load_nvidia_config()
    nvidia_models = nvidia.get('models') or []
    try:
        ollama_data = _http_json(f'{OLLAMA_URL}/api/tags', timeout=5)
        ollama_online = True
        ollama_count = len(ollama_data.get('models', []))
    except Exception:
        ollama_online = False
        ollama_count = 0
    items = [
        {'id':'ollama','name':'Ollama','type':'local','base_url':OLLAMA_URL,'status':'online' if ollama_online else 'offline','model_count':ollama_count,'api_key_configured':False},
        {'id':'nvidia','name':'NVIDIA','type':'remote','base_url':'https://integrate.api.nvidia.com/v1','status':'configured' if nvidia_models else 'not-configured','model_count':len(nvidia_models),'api_key_configured':bool(_nvidia_api_key(nvidia)),'config_path':'../config/nvidia-config.json'},
    ]
    return {'count':len(items),'items':items}


@app.get('/api/ai/models')
def ai_models_admin():
    items = []
    try:
        for row in _http_json(f'{OLLAMA_URL}/api/tags', timeout=10).get('models', []):
            items.append({'provider':'ollama','provider_name':'Ollama','id':row.get('name') or row.get('model'),'model':row.get('name') or row.get('model'),'installed':True,'pullable':True,'size':row.get('size'),'modified_at':row.get('modified_at'),'base_url':OLLAMA_URL,'status':_model_status('ollama', row),'capabilities':{'chat':True,'streaming':True}})
    except Exception:
        pass
    cfg = _load_nvidia_config()
    for row in cfg.get('models', []):
        items.append({'provider':'nvidia','provider_name':'NVIDIA','id':row.get('id') or row.get('model') or '', 'model':row.get('model') or row.get('id') or '', 'installed':False,'pullable':False,'base_url':row.get('base_url'),'default':bool(row.get('default')),'status':_model_status('nvidia', row, cfg),'capabilities':row.get('capabilities') or {}})
    return {'count':len(items),'items':items}



def _read_int_file(path: str) -> int | None:
    try:
        raw = Path(path).read_text().strip()
        if not raw or raw == 'max':
            return None
        return int(raw)
    except Exception:
        return None


def _mem_available_bytes() -> tuple[int | None, str]:
    candidates: list[tuple[int, str]] = []
    try:
        for line in Path('/proc/meminfo').read_text().splitlines():
            if line.startswith('MemAvailable:'):
                candidates.append((int(line.split()[1]) * 1024, 'procfs'))
                break
    except Exception:
        pass
    limit = _read_int_file('/sys/fs/cgroup/memory.max')
    current = _read_int_file('/sys/fs/cgroup/memory.current')
    if limit and current is not None and limit < (1 << 60):
        candidates.append((max(0, limit - current), 'cgroup'))
    if not candidates:
        return None, 'unknown'
    # Use the most restrictive observable limit. /proc/meminfo reflects shared VM
    # pressure while cgroup reflects an explicit container cap, if one exists.
    value, source = min(candidates, key=lambda item: item[0])
    return value, source


def _ollama_memory_preflight(model_id: str) -> dict:
    tags = _http_json(f'{OLLAMA_URL}/api/tags', timeout=10).get('models', [])
    row = next((m for m in tags if (m.get('name') or m.get('model')) == model_id), None)
    if not row:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' is not installed")
    model_size = int(row.get('size') or 0) or None
    details = {}
    try:
        details = _http_json(f'{OLLAMA_URL}/api/show', method='POST', payload={'model': model_id}, timeout=15)
    except Exception:
        details = {}
    loaded = False
    loaded_bytes = 0
    try:
        for item in _http_json(f'{OLLAMA_URL}/api/ps', timeout=5).get('models', []):
            size = int(item.get('size') or 0)
            loaded_bytes += size
            if (item.get('name') or item.get('model')) == model_id:
                loaded = True
    except Exception:
        pass
    available, source = _mem_available_bytes()
    base = model_size or 0
    # Conservative estimate: weights + ~35% runtime/KV overhead + 1 GiB reserve.
    estimated = int(base * 1.35 + 1024**3) if base else None
    headroom = (available - estimated) if available is not None and estimated is not None else None
    if loaded:
        status = 'OK'
        reason = 'Model is already loaded by Ollama.'
    elif available is None or estimated is None:
        status = 'UNKNOWN'
        reason = 'Not enough information is available for a reliable local-memory estimate.'
    elif available < estimated:
        status = 'OOM RISK'
        reason = 'Estimated model memory exceeds currently available container/VM memory.'
    elif available < int(estimated * 1.25):
        status = 'WARN'
        reason = 'Memory is probably sufficient, but headroom is small.'
    else:
        status = 'OK'
        reason = 'Estimated memory requirement fits within currently available memory.'
    return {
        'provider':'ollama','model':model_id,'status':status,'reason':reason,
        'model_size_bytes':model_size,'estimated_required_bytes':estimated,
        'available_bytes':available,'headroom_bytes':headroom,'memory_source':source,
        'already_loaded':loaded,'loaded_models_bytes':loaded_bytes,
        'quantization_level': (details.get('details') or {}).get('quantization_level'),
        'parameter_size': (details.get('details') or {}).get('parameter_size'),
    }


@app.get('/api/ai/models/preflight')
def ai_model_preflight(provider: str, model: str):
    if provider == 'nvidia':
        _nvidia_model_by_id(model)
        return {'provider':'nvidia','model':model,'status':'OK','reason':'NVIDIA inference is remote; local Ollama memory is not required.','remote':True}
    if provider == 'ollama':
        return _ollama_memory_preflight(model)
    raise HTTPException(status_code=404, detail='Unknown provider')

class ModelActionRequest(BaseModel):
    provider: str
    model: str
    prompt: str = 'Reply with OK only.'


class ModelJobRequest(ModelActionRequest):
    action: str = 'prompt'


def _nvidia_model_by_id(model_id: str) -> dict:
    config = _load_nvidia_config()
    model = next((m for m in config.get('models', []) if (m.get('id') or m.get('model')) == model_id), None)
    if not model:
        raise HTTPException(status_code=404, detail=f'NVIDIA model {model_id!r} is not configured')
    return model


@app.post('/api/ai/models/jobs')
def ai_model_job(req: ModelJobRequest):
    action = req.action.strip().lower()
    if action not in {'check', 'prompt'}:
        raise HTTPException(status_code=400, detail='Unknown model job action')
    prompt = 'Reply with OK only.' if action == 'check' else req.prompt.strip()
    if not prompt:
        raise HTTPException(status_code=422, detail='Prompt must not be empty')
    if req.provider == 'ollama':
        _validate_ollama_model(req.model)
        return AI_JOB_MANAGER.create_job(
            provider='ollama',
            prompt=prompt,
            model=req.model,
            task_type=f'model-{action}',
            metadata={'provider':'ollama','action':action},
            stream_response=True,
        )
    if req.provider == 'nvidia':
        cfg = _load_nvidia_config()
        model = _nvidia_model_by_id(req.model)
        status = _model_status('nvidia', model, cfg)
        if status != 'OK':
            raise HTTPException(status_code=409, detail=f'NVIDIA model configuration status is {status}')
        key = _nvidia_api_key(cfg, model)
        return AI_JOB_MANAGER.create_job(
            provider='nvidia',
            prompt=prompt,
            model=req.model,
            task_type=f'model-{action}',
            metadata={'provider':'nvidia','action':action},
            runtime={
                'base_url': str(model.get('base_url') or '').rstrip('/'),
                'api_key': key,
                'max_tokens': 64 if action == 'check' else 1024,
            },
            stream_response=True,
        )
    raise HTTPException(status_code=400, detail='Unknown provider')


@app.post('/api/ai/models/check')
def ai_model_check(req: ModelActionRequest):
    if req.provider == 'ollama':
        _validate_ollama_model(req.model)
        result = _http_json(f'{OLLAMA_URL}/api/chat', method='POST', payload={'model':req.model,'messages':[{'role':'user','content':'Reply with OK only.'}],'stream':False}, timeout=120)
        return {'ok':True,'provider':'ollama','model':req.model,'response':(result.get('message') or {}).get('content','')}
    if req.provider == 'nvidia':
        model = _nvidia_model_by_id(req.model)
        return {'ok':True,'provider':'nvidia','model':req.model,'response':_nvidia_chat(model, 'Reply with OK only.')}
    raise HTTPException(status_code=400, detail='Unknown provider')


@app.post('/api/ai/models/prompt')
def ai_model_prompt(req: ModelActionRequest):
    if req.provider == 'ollama':
        _validate_ollama_model(req.model)
        result = _http_json(f'{OLLAMA_URL}/api/chat', method='POST', payload={'model':req.model,'messages':[{'role':'user','content':req.prompt}],'stream':False}, timeout=300)
        return {'provider':'ollama','model':req.model,'response':(result.get('message') or {}).get('content','')}
    if req.provider == 'nvidia':
        return {'provider':'nvidia','model':req.model,'response':_nvidia_chat(_nvidia_model_by_id(req.model), req.prompt)}
    raise HTTPException(status_code=400, detail='Unknown provider')

@app.post('/api/ai/providers/{provider}/check')
def ai_provider_check(provider: str):
    if provider == 'ollama':
        data = _http_json(f'{OLLAMA_URL}/api/tags', timeout=10)
        return {'ok':True,'provider':'ollama','message':f"Ollama online; {len(data.get('models', []))} models installed."}
    if provider == 'nvidia':
        cfg = _load_nvidia_config()
        models = cfg.get('models') or []
        if not models:
            raise HTTPException(status_code=409, detail='No NVIDIA models configured')
        if not _nvidia_api_key(cfg):
            raise HTTPException(status_code=409, detail='NVIDIA API key is not configured')
        response = _nvidia_chat(models[0], 'Reply with OK only.')
        return {'ok':True,'provider':'nvidia','message':f"NVIDIA authenticated using {models[0].get('model') or models[0].get('id')}: {response}"}
    raise HTTPException(status_code=404, detail='Unknown provider')
