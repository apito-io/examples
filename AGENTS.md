# AGENTS.md — Apito Blueprints (`examples`)

## Knowledge base

Start at this repo’s [`.knowledge/README.md`](.knowledge/README.md), then `.memory/CURRENT.md` + `.memory/HANDOFF.md`.

Also read the monorepo root `.knowledge/` (`ABOUT_ME`, `WORKFLOW`, `DECISIONS`) and the **apito** ecosystem `apito/.knowledge/README.md`.

- `.knowledge/` = durable truth  
- `.memory/` = working state  

Follow the root / repo `WORKFLOW.md`; update `.memory/` at session end.

## Hard rules for this repo

- Never commit real API keys, tokens, or `project_secret_key`.
- Do not put secrets in `schema.json` / `config.yml`.
- Schema sync via CLI stages drafts only — document publish + seed separately.
- Keep blueprint READMEs and seed scripts secret-free and idempotent/safe when env is missing.
