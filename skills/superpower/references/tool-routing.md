# Tool Routing

Use this as a capability guide, not a catalog of guaranteed features. Read only the section matching the user's surface. Never copy a model ID or runtime parameter from an example without verifying official documentation.

## Quick index

- Surfaces: Consumer app | API | CLI/IDE agent | Workflow builder | Browser agent
- Providers: OpenAI/ChatGPT | Anthropic/Claude | Google Gemini | xAI/Grok | Open-weight/local
- Domains: Coding agents | Research | Image | Video | Audio | 3D/ComfyUI | Automation

## First identify the execution surface

- **Consumer app:** Controls are limited to UI options. Omit API parameters (`temperature`, `top_p`, JSON-schema objects) unless the user configures an API client.
- **API:** Separate static system instructions from dynamic user input (cache-friendly order). Specify structured output, tool contracts, and runtime limits outside the prompt text unless configuration is requested.
- **CLI / IDE / coding agent:** Anchor to repo paths, current state, permitted edits, delta-only output, and actual test commands.
- **Workflow builder:** Specify trigger, event payload, transformations, field mapping, retries, idempotency, and error handling.
- **Browser / computer agent:** State desired end state and boundaries; require approval before submit, purchase, send, publish, or delete.

## General chat and reasoning models

- Lead with deliverable, key constraints, and output shape; skip greetings and decorative personas.
- Keep routine requests to 2–5 tight lines; add headings only for multi-part work.
- Request citations/evidence only when the surface has retrieval/search; separate verified facts from inference.
- For analysis, ask for conclusions, assumptions, criteria, and concise rationale—never hidden reasoning.
- Match model effort/latency/cost to task complexity without inventing model rankings.

## OpenAI / ChatGPT / Codex

- Distinguish **ChatGPT** (chat), **ChatGPT Projects / Custom GPTs** (persistent instructions + uploaded files), **Codex CLI/IDE** (repo agent), and **OpenAI API**.
- Preserve the user's selected model; never hardcode or guess model IDs.
- For Custom Instructions or Project instructions: keep rules ultra-compact and universal so they do not bloat every turn's context window.
- For ChatGPT consumer tasks: bound output length explicitly (`bullet cap`, `table`, or `no intro/outro`) to cut unnecessary verbosity.
- Verify current model IDs, structured-output options, reasoning controls, and tool support in official OpenAI docs before citing exact values.

## Anthropic / Claude / Claude Code

- Separate Claude consumer app, API, and Claude Code; do not assume identical tools or permissions.
- For Claude Code: specify repo context, exact edit scope, constraints, acceptance checks, and stop conditions for destructive or external actions.
- Use XML-style tags only when separating long mixed inputs improves reliability.
- Verify current model IDs and API controls; do not prescribe obsolete thinking-budget parameters.

## Google Gemini / AI Studio / Antigravity

- Distinguish Gemini app, AI Studio, Gemini API, and agentic IDE surfaces.
- For multimodal/long-context tasks: specify which files/media are supplied and exact extraction fields or schema.
- For UI/code generation: state stack and constraints explicitly; prohibit unrequested scaffolding or extra dependencies.
- Verify current model IDs, context limits, and tool availability against official Google documentation.

## xAI / Grok & other hosted/open-weight models

- Distinguish native Grok/API from third-party routers (which may strip native search or tool features).
- For open-weight/local models: prefer flat, explicit instructions and strict output schemas; consider actual configured context length rather than advertised maximums.

## Coding assistants and autonomous agents

Applies to Cursor, Windsurf, GitHub Copilot, Cline, Aider, Devin, Codex, Claude Code, and similar tools:
- Name exact files/symbols when known; otherwise require inspection before editing.
- Preserve existing architecture; prohibit unrequested refactors or new dependencies.
- Request changed-file summary, minimal diff/patch or changed blocks (not full-file reprints), and actual command/test output.
- Set stop-and-ask gates for deletion, DB migrations, secrets, permissions, deployment, publication, or purchases.

## Research and answer engines

- Define question, time window, geography, source bar, and deliverable format.
- Require citations for retrieved claims; require explicit flagging of gaps or conflicting sources.

## Image, video, audio, and 3D workflows

- **Image:** Distinguish **generation** vs **editing** (reference + invariant parts + exact delta). Use only syntax supported by the target model; never assume universal negative prompts, weights, or seeds.
- **Video:** Specify subject/action, shot order, camera motion, duration, aspect ratio, continuity, and audio only if supported; split long stories into individual shots.
- **Audio/Voice:** Specify voice style, language, pacing, pronunciation, and format where supported; for music, specify mood, tempo, instrumentation, and structure.
- **3D / ComfyUI:** State target engine/format and installed workflow/checkpoint before naming node parameters; never invent universal sampler/CFG/step defaults.

## Automation and integrations

For Zapier, Make, n8n, and similar systems: define trigger, input payload, transforms, destination mapping, retries, idempotency, and error alerts. Treat credentials as configured secrets, never raw prompt text.

## Unknown or custom tools

Map to the closest capability category, state any compatibility assumption briefly, and ask one focused question only if unknown tool limits decide the solution.
