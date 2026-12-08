---
title: Configuration
permalink: /configuration/
---

## Persistent project layout

Install application contents into ROOT/current. Keep ROOT/data, ROOT/config, ROOT/release and ROOT/.env outside that folder. The setup checks for old volumes but does not migrate them automatically.

## Provider configuration

NVIDIA configuration is exported to ROOT/config/nvidia-config.json. Keep API keys and runtime files out of Git. Ollama data lives in ROOT/data/ollama.

## Default dashboard

The frontend port is configured using FRONTEND_PORT in ROOT/.env (default 58000). Use just open to launch the dashboard.
