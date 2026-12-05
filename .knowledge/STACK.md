# Stack — Blueprints

| Layer | Choice |
|-------|--------|
| Schema | JSON (`schema.json`) + YAML meta (`config.yml`) |
| Sync | Apito CLI `apito sync` filesystem → account |
| Seed | Node ESM (`scripts/seed.mjs`) + fetch to GraphQL |
| Validate | Python (`scripts/validate_blueprints.py`) + Node schema tests |
| Companion apps (planned) | Astro (JS) or Flutter per blueprint |
| CI | GitHub Actions — JSON/YAML presence + forbidden-key scan |

Last Updated: 2026-08-12
