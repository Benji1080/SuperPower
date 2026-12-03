# Token Optimization Playbook

Use these techniques selectively during construction and repair. Never sacrifice clarity, safety boundaries, identifiers, or acceptance criteria just to shave a few words.

## 1. Where tokens are actually spent

- **Output tokens usually dominate cost and latency.** Unconstrained models add greetings, restate the question, explain obvious steps, or rewrite entire files.
- **Input bloat degrades attention.** Long decorative personas, duplicated rules, and unused template headings dilute critical constraints.

## 2. Output-token controls (highest leverage)

Add only the controls relevant to the deliverable:

- **No filler:** `Skip greetings, preamble, and closing summaries.`
- **Delta-only code edits:** `Output only modified functions or unified diff; do not reprint unchanged code.`
- **Strict format:** `Return valid JSON matching the schema only; no markdown prose.`
- **Bounded verbosity:** `Max 5 bullets, <=15 words each.` or `Give answer first, then at most 3 short rationale points.`
- **Stop on uncertainty:** `If required data is missing, state the missing item in one line and stop.`

## 3. Input-token compression

1. **Delete non-actionable fluff:** Remove phrases like *"You are a world-class genius expert with 20 years of experience"*, *"Think very carefully and give your absolute best"*, or *"Make sure everything is high quality"*.
2. **Use `Key: Value` over narrative prose:** Replace 3 sentences of setup with `Audience:`, `Format:`, `Constraints:`.
3. **Merge overlapping rules:** Collapse five similar negative rules into one positive requirement.
4. **Replace multi-shot redundancy:** Only include 1–2 examples when format or edge-case behavior cannot be stated in one clear rule.
5. **Summarize, do not dump:** Condense prior conversation history to active decisions and constraints.

## 4. Cross-lingual token efficiency (Persian & non-ASCII)

- Non-ASCII scripts (including Persian) typically consume noticeably more tokens per word than English in standard LLM tokenizers.
- **Rule of thumb:**
  - If the task is **creative writing, tone-sensitive copywriting, or user explicitly wants a Persian prompt**, write the prompt in clean, direct Persian.
  - If the task is **coding, data extraction, classification, API integration, or agent automation**, write the instruction scaffold in compact English and add `Output language: Persian.` (or `Respond in Persian.`) whenever the user agrees or asks for maximum token efficiency.

## 5. Prompt-caching layout (API & repeated workflows)

Order sections from **most static** to **most dynamic** so prefix caching can reuse earlier tokens across calls:

1. Core instructions & output contract (static)
2. JSON schema / few-shot examples (static)
3. Reference context / repository summary (semi-static)
4. Current task input / user query (dynamic — always last)

Never inject changing timestamps, request IDs, or dynamic user names at the top of a system prompt.

## 6. Compression safety check

Before finalizing a compressed prompt, verify you did NOT strip:
- exact file paths, API field names, or code symbols;
- safety, authorization, or stop-and-ask boundaries;
- edge-case handling or verification requirements.
