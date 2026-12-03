

# SuperPower (`/superpower`)

A prompt engineering skill and plugin for creating, upgrading, compressing, and chaining prompts across ChatGPT, APIs, coding tools, image and video generation, research, and AI agents.

> For the Persian documentation, see [README.md](README.md). For release history, see [CHANGELOG.md](CHANGELOG.md).

**Goal:** Transform raw requests and lengthy prompts into precise, executable, tool-aware prompts with **minimal input and output token consumption** — simply by starting your request with `/superpower`.

## Installation & Usage

- **ChatGPT Skill:** Load the `skills/superpower` directory as a Skill and invoke it in chat using `/superpower`.
- **Custom Instructions (fastest ChatGPT setup):** Paste the ready-to-use instructions from `presets/custom-instructions.md` into *Personalization → Custom Instructions*. Then activate it by starting your request with `/superpower`.
- **Custom GPT or ChatGPT Projects:** Use the prepared instructions in `presets/custom-gpt.md` or `presets/chatgpt-projects.md`.
- **Local Plugin / Marketplace:** Place the repository alongside your marketplace configuration under the name `SuperPower`, then configure `marketplace.example.json`.

## Project Structure

- `skills/superpower/SKILL.md`: Core instructions, `/superpower` command, quality principles, and compression workflow.
- `skills/superpower/references/token-optimization.md`: Input/output token reduction, bilingual efficiency, and prompt caching strategies.
- `skills/superpower/references/tool-routing.md`: Lightweight tool selection and execution-level routing.
- `skills/superpower/references/templates.md`: Quick-selection guide and 9 modular templates, including ultra-compact prompts and Prompt Chaining.
- `skills/superpower/references/patterns.md`: Common mistakes, token-waste patterns, and optimization techniques.
- `skills/superpower/references/examples.md`: Practical before-and-after examples.
- `presets/`: Ready-to-use configurations for Custom Instructions, Custom GPTs, and Projects.
- `evals/prompt-evals.json`: Behavioral test scenarios for quality and safety evaluation.
- `docs/`: Dark, interactive RTL preview with prompt comparison and analysis tools.
- `scripts/validate.py`: Validates files, skill size budgets, preset character limits, and web assets.

## Core Principles

- **Maximum quality, minimum tokens:** Remove filler and redundant constraints while controlling output verbosity through techniques such as `no preamble`, `delta-only`, and `length cap`.
- **Minimal questioning:** Ask only when missing information would materially change the result.
- **No guessing:** Never fabricate model names, capabilities, parameters, or API identifiers.
- **Smart task decomposition:** Use Prompt Chaining for complex, multi-stage tasks instead of overloading a single prompt.
- **Security and precision:** Separate data from instructions, protect credentials, and define clear success criteria.

## License

Released under the **MIT License**, subject to the attribution and conditions in [LICENSE](LICENSE).

Base project: [Nidhin Joseph Nelson / prompt-master](https://github.com/nidhinjs/prompt-master).

