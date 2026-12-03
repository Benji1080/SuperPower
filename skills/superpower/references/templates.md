# Composable Prompt Structures

Pick the smallest template that fits the task. Remove unused headings and avoid padding simple tasks into long forms. For API/system prompts, keep static rules/schemas at the top and variable inputs at the bottom (cache-friendly order).

## Quick selector

| Situation | Structure |
|---|---|
| High-frequency API / simple command / tight token budget | **8. Ultra-compact** |
| Everyday ChatGPT / general assistant task | **1. Quick task** |
| Investigation, comparison, or fact-checked brief | **2. Research and analysis** |
| Repo edit, bug fix, or coding agent task | **3. Software implementation** |
| Multi-step UI/browser or external-tool agent | **4. Autonomous agent** |
| Visual generation or image editing | **5. Image / visual design** |
| Motion or multi-shot video | **6. Video / motion sequence** |
| Fixing or compressing an existing prompt | **7. Prompt repair / compress** |
| Large multi-gate task that loses focus in one shot | **9. Multi-stage prompt chain** |

## 1. Quick task

```text
Task: [specific action and deliverable]
Context: [only relevant background]
Output: [format, max length, language; no preamble/outro]
Constraints: [critical requirements]
```

## 2. Research and analysis

```text
Question / decision: [What needs to be answered or decided]
Scope: [Topic, time range, geography, exclusions]
Evidence: Use reliable sources; cite factual claims; separate verified facts, inference, and gaps. Do not invent citations.
Deliverable: [Format, length limit, language]
Evaluation: [Decision criteria, assumptions, limitations]
```

## 3. Software implementation

```text
Goal: [Observable outcome]
Context: [Stack, current behavior, exact files/symbols if known]
Scope: [In-scope edits; what must remain untouched]
Constraints: [Conventions, security, no unrequested deps/refactors]
Permissions: Proceed with reversible in-scope edits. Ask before destructive actions, migrations, secrets/permission changes, deployment, or scope expansion.
Acceptance: [Specific behavior and checks/tests to run]
Output: Root cause/summary (max 3 lines), changed files, modified code/diff only, and actual test results.
```

## 4. Autonomous agent / browser task

```text
Objective: [End result, not speculative click steps]
Starting state: [Known environment/account state]
Allowed actions: [Explicitly authorized actions]
Boundaries: Never expose secrets. Ask before deleting, purchasing, submitting, sending, publishing, deploying, or changing permissions.
Done when: [Observable final state and evidence]
```

## 5. Image / visual design

```text
Subject & action: [What is shown and why]
Style & lighting: [Medium, mood, palette, lighting]
Composition: [Framing, angle, aspect ratio, negative space]
Must include / keep unchanged: [Key details or reference constraints]
Avoid: [Only elements prone to appear; use tool-native syntax]
```

## 6. Video / motion sequence

```text
Concept: [One-sentence visual idea]
Shots: [Ordered beats; duration per shot if supported]
Motion & camera: [Subject action, camera move, transitions, continuity]
Look & format: [Style, palette, framing, aspect ratio]
Audio: [Voice/music/SFX/silent, if supported]
Constraints: [Tool limits and exclusions]
```

## 7. Prompt repair / compress

```text
Goal to preserve: [Core intent and non-negotiable rules]
Remove/fix: [Filler, contradictions, missing contract, bloat, unsupported flags]
Target: [Source tool if known] -> [Destination tool]
Deliver: [Compact upgraded prompt + 1-line summary of token/clarity gains]
```

## 8. Ultra-compact (Token-minimal)

```text
[Imperative action] on [input/target].
Output: [exact format, e.g., valid JSON / <=5 bullets], [language]. Skip intro/outro.
Rules: [2-3 essential constraints only].
Input: [DATA]
```

## 9. Multi-stage prompt chain (Split overloaded tasks)

Use only when separate stages need review gates or context pruning:

```text
Stage 1 (Plan/Extract):
Extract [structured spec / plan] from [input] as compact JSON or <=6 bullets. Skip prose.

Stage 2 (Execute from Stage 1 handoff):
Using only [APPROVED_STAGE_1_OUTPUT], produce [deliverable] within [constraints]. Output changes/deliverable only.

Stage 3 (Verify — optional):
Audit [STAGE_2_OUTPUT] against [acceptance criteria]. List only defects and exact fixes; return "PASS" if none.
```

## Optional modules

Append only when strictly needed:
- **Output brevity:** `No greetings/preamble/postamble. Return delta/changes only.`
- **Output schema:** One minimal JSON/type example when strict parsing matters.
- **Examples:** 1–2 representative input/output pairs (only if a rule alone cannot convey the pattern).
- **Validation:** Checks the target runtime can actually execute (require observed results).
- **Budget:** Cost, latency, token, or retry caps only where supported by the runtime.
