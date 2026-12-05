# AI Workflow — Blueprints

## Before coding

1. `.knowledge/ABOUT_ME.md`  
2. `.memory/CURRENT.md` + `.memory/HANDOFF.md`  
3. `.knowledge/DECISIONS.md` and `features/blueprints-contract.md` if changing layout, secrets policy, or CI  

## When finished

Update `.memory/CURRENT.md`, `HANDOFF.md`, and `CHANGELOG_AI.md`. Run monorepo `./command.sh save "…"` only when the human asks.

## Never

- Commit secrets or overturn the blueprints contract without permission.
- Delete `.memory` history.

Last Updated: 2026-08-12
