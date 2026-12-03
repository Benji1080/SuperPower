#!/usr/bin/env python3
"""Dependency-free validation checks for SuperPower repository files, presets, evals, token budgets, and docs assets."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "README.en.md",
    "CHANGELOG.md",
    "plugin.json",
    "marketplace.example.json",
    "skills/superpower/SKILL.md",
    "skills/superpower/references/token-optimization.md",
    "skills/superpower/references/tool-routing.md",
    "skills/superpower/references/templates.md",
    "skills/superpower/references/patterns.md",
    "skills/superpower/references/examples.md",
    "presets/custom-instructions.md",
    "presets/custom-gpt.md",
    "presets/chatgpt-projects.md",
    "evals/prompt-evals.json",
    "docs/index.html",
    "docs/assets/css/style.css",
]

missing = [name for name in REQUIRED_FILES if not (ROOT / name).is_file()]
if missing:
    raise SystemExit("Missing required files: " + ", ".join(missing))

for name in ("plugin.json", "marketplace.example.json", "evals/prompt-evals.json"):
    with (ROOT / name).open(encoding="utf-8") as handle:
        data = json.load(handle)
        if not isinstance(data, dict):
            raise SystemExit(f"{name} must be a JSON object.")

plugin_data = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
if plugin_data.get("name") != "superpower":
    raise SystemExit("plugin.json 'name' must be 'superpower'.")

eval_data = json.loads((ROOT / "evals/prompt-evals.json").read_text(encoding="utf-8"))
cases = eval_data.get("cases")
if not isinstance(cases, list) or len(cases) < 6:
    raise SystemExit("evals/prompt-evals.json must contain at least 6 evaluation cases.")
for case in cases:
    for key in ("id", "category", "input", "must_include", "must_not_include"):
        if key not in case:
            raise SystemExit(f"Eval case missing '{key}': {case}")

skill_path = ROOT / "skills/superpower/SKILL.md"
skill_text = skill_path.read_text(encoding="utf-8")

fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, flags=re.DOTALL)
if not fm_match:
    raise SystemExit("SKILL.md is missing YAML frontmatter.")
frontmatter = fm_match.group(1)
if "name: superpower" not in frontmatter or "description:" not in frontmatter:
    raise SystemExit("SKILL.md frontmatter must include 'name: superpower' and 'description:'.")

for marker in ("## Workflow", "## Prompt repair", "## Safety and agentic work", "## Reference map"):
    if marker not in skill_text:
        raise SystemExit(f"SKILL.md is missing required section: {marker}")

skill_dir = skill_path.parent
for ref in re.findall(r"references/[a-zA-Z0-9_-]+\.md", skill_text):
    if not (skill_dir / ref).is_file():
        raise SystemExit(f"SKILL.md references missing file: {ref}")

# Context-token budget guard so the skill itself stays lightweight
MAX_SKILL_BYTES = 8500
MAX_REF_BYTES = 9000
if len(skill_text.encode("utf-8")) > MAX_SKILL_BYTES:
    raise SystemExit(f"SKILL.md exceeds {MAX_SKILL_BYTES} bytes budget.")
for ref_file in (skill_dir / "references").glob("*.md"):
    size = len(ref_file.read_bytes())
    if size > MAX_REF_BYTES:
        raise SystemExit(f"{ref_file.name} exceeds {MAX_REF_BYTES} bytes budget ({size} bytes).")

# Verify ChatGPT Custom Instructions preset fits within the 1,500-character limit
ci_text = (ROOT / "presets/custom-instructions.md").read_text(encoding="utf-8")
ci_block = re.search(r"```text\n(.*?)\n```", ci_text, flags=re.DOTALL)
if not ci_block:
    raise SystemExit("presets/custom-instructions.md must contain a ```text code block.")
ci_len = len(ci_block.group(1).strip())
if ci_len > 1500:
    raise SystemExit(f"Custom Instructions preset exceeds 1,500 characters ({ci_len} chars).")

# Docs local asset integrity check
css_text = (ROOT / "docs/assets/css/style.css").read_text(encoding="utf-8")
css_dir = ROOT / "docs/assets/css"
for asset_url in re.findall(r"url\(['\"]?([^)'\"]+)['\"]?\)", css_text):
    if asset_url.startswith(("http://", "https://", "data:")):
        continue
    if not (css_dir / asset_url).resolve().is_file():
        raise SystemExit(f"Broken local asset reference in style.css: {asset_url}")

html_text = (ROOT / "docs/index.html").read_text(encoding="utf-8")
docs_dir = ROOT / "docs"
for local_ref in re.findall(r'(?:href|src)=["\']([^"\']+)["\']', html_text):
    if local_ref.startswith(("http://", "https://", "#", "mailto:")):
        continue
    if not (docs_dir / local_ref).resolve().is_file():
        raise SystemExit(f"Broken local link/asset in docs/index.html: {local_ref}")

print(f"Validation passed: superpower skill, {len(cases)} eval cases, presets (CI={ci_len} chars), budgets, and docs assets are valid.")
