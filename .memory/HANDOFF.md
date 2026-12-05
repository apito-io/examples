# Handoff — Apito Blueprints

## app_release_policy removed (2026-10-22)

- **Done:** Removed the model from `blueprints/flutter-finance/schema.json` and `blueprints/tenant-saas-pos/schema.json`.
- **Not done:** Those schema files are untracked. No commit.
- **Do not:** Add the model back. Ask before `./command.sh save`.

## Fair Source path (2026-10-11)

- **Done:** README sync section maps CMS, catalog, finance, and SaaS blueprints to local start then Cloud sync.
- **Not done:** Companion apps under `app/`. Initial GitHub push.
- **Do not:** Add built-in billing to a blueprint. `./command.sh save` until asked.

**Date:** 2026-08-12  
**Branch:** default (local scaffold; no commit requested)

## Done

- Root README, AGENTS.md, `.knowledge/*`, `.memory/*`
- `scripts/validate_blueprints.py` + `.github/workflows/validate.yml`
- `package.json` (`validate`, `test`), `.gitignore`
- Per blueprint: README, `.env.example`, `scripts/seed.mjs`, `tests/schema.test.mjs`, `app/README.md`
- Ecosystem README one-line pointer to examples/Blueprints

## Broken / open

- Full runnable apps not in tree yet (`app/` is architecture stub only).
- Seed mutations are placeholders — need live GraphQL op names after publish.

## Next

1. Implement minimal Astro/Flutter apps under `app/`.
2. Replace seed mutation stubs with real secured/system ops.
3. Commit + push when human asks.

## Do not touch

- Real secrets; do not paste production keys into `.env` committed files.
- Existing `schema.json` model definitions unless intentionally regenerating from proof apps.

Last Updated: 2026-08-12
