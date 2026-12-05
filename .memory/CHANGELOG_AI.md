# AI Changelog — Apito Blueprints

## 2026-10-22 — blueprints drop app_release_policy

- **Changed:** Flutter finance and tenant SaaS POS schemas no longer include `app_release_policy`.
- **Why:** New projects should keep release and maintenance on project General settings.
- **Affected:** `blueprints/flutter-finance/schema.json`, `blueprints/tenant-saas-pos/schema.json`. Untracked. Ask before `./command.sh save`.

## 2026-10-11 — local start, then Cloud sync

- **Changed:** Root README documents `apito start` and `apito sync --from local --to production` as the distribution path for the existing blueprints.
- **Why:** Template apps are complete local projects, not limited demos.
- **Affected:** `README.md`. Uncommitted. Ask before `./command.sh save`.

---

## 2026-08-12 — Blueprints scaffolding

**Changed:** Added repo knowledge/memory, root README + AGENTS, Python validator + GitHub Actions, package.json test scripts, and per-blueprint README / `.env.example` / seed / schema tests / app stubs for all four blueprints.

**Why:** Stand up the public Apito Blueprints contract (secret-free schema sync + post-publish seed) around existing `schema.json` / `config.yml` exports.

**Affected:** `apito/examples` (this repo); one-line mention in `apito/.knowledge/README.md`.

Last Updated: 2026-08-12
