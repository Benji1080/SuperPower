# SuperPower (`/superpower`)

A lightweight, token-efficient ChatGPT skill and plugin that turns rough requests or bloated prompts into clear, tool-aware, reliable prompts while minimizing input and output token consumption.

> Persian documentation: [README.md](README.md) · Changes: [CHANGELOG.md](CHANGELOG.md)

## Quick Start

- **ChatGPT Skill:** Upload `skills/superpower` as a Skill and invoke it with `/superpower`.
- **ChatGPT Custom Instructions (no Skill upload needed):** Paste the compact preset from `presets/custom-instructions.md` into *Settings → Personalization → Custom Instructions* (strictly under 1,500 characters).
- **Custom GPT / ChatGPT Projects:** Paste `presets/custom-gpt.md` or `presets/chatgpt-projects.md`.
- **Local Plugin / Marketplace:** Place this repository alongside your marketplace manifest and configure `marketplace.example.json` (`"name": "superpower"`).

## Repository Layout

- `skills/superpower/SKILL.md`: Core `/superpower` workflow, safety rules, and compression pass.
- `skills/superpower/references/token-optimization.md`: Output-token caps, input compression, bilingual efficiency, and prompt-caching layout.
- `skills/superpower/references/tool-routing.md`: Surface-specific guidance for ChatGPT, APIs, coding agents, and creative tools.
- `skills/superpower/references/templates.md`: Quick selector + 9 composable templates (including Ultra-Compact and Multi-Stage Chaining).
- `skills/superpower/references/patterns.md`: Failure and token-waste patterns with fixes.
- `skills/superpower/references/examples.md`: Before/after prompt upgrades.
- `presets/`: Ready-to-paste presets for Custom Instructions, Custom GPT, and Projects.
- `evals/prompt-evals.json`: Behavioral evaluation test cases.
- `docs/`: Dark-themed Persian guide with interactive Before/After examples and a client-side prompt linter.
- `scripts/validate.py`: Checks manifests, frontmatter, reference links, context-size token budgets, preset character limits, and docs assets.

## Validation

```bash
python3 scripts/validate.py
```

## License

MIT — see [LICENSE](LICENSE). Based on [Nidhin Joseph Nelson / prompt-master](https://github.com/nidhinjs/prompt-master).
