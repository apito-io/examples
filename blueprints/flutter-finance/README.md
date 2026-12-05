# Flutter Finance

Flutter EMI / finance SaaS Blueprint derived from **Kisti**.

| | |
|--|--|
| **Slug** | `flutter-finance` |
| **Source proof** | Kisti |
| **SDK** | Flutter (`flutter_admin_sdk` — **not on pub.dev**; use monorepo / GitHub) |
| **Editions** | Free Cloud, Pro |
| **Project type** | `saas` (`tenant_model: tenant`) |
| **Models (sample)** | `loan`, `loan_installment`, `payment`, `customer`, `business`, … |

## Sync

```bash
apito sync --from filesystem --to <account> --type schema --dir blueprints/flutter-finance --dry-run
apito sync --from filesystem --to <account> --type schema --dir blueprints/flutter-finance --yes
```

Destination project must be **SaaS** (shared or matching profile). Publish draft in Console.

## Seed

```bash
cp .env.example .env
node scripts/seed.mjs
```

Seeds a **tenant** stub + **loan** stub via secured GraphQL placeholders. Safe no-op without env.

## Smoke checklist

- [ ] Sync dry-run matches SaaS profile  
- [ ] Console publish succeeds  
- [ ] Schema test passes  
- [ ] Seed creates tenant + loan stub when env set  
- [ ] Flutter app can auth against project (after `app/` is implemented)  

## App

See [`app/README.md`](app/README.md) — Flutter companion (scaffold next).
