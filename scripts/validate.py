#!/usr/bin/env python3
"""Small dependency-free checks for Prompt Master repository files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md",
    "plugin.json",
    "marketplace.example.json",
    "skills/prompt-master/SKILL.md",
    "skills/prompt-master/references/tool-routing.md",
    "skills/prompt-master/references/templates.md",
    "skills/prompt-master/references/patterns.md",
    "docs/index.html",
    "docs/assets/css/style.css",
]
missing = [name for name in required if not (ROOT / name).is_file()]
if missing:
    raise SystemExit("Missing required files: " + ", ".join(missing))

for name in ("plugin.json", "marketplace.example.json"):
    with (ROOT / name).open(encoding="utf-8") as handle:
        json.load(handle)

skill = (ROOT / "skills/prompt-master/SKILL.md").read_text(encoding="utf-8")
for marker in ("name: prompt-master", "## Workflow", "## Safety and agentic work"):
    if marker not in skill:
        raise SystemExit(f"SKILL.md is missing required section: {marker}")

print("Validation passed: required files exist, JSON manifests parse, and skill sections are present.")
