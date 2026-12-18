# Apito Blueprints

Public, secret-free **schema blueprints** you can sync into an Apito project with the CLI, then publish and seed.

Each blueprint under `blueprints/<slug>/` ships:

| File | Role |
|------|------|
| `schema.json` | Portable models (+ nested `schema.models` export shape) |
| `config.yml` | Name, slug, `project_type`, tenant flags, editions |
| `scripts/seed.mjs` | Post-publish seed via secured GraphQL (safe no-op without env) |
| `tests/` | Schema parse smoke |
| `app/` | Placeholder for the companion app (next step) |

## Contract

1. **No secrets** in the repo — no tokens, API keys, `project_secret_key`, org IDs, or DB credentials.
2. **CLI sync stages a draft** — it does **not** publish. Publish from Console.
3. **Content is not filesystem-synced** — seed with the blueprint’s SDK/Node script after publish.
4. **Profile match** — `config.yml` `project_type` / per-tenant DB flags must match the destination project.
5. **Flutter SDK** is not on pub.dev — use the monorepo / GitHub path for `flutter_admin_sdk`.

Validate locally:

```bash
npm run validate   # python scripts/validate_blueprints.py
npm test           # validator + per-blueprint schema tests
```

## Blueprints

Each blueprint runs with `apito start` on a self-hosted engine. Built-in checkout is not required. When the project should move to managed hosting:

```bash
apito sync --from local --to production --dry-run
apito sync --from local --to production --yes
```

Then publish in the Apito Cloud console.

| Channel | Blueprint |
| --- | --- |
| CMS | `blueprints/newspaper-cms` |
| Commerce / inventory-style catalog | `blueprints/tenant-saas-pos` |
| Finance | `blueprints/flutter-finance` |
| SaaS app | `blueprints/mcp-saas` |

School, restaurant, hospital, and ecommerce channels follow this same path when a blueprint is added: a real local project, `apito start`, then `apito sync` to Cloud.

| Slug | Source proof | Stack | Editions | Project type |
|------|--------------|-------|----------|--------------|
| [`newspaper-cms`](blueprints/newspaper-cms/) | Chikly Newspaper | Astro + JS SDK | Open Source, Free Cloud, Pro | `general` |
| [`flutter-finance`](blueprints/flutter-finance/) | Public finance schema | Flutter + Flutter SDK | Free Cloud, Pro | `saas` |
| [`tenant-saas-pos`](blueprints/tenant-saas-pos/) | Public POS schema | Astro + JS SDK | Pro | `saas` (per-tenant DB) |
| [`mcp-saas`](blueprints/mcp-saas/) | Apito MCP | Astro + JS SDK | Free Cloud, Pro | `saas` (shared DB) |

## Sync with the CLI

Dry-run first:

```bash
apito sync --from filesystem --to <account> --type schema --dir blueprints/<slug> --dry-run
```

Apply (stages **draft** schema on the destination):

```bash
apito sync --from filesystem --to <account> --type schema --dir blueprints/<slug> --yes
```

Then:

1. Open **Console** → review draft → **Publish**.
2. Copy `.env.example` → `.env` with real endpoint / API key / project id.
3. Run `node scripts/seed.mjs` from the blueprint directory.

Export a live project back to disk:

```bash
apito sync --from <account> --to filesystem --type schema --dir ./export-dir
```

## Agent / contributor notes

See [`AGENTS.md`](AGENTS.md) and [`.knowledge/README.md`](.knowledge/README.md).

Last Updated: 2026-08-12
