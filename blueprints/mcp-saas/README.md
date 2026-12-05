# MCP SaaS

Clean **shared-database** SaaS Blueprint built with **Apito MCP** prompts.

| | |
|--|--|
| **Slug** | `mcp-saas` |
| **Source proof** | Apito MCP |
| **SDK** | JavaScript |
| **Editions** | Free Cloud, Pro |
| **Project type** | `saas` (`tenant_model: tenant`, shared DB) |
| **Models** | `tenant`, `product`, `category`, `order` |

## Sync

```bash
apito sync --from filesystem --to <account> --type schema --dir blueprints/mcp-saas --dry-run
apito sync --from filesystem --to <account> --type schema --dir blueprints/mcp-saas --yes
```

Publish draft in Console, then seed.

## Seed

```bash
cp .env.example .env
node scripts/seed.mjs
```

Seeds a **tenant** + **product** stub. Safe exit if env missing.

## Smoke checklist

- [ ] Sync dry-run OK on shared SaaS project  
- [ ] Console publish  
- [ ] Schema test passes  
- [ ] Seed tenant + product with env  
- [ ] Public/list queries for `product` work  

## App

See [`app/README.md`](app/README.md) — Astro storefront/admin shell (scaffold next).
