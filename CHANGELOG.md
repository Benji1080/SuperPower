# Changelog

## 2.1.0

- **Command & Skill Rename:** Renamed the skill and plugin identifier from `prompt-master` (`skills/prompt-master`) to `superpower` (`skills/superpower`) so users can invoke it directly with `/superpower`.
- **ChatGPT Presets (`presets/`):** Added ready-to-paste presets for ChatGPT Custom Instructions (enforced under 1,500 chars), Custom GPTs, and ChatGPT Projects.
- **Prompt Chaining:** Added Template 9 (`Multi-stage prompt chain`) in `references/templates.md` and updated `SKILL.md` workflow to split overloaded tasks safely.
- **Behavioral Evaluation Suite (`evals/prompt-evals.json`):** Added 8 structured evaluation cases covering output caps, bilingual API extraction, delta-only coding tasks, prompt compression, chaining, and security boundaries.
- **Documentation & Web Linter:** Added `README.en.md`, `CHANGELOG.md`, and a zero-API client-side prompt analyzer/compressor in the dark-themed `docs/` site.
- **Validator Upgrades (`scripts/validate.py`):** Added checks for `superpower` identity, Custom Instructions 1,500-character limit, eval suite schema, and docs assets.

## 2.0.0

- Added explicit token optimization reference (`token-optimization.md`), prompt failure & token-waste patterns (`patterns.md`), and before/after examples (`examples.md`).
- Redesigned `docs/` into a dark obsidian theme with interactive Before/After comparator and copy controls.
- Enhanced `scripts/validate.py` with YAML frontmatter validation, reference link verification, and skill byte-budget guards.
