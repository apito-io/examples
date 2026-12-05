#!/usr/bin/env node
/**
 * Flutter Finance seed — tenant + loan stub (placeholders).
 * Safe no-op when APITO_* env is missing (exit 0).
 *
 * Usage: node scripts/seed.mjs
 */
import { readFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
loadDotEnv(join(root, ".env"));

const endpoint = process.env.APITO_GRAPHQL_ENDPOINT;
const apiKey = process.env.APITO_API_KEY;
const projectId = process.env.APITO_PROJECT_ID;
const tenantId = process.env.TENANT_ID;

if (!endpoint || !apiKey || !projectId) {
  console.log(
    "[flutter-finance] Skipping seed: set APITO_GRAPHQL_ENDPOINT, APITO_API_KEY, APITO_PROJECT_ID (see .env.example)."
  );
  process.exit(0);
}

const headers = {
  "Content-Type": "application/json",
  Authorization: `Bearer ${apiKey}`,
  "X-Apito-Project-ID": projectId,
};
if (tenantId) headers["X-Apito-Tenant-ID"] = tenantId;

async function gql(query, variables = {}) {
  const res = await fetch(endpoint, {
    method: "POST",
    headers,
    body: JSON.stringify({ query, variables }),
  });
  const json = await res.json();
  if (!res.ok || json.errors?.length) {
    throw new Error(JSON.stringify(json.errors ?? json, null, 2));
  }
  return json.data;
}

async function main() {
  console.log("[flutter-finance] Seeding tenant + loan stub…");

  /*
  // System / secured placeholders — align with published SaaS schema.
  await gql(`
    mutation CreateTenant($payload: JSON) {
      createTenant(payload: $payload) { id }
    }
  `, { payload: { name: "Demo Finance Tenant", slug: "demo-finance" } });

  await gql(`
    mutation UpsertLoan($payload: JSON) {
      upsertLoan(payload: $payload) { _id }
    }
  `, { payload: { principal: 100000, status: "draft" } });
  */

  console.log(
    "[flutter-finance] Env OK — mutation bodies are commented placeholders. Uncomment and align with published schema, then re-run."
  );
}

main().catch((err) => {
  console.error("[flutter-finance] Seed failed:", err.message ?? err);
  process.exit(1);
});

function loadDotEnv(path) {
  if (!existsSync(path)) return;
  for (const line of readFileSync(path, "utf8").split("\n")) {
    const t = line.trim();
    if (!t || t.startsWith("#")) continue;
    const i = t.indexOf("=");
    if (i < 0) continue;
    const k = t.slice(0, i).trim();
    let v = t.slice(i + 1).trim();
    if (
      (v.startsWith('"') && v.endsWith('"')) ||
      (v.startsWith("'") && v.endsWith("'"))
    ) {
      v = v.slice(1, -1);
    }
    if (!(k in process.env)) process.env[k] = v;
  }
}
