---
title: Installation
permalink: /installation/
---

## Requirements

Docker Compose, Python 3, and just. The optional NVIDIA CLI exports provider configuration.

## Run the stack

Install the application into ROOT/current using update-cli setup, or run the following from the current project directory:

```bash
just rebuild
just open
```

The rebuild uses the bundled Nuxt UI 4.13.1 snapshot and npm lockfile; the application images are built without cache. Runtime data is not deleted.

## Refresh documentation examples

`just sync-demos` fetches the pinned version of the upstream archive. `just sync-demos-offline` validates the shipped snapshot without network access.

## Development checks

```bash
just component-audit
just frontend-install
just frontend-build
just backend-pytest
```
