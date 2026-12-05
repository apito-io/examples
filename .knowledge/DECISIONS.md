# Decisions — Blueprints

## DEC-001: Portable blueprint contract (2026-08-12)

**Decision:** Each blueprint is a directory with secret-free `schema.json` + `config.yml`. Optional `scripts/`, `tests/`, `app/`. Content seeding is **out of band** (Node/SDK after Console publish). CI rejects forbidden credential keys and empty models.

**Why:** Matches CLI filesystem sync (`apito sync --from filesystem --type schema`). Keeps the public repo safe to fork and dry-run. CLI never publishes; Console owns publish.

**Consequences:** Seed scripts must be env-gated. Flutter consumers use git/monorepo SDK, not pub.dev. Per-tenant POS requires a matching Pro project profile.

Last Updated: 2026-08-12
