# Newspaper CMS

Astro newspaper / blog CMS Blueprint derived from **Chikly Newspaper**.

| | |
|--|--|
| **Slug** | `newspaper-cms` |
| **Source proof** | Chikly Newspaper |
| **SDK** | JavaScript (`@apito-io/js-admin-sdk`) |
| **Editions** | Open Source, Free Cloud, Pro |
| **Project type** | `general` |
| **Models (sample)** | `post`, `category`, `page`, `epaper`, `ad_slot`, `site_setting` |

## Sync

```bash
# from repo root
apito sync --from filesystem --to <account> --type schema --dir blueprints/newspaper-cms --dry-run
apito sync --from filesystem --to <account> --type schema --dir blueprints/newspaper-cms --yes
```

Publish the staged draft in **Console**. CLI does not publish.

## Seed

```bash
cp .env.example .env   # fill APITO_* values
node scripts/seed.mjs
```

Seeds sample **categories** and **posts** (placeholders until ops match your published schema). Exits 0 with a message if env is missing.

## Smoke checklist

- [ ] Dry-run sync shows expected model adds/updates  
- [ ] Console publish succeeds  
- [ ] `node tests/schema.test.mjs` passes  
- [ ] Seed with env creates/lists category + post (after wiring real mutations)  
- [ ] Public GraphQL can query `post` / `category`  

## App

See [`app/README.md`](app/README.md) — Astro companion (scaffold next).
