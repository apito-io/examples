import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";
import { test } from "node:test";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const raw = readFileSync(join(root, "schema.json"), "utf8");

function modelsOf(doc) {
  if (Array.isArray(doc?.models)) return doc.models;
  if (Array.isArray(doc?.schema?.models)) return doc.schema.models;
  return null;
}

test("tenant-saas-pos schema.json parses and has models", () => {
  const doc = JSON.parse(raw);
  const models = modelsOf(doc);
  assert.ok(models, "expected models array");
  assert.ok(models.length > 0, "models must be non-empty");
});
