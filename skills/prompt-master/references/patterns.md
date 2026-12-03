# Prompt Failure Patterns

Use as a diagnostic checklist, not as a requirement to add every rule. Fix the highest-impact issue first.

| Priority | Failure | Repair |
|---|---|---|
| Critical | Task is unclear | Replace vague verbs with a concrete deliverable and action. |
| Critical | Target environment is misidentified | Distinguish app, API, CLI, IDE, workflow, and agent surfaces. |
| Critical | Prompt requests unsupported features | Verify capability or remove/qualify the instruction. |
| Critical | Unsafe or overbroad agent permissions | Bound files, actions, and approval points. |
| High | Missing source/context | Include only relevant inputs, project state, and prior decisions. |
| High | Conflicting instructions | Resolve the conflict and state one priority rule. |
| High | No completion condition | Define observable acceptance criteria. |
| High | No output contract | Specify format, language, length, and required fields. |
| High | Hallucination-prone factual task | Require evidence, citations when available, and uncertainty labels. |
| High | Scope creep | State what is in scope and what must remain unchanged. |
| High | Unclear tool access | Name available tools and distinguish them from unavailable tools. |
| High | Irreversible action without approval | Add stop conditions for deletion, sending, purchasing, publishing, or deployment. |
| Medium | Overloaded single request | Split only when deliverables have separate dependencies or review gates. |
| Medium | Excessive role-play | Keep a role only when expertise changes the result. |
| Medium | Vague visual direction | Specify concrete composition, palette, lighting, materials, and style. |
| Medium | Generic image parameters | Use only syntax supported by the exact image model. |
| Medium | Unspecified video continuity | Define shot order, subject consistency, camera motion, and transitions. |
| Medium | Prompt too verbose | Remove repetition, decorative frameworks, and non-actionable adjectives. |
| Medium | Too many prohibitions | Prefer clear positive requirements; retain only meaningful exclusions. |
| Medium | Missing edge cases | Add examples or tests for important boundary conditions. |
| Medium | Unclear data mapping | Specify source fields, transformations, destination fields, and error paths. |
| Medium | Hidden-reasoning request | Replace with concise rationale, assumptions, evidence, and checks. |
| Medium | Unbounded research | Set time range, source quality, geography, and question boundaries. |
| Medium | Repeated agent retries | Set a retry limit and require a blocker report. |
| Low | Unnecessary few-shot examples | Use examples only when format or behavior is hard to describe. |
| Low | Excessive progress updates | Request milestone summaries and blockers, not constant narration. |
| Low | Unnecessary placeholders | Infer safe defaults; leave placeholders only for unknowable inputs. |
| Low | Overly rigid structure | Use only headings that materially improve execution. |
| Low | Unverified model claims | Remove model rankings and exact IDs unless verified. |
| Low | Runtime settings embedded in prompt | Move temperature, effort, token limits, and API options to setup notes. |
| Low | No final handoff | Ask for deliverable location, changed files, actual checks, and unresolved issues. |

## Diagnostic order

1. Is the task executable and safe?
2. Is the correct tool/surface identified?
3. Is the needed context available?
4. Are scope and permissions clear?
5. Is the output contract explicit?
6. Can success be verified?
7. Can any instruction be removed without reducing reliability?

Do not optimize for the mythical guarantee of a perfect first response. Optimize for clarity, evidence, and fewer avoidable iterations.
