# Prompt Failure & Token-Waste Patterns

Use as a diagnostic checklist—fix the highest-impact defects without adding unnecessary rules.

| Priority | Failure / Waste Pattern | Repair |
|---|---|---|
| Critical | Task is unclear | Replace vague verbs with a concrete deliverable and action. |
| Critical | Target environment misidentified | Distinguish consumer app, API, CLI/IDE agent, workflow, and browser surfaces. |
| Critical | Unsupported model/tool flags | Verify capability or replace with tool-supported instructions. |
| Critical | Unsafe or overbroad agent permissions | Bound files, actions, and explicit approval gates. |
| High | Unconstrained output verbosity | Add explicit length caps, `no preamble/outro`, or strict output format. |
| High | Full-file reprint on small code edits | Require unified diff or modified blocks only. |
| High | Missing source/context | Include only relevant inputs, state, and prior decisions. |
| High | Conflicting instructions | Resolve conflict and state a single priority rule. |
| High | No completion condition | Define observable acceptance criteria. |
| High | No output contract | Specify format, language, length, and required fields. |
| High | Hallucination-prone factual task | Require retrieved citations (if supported) and explicit uncertainty/gap flags. |
| High | Scope creep | State what is in scope and what must remain unchanged. |
| High | Irreversible action without approval | Add stop gates for deletion, sending, purchasing, publishing, or deployment. |
| Medium | Cache-busting prompt order (API) | Move static rules, schemas, and examples above dynamic user input. |
| Medium | Heavy non-ASCII scaffolding (API/code) | Use compact English instructions + `Output language: [target]` when token economy matters. |
| Medium | Decorative roleplay & fluff | Remove *"world-class expert / think very carefully"* filler; keep role only if it shifts criteria. |
| Medium | Prompt prose bloat | Convert long paragraphs into tight `Key: Value` or bullet rules. |
| Medium | Redundant negative rules | Merge overlapping *"don't"* lines into one clear positive requirement. |
| Medium | Overloaded single request | Split into staged prompt chaining when tasks have separate review gates. |
| Medium | Hidden-reasoning request | Replace with concise rationale, assumptions, evidence, and checks. |
| Medium | Vague visual/video direction | Specify concrete composition, lighting, continuity, and shot order. |
| Medium | Repeated agent retries | Set a retry cap and require a blocker summary. |
| Low | Unnecessary few-shot examples | Use 1–2 examples only when format/behavior cannot be stated concisely. |
| Low | Excessive progress updates | Request final summary and blockers instead of step-by-step narration. |
| Low | Unnecessary placeholders | Infer safe defaults; keep placeholders only for unknowable inputs. |
| Low | Runtime settings inside prompt | Move temperature, token limits, and API options to setup notes. |

## Diagnostic order

1. Is the task executable, safe, and scoped to the right surface?
2. Are required context, output contract, and acceptance criteria explicit?
3. Are output tokens bounded (no preamble, delta-only edits, capped length)?
4. Can any instruction, example, or prose word be removed or compressed without losing reliability?

Optimize for clarity, verifiable output, and minimal total tokens (input + output) across fewer iterations.
