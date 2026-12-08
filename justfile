default:
    @just --list

# Project is installed at ROOT/current. Persistent config/data live one level above.
prepare:
    python3 scripts/sync_env.py
    python3 scripts/data_manager.py check

data-check:
    python3 scripts/data_manager.py check

migration-check:
    python3 scripts/sync_env.py
    python3 scripts/data_manager.py migration-check

sync-demos:
    python3 scripts/sync_nuxt_ui_demos.py --strict

sync-demos-offline:
    python3 scripts/sync_nuxt_ui_demos.py --offline --strict

component-audit: sync-demos-offline
    python3 scripts/component_audit.py

console-log-audit:
    python3 scripts/console_log_audit.py

nvidia-config:
    python3 scripts/export_nvidia_config.py

validate: migration-check nvidia-config component-audit console-log-audit
    docker compose --env-file ../.env -f docker-compose.yaml config >/dev/null

build: validate
    docker compose --env-file ../.env -f docker-compose.yaml build

build-no-cache: validate
    docker compose --env-file ../.env -f docker-compose.yaml build --no-cache

install: build
    docker compose --env-file ../.env -f docker-compose.yaml up -d

setup: install
    docker compose --env-file ../.env -f docker-compose.yaml ps

up:
    python3 scripts/sync_env.py
    python3 scripts/data_manager.py migration-check
    docker compose --env-file ../.env -f docker-compose.yaml up -d --build --renew-anon-volumes

down:
    docker compose --env-file ../.env -f docker-compose.yaml down

clean:
    docker compose --env-file ../.env -f docker-compose.yaml down --remove-orphans

rebuild:
    just down
    just clean
    just build-no-cache
    just up

logs:
    docker compose --env-file ../.env -f docker-compose.yaml logs -f

ps:
    docker compose --env-file ../.env -f docker-compose.yaml ps

open:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/sync_env.py >/dev/null
    set -a; source ../.env; set +a
    host="${PUBLIC_HOST:-localhost}"
    case "$host" in 0.0.0.0|::|"[::]") host="localhost" ;; esac
    url="http://${host}:${FRONTEND_PORT:-58000}"
    if command -v open >/dev/null 2>&1; then
        open "$url"
    elif command -v xdg-open >/dev/null 2>&1; then
        xdg-open "$url" >/dev/null 2>&1 &
    elif command -v powershell.exe >/dev/null 2>&1; then
        powershell.exe -NoProfile -Command "Start-Process '$url'" >/dev/null 2>&1
    else
        echo "Open dashboard: $url"
        exit 1
    fi

ai-up:
    python3 scripts/sync_env.py
    python3 scripts/data_manager.py migration-check
    docker compose --env-file ../.env -f docker-compose.yaml up -d ollama ollama-init openwebui librechat librechat-mongodb

ai-logs:
    docker compose --env-file ../.env -f docker-compose.yaml logs -f ollama ollama-init openwebui librechat librechat-mongodb

ai-ps:
    docker compose --env-file ../.env -f docker-compose.yaml ps ollama ollama-init openwebui librechat librechat-mongodb

ollama-models:
    #!/usr/bin/env bash
    set -a; source ../.env; set +a
    curl -fsS "http://localhost:${OLLAMA_PORT:-58434}/api/tags"

backend-test:
    #!/usr/bin/env bash
    set -a; source ../.env; set +a
    curl -fsS "http://localhost:${BACKEND_PORT:-58100}/api/health"

ai-test:
    #!/usr/bin/env bash
    set -a; source ../.env; set +a
    curl -fsS "http://localhost:${BACKEND_PORT:-58100}/api/ai/services"

catalog:
    #!/usr/bin/env bash
    set -a; source ../.env; set +a
    curl -fsS "http://localhost:${BACKEND_PORT:-58100}/api/components"

frontend-install:
    cd frontend && npm install

frontend-check:
    cd frontend && npm run typecheck

frontend-build:
    cd frontend && npm run build

backend-pytest:
    cd backend && python3 -m unittest discover -s tests -v

# Existing GitHub Pages documentation workflow.
docs-install:
    cd docs && bundle install

docs-build:
    cd docs && bundle exec jekyll build --strict_front_matter --destination _site

docs-serve:
    cd docs && bundle exec jekyll serve --livereload
