# Tenant SaaS POS

Per-tenant **separate-database** SaaS / POS Blueprint derived from **Rosna**.

| | |
|--|--|
| **Slug** | `tenant-saas-pos` |
| **Source proof** | Rosna |
| **SDK** | JavaScript |
| **Editions** | Pro |
| **Project type** | `saas` + `per_tenant_separate_database: true` |
| **Models (sample)** | `food`, `food_category`, `food_order`, `customer`, `employee`, … |

## Sync

```bash
apito sync --from filesystem --to <account> --type schema --dir blueprints/tenant-saas-pos --dry-run
apito sync --from filesystem --to <account> --type schema --dir blueprints/tenant-saas-pos --yes
```

Requires a **Pro** destination with per-tenant DB enabled. Publish in Console.

## Seed

```bash
cp .env.example .env
node scripts/seed.mjs
```

Seeds a **tenant** + **food_category** stub. Optional `TENANT_ID` for tenant-scoped calls. No-op without env.

## Smoke checklist

- [ ] Profile check passes (per-tenant DB)  
- [ ] Publish succeeds  
- [ ] Schema test passes  
- [ ] Seed tenant + food category with env  
- [ ] Tenant-scoped queries return isolated data  

## App

See [`app/README.md`](app/README.md) — Astro staff/POS companion (scaffold next).
