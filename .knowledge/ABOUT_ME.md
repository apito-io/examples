# About (this repo)

Brief preferences for agents working on **Apito Blueprints**.

## Prefer

- Concise, professional docs; copy the CLI sync command exactly.
- Secret-free `schema.json` / `config.yml`; `.env.example` placeholders only.
- Seed scripts that **exit 0** with a clear message when env is missing.
- Validation gate in CI before merging blueprint changes.

## Never

- Real API keys, tokens, or `project_secret_key` in git.
- Claiming CLI publish — sync stages draft only.
- Hand-editing generated app SDK code here (apps are placeholders for now).

Last Updated: 2026-08-12
