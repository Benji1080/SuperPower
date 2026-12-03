# Tool Routing

Use this as a capability guide, not a catalog of guaranteed features. Products, models, names, and controls change; verify exact details in current official documentation when they matter. Never copy a model ID or parameter from an example without checking the target endpoint.

## First identify the execution surface

- **Consumer app:** prompt controls are limited to what the UI exposes. Do not include API-only parameters.
- **API:** specify the endpoint, model, input/output contract, tools, structured-output mode, and runtime controls only when verified.
- **CLI / IDE / coding agent:** anchor the task to repository paths, current state, permitted edits, and test commands.
- **Workflow builder:** specify trigger, event, actions, field mapping, error handling, and authentication assumptions.
- **Browser / computer agent:** state the desired outcome and constraints; require approval before submission, purchase, sending, or other consequential actions unless explicitly authorized.

## General chat and reasoning models

- Lead with the task, relevant context, constraints, and output shape.
- Keep simple requests short; use headings for complex tasks.
- For factual work, request evidence and citations only if the environment can retrieve sources.
- For analysis, request conclusions, assumptions, decision criteria, concise rationale, and checks—not private reasoning.
- Avoid universal claims about which model is best. Match complexity, latency, context needs, modality, and cost to the user's actual environment.
- Do not assume a model's consumer-app behavior matches its API behavior.

## OpenAI / ChatGPT / Codex

- Distinguish ChatGPT, ChatGPT Work, Codex CLI/IDE, and API. Their tools, controls, and permissions are not interchangeable.
- Preserve the model already selected by the user. Do not infer the selected model from the product name.
- Use concise instructions for routine work; for repository tasks specify goal, context, scope, constraints, approval boundaries, done criteria, and verification.
- Keep API and harness settings outside the prompt unless the user explicitly asks for configuration.
- Verify current model IDs, endpoint compatibility, tool calling, reasoning controls, and product labels in official OpenAI documentation before giving exact values.

## Anthropic / Claude / Claude Code

- Separate Claude consumer app, API, and Claude Code. Do not assume identical tools or controls.
- For Claude Code, provide repository context, exact scope, desired changes, constraints, acceptance checks, and stop conditions for destructive or external actions.
- XML-style tags can help separate long mixed inputs, but are optional; use only when they improve clarity.
- Do not prescribe obsolete thinking-budget parameters. Verify current model names and supported API controls before including them.
- Use subagents only for independent work that benefits from parallel investigation; define each deliverable.

## Google Gemini / AI Studio / Antigravity

- Distinguish Gemini app, AI Studio, API, and agentic IDE surfaces.
- For long-context or multimodal tasks, identify which files/media are supplied and what the model should extract from them.
- Specify output schema and validation for structured data.
- For UI/code generators, state the stack and features explicitly; prohibit unrequested scaffolding and additions.
- Verify current model IDs, context limits, thinking controls, and tool availability before specifying them.

## xAI / Grok

- Distinguish Grok consumer products from xAI API and any third-party gateway.
- For current facts, request web or platform search only if the target surface actually provides it, and require source links.
- Verify model IDs, API compatibility, and tool names from current official documentation. Never assume a third-party router exposes the full native feature set.

## Other hosted and open-weight models

- Identify provider, model family, serving framework, and mode (if relevant).
- Prefer flat, explicit instructions for smaller or less reliable instruction-following models.
- For local models, account for context length, quantization, available tools, and hardware only when known.
- Do not assume that a model's advertised context window is fully usable in a particular runtime.

## Coding assistants and autonomous agents

Applies to Cursor, Windsurf, GitHub Copilot, Cline, Aider, Devin, SWE agents, Claude Code, Codex, and similar systems.

- Name exact files/functions when known; otherwise ask the agent to inspect and report candidates before editing.
- Preserve existing architecture and conventions. Avoid broad refactors and new dependencies unless requested.
- Separate read-only inspection, in-scope edits, tests, and external actions.
- Define stop-and-ask conditions for data deletion, migrations, secrets, permission changes, purchases, deployment, publication, or unrelated scope.
- Require actual test output and a changed-file summary; never ask for repetitive progress narration.

## Research and answer engines

- Specify research question, time range, geographic scope, source quality, and deliverable.
- Require citations for claims that depend on retrieved sources; distinguish source facts from inference.
- Ask the system to flag gaps and conflicting evidence. Do not ask it to fabricate a complete answer when evidence is missing.

## Image generation and editing

First distinguish **generation** from **editing**.
- Generation: subject, action, environment, style, composition, lighting, palette, aspect ratio, and must-avoid elements as relevant.
- Editing: identify the reference image, what must remain unchanged, and the exact delta.
- Adapt syntax to the specific model/tool. Do not assume universal negative prompts, weights, seeds, or parameter names.
- For consistent characters or series, define a compact reference specification and continuity rules.

## Video and animation generation

Specify subject/action, shot progression, camera movement, duration, aspect ratio, visual style, continuity, motion constraints, and audio requirements when supported.
- Distinguish text-to-video, image-to-video, video editing, and timeline-based tools.
- Break complex sequences into shots when the target tool has limited duration or weak temporal control.
- Do not invent duration limits, resolution options, audio support, or camera controls.

## Audio and voice tools

Specify speaker/voice reference, language, pronunciation, delivery, pacing, emotion, pauses, and output format only where supported.
For music or sound design, describe mood, tempo, instrumentation, structure, and loop/transition requirements; verify tool capabilities before naming technical controls.

## 3D, game assets, and node workflows

- State target engine/platform, asset type, style, scale, topology/rigging needs, file format, and technical constraints.
- For node-based tools such as ComfyUI, identify the installed workflow and checkpoint/model before using model-specific syntax or settings.
- Do not prescribe sampler, CFG, steps, dimensions, or weights as universal defaults.

## Automation and integrations

For Zapier, Make, n8n, and similar systems, specify trigger, source data, transformations, destination action, field mapping, retries, idempotency, and error notifications. Treat credentials as preconfigured secrets, never prompt text.

## Unknown or custom tools

Map the task to the closest capability category. State the assumption if compatibility may vary. Ask one focused question only if the unknown tool's actual capabilities determine the solution.
