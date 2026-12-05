---
type: feature
title: Blueprints contract
description: Portable schema.json + config.yml layout, secret-free rules, and CI verification
tags: [blueprints, schema, cli, sync]
timestamp: 2026-08-12T00:00:00Z
---

# Blueprints contract

## Purpose

Define what a public Apito Blueprint directory must contain so `apito sync --from filesystem` and CI stay safe and predictable.

## Layout

```text
blueprints/<slug>/
  schema.json    # required — models non-empty
  config.yml     # required — name, slug, project_type, …
  scripts/       # seed.mjs (env-gated)
  tests/         # schema.test.mjs
  app/           # companion app placeholder
  .env.example   # placeholders only
  README.md
```

`schema.json` may be either:

- `{ "models": [ … ] }`, or  
- `{ "id", "name", "schema": { "models": [ … ] } }` (export shape).

## Secret-free rules

**Forbidden** anywhere under a blueprint (keys / nested keys):

- `tokens`
- `api_keys`
- `project_secret_key`

Also reject obvious credential blobs (org DB passwords, private PEM material) if found as keys. Never commit real `.env` values.

## Verification gate

`scripts/validate_blueprints.py` (and CI):

1. Every `blueprints/*/` has `schema.json` + `config.yml`.  
2. Models array parses and is **non-empty**.  
3. No forbidden keys in JSON/YAML trees.  
4. Per-blueprint `tests/schema.test.mjs` asserts parse + models.

## Sync / publish / seed

1. `apito sync --from filesystem --to <account> --type schema --dir blueprints/<slug> --dry-run`  
2. Apply with `--yes` → **draft** only.  
3. Publish in Console.  
4. `node scripts/seed.mjs` with env from `.env.example`.

## Related

- `apito/cli` → `features/apito-sync.md`  
- Root `README.md` in this repo  

Last Updated: 2026-08-12
