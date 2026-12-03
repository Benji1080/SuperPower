# Composable Prompt Structures

Choose only the modules needed. These are building blocks, not mandatory forms. Remove empty headings and never force every task into a long template.

## 1. Quick task

```text
Task: [specific action and deliverable]
Context: [only relevant background]
Output: [format, length, language]
Constraints: [critical requirements]
```

## 2. Research and analysis

```text
Question / decision:
[What needs to be answered or decided]

Scope:
[Topic, time range, geography, included/excluded areas]

Evidence:
Use reliable, relevant sources. Cite factual claims. Separate verified facts, interpretation, and uncertainty. Do not invent citations or fill evidence gaps with guesses.

Deliverable:
[Summary / comparison / recommendation / report / table]

Evaluation:
[Decision criteria, assumptions, limitations, and checks]
```

## 3. Software implementation

```text
Goal:
[Observable outcome]

Project context:
[Relevant stack, current behavior, files, prior decisions]

Scope:
[Files/functions to inspect or modify; what must remain untouched]

Constraints:
[Compatibility, dependencies, performance, security, conventions]

Permissions:
Proceed with authorized, reversible in-scope work. Ask before destructive changes, migrations, secrets/permissions changes, external publication, deployment, purchases, or scope expansion unless explicitly authorized.

Acceptance:
[Specific behavior and tests]

Final report:
Changed files, commands/tests actually run, results, and remaining risks.
```

## 4. Autonomous agent / browser task

```text
Objective:
[End result, not a speculative sequence of clicks]

Starting state:
[Known account/project/environment state]

Allowed actions:
[Explicitly authorized actions]

Boundaries:
Do not expose secrets. Do not delete, purchase, submit, send, publish, deploy, or change permissions without explicit authorization for that action.

Stop and ask if:
[Irreversible action, missing authorization, unexpected cost, ambiguous identity, or material scope change]

Done when:
[Observable final state and evidence]
```

## 5. Image / visual design

```text
Subject and purpose:
[What is shown and why]

Visual direction:
[Style, mood, palette, materials, lighting]

Composition:
[Framing, viewpoint, hierarchy, negative space, aspect ratio]

Required details:
[Must-have elements and text, if any]

Avoid:
[Specific unwanted outcomes]

Tool compatibility:
Use only syntax and parameters supported by [target model/tool].
```

## 6. Video / motion sequence

```text
Concept:
[One-sentence visual idea]

Sequence:
[Shots or beats in order; duration per shot if supported]

Motion:
[Subject movement, camera movement, transitions, continuity]

Visual system:
[Style, palette, typography, framing, aspect ratio]

Audio:
[Voice, music, effects, sync requirements, or silent]

Delivery:
[Duration, resolution, file format, editable/source requirements]

Constraints:
[Tool-specific limits and prohibited elements]
```

## 7. Existing prompt repair / decompiler

```text
Preserve:
[Original intent, non-negotiable details]

Fix:
[Ambiguity, contradictions, missing context, format, scope, unsupported controls]

Target:
[Source tool if known] -> [destination tool]

Deliver:
[Rewritten prompt / annotated diagnosis / simplified prompt / staged prompts]
Do not add features or change intent without explaining why.
```

## Optional modules

Append only when useful:

- **Examples:** provide 1–3 representative input/output pairs, including an edge case.
- **Output schema:** include a concrete schema or sample when machine-readable output matters.
- **Memory/context:** summarize only the relevant established decisions; do not dump the entire conversation.
- **Validation:** list checks the target can actually perform and require results, not claims.
- **Iteration:** specify what feedback to use and what must remain unchanged.
- **Budget:** set cost, latency, token, or tool-call limits only when the target runtime exposes them.
