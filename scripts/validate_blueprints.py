#!/usr/bin/env python3
"""Validate Apito Blueprints: layout, non-empty models, no forbidden secrets."""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None  # type: ignore

ROOT = Path(__file__).resolve().parents[1]
BLUEPRINTS = ROOT / "blueprints"

FORBIDDEN_KEYS = frozenset(
    {
        "tokens",
        "api_keys",
        "project_secret_key",
    }
)

REQUIRED_FILES = ("schema.json", "config.yml")


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)


def collect_forbidden(obj, path: str = "") -> list[str]:
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = str(k)
            here = f"{path}.{key}" if path else key
            if key in FORBIDDEN_KEYS:
                hits.append(here)
            hits.extend(collect_forbidden(v, here))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            hits.extend(collect_forbidden(item, f"{path}[{i}]"))
    return hits


def extract_models(schema_doc: object) -> list | None:
    if not isinstance(schema_doc, dict):
        return None
    if isinstance(schema_doc.get("models"), list):
        return schema_doc["models"]
    nested = schema_doc.get("schema")
    if isinstance(nested, dict) and isinstance(nested.get("models"), list):
        return nested["models"]
    return None


def load_yaml(path: Path) -> object:
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        return yaml.safe_load(text)
    # Minimal fallback: enough for key scanning of flat config.yml
    data: dict = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, _, v = line.partition(":")
        data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def validate_blueprint(dir_path: Path) -> list[str]:
    errors: list[str] = []
    slug = dir_path.name

    for name in REQUIRED_FILES:
        if not (dir_path / name).is_file():
            errors.append(f"{slug}: missing {name}")

    schema_path = dir_path / "schema.json"
    if schema_path.is_file():
        try:
            doc = json.loads(schema_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{slug}: schema.json invalid JSON: {e}")
            doc = None
        if doc is not None:
            for hit in collect_forbidden(doc):
                errors.append(f"{slug}: forbidden key in schema.json: {hit}")
            models = extract_models(doc)
            if models is None:
                errors.append(f"{slug}: schema.json has no models array")
            elif len(models) == 0:
                errors.append(f"{slug}: models array is empty")

    config_path = dir_path / "config.yml"
    if config_path.is_file():
        try:
            cfg = load_yaml(config_path)
        except Exception as e:  # noqa: BLE001
            errors.append(f"{slug}: config.yml parse failed: {e}")
            cfg = None
        if cfg is not None:
            for hit in collect_forbidden(cfg):
                errors.append(f"{slug}: forbidden key in config.yml: {hit}")

    return errors


def main() -> int:
    if not BLUEPRINTS.is_dir():
        fail(f"blueprints dir not found: {BLUEPRINTS}")
        return 1

    dirs = sorted(p for p in BLUEPRINTS.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not dirs:
        fail("no blueprint directories under blueprints/")
        return 1

    all_errors: list[str] = []
    for d in dirs:
        all_errors.extend(validate_blueprint(d))

    if all_errors:
        for e in all_errors:
            fail(e)
        print(f"FAILED: {len(all_errors)} issue(s) across {len(dirs)} blueprint(s)", file=sys.stderr)
        return 1

    print(f"OK: {len(dirs)} blueprint(s) validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
