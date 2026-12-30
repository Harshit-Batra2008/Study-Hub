# Chapter 2: Core Techniques

This chapter covers the five workhorse techniques of everyday prompt engineering. For each technique, you get the underlying **principle**, a **bad vs improved** prompt, **why** the improved version works, **when to use it**, and its **limitations**.

---

## Prerequisites

- **Prior knowledge:** [Chapter 1: Foundations and Mental Model](01-foundations-and-mental-model.md) (5-part anatomy, XML delimiters, ambiguity rules, and role hierarchy).
- **Optional tools:** Python 3.x locally to run the `json.loads()` validation snippet in Section 2.

---

## 1. Zero-Shot vs Few-Shot Prompting

### Explanation

- **Zero-shot prompting** gives instructions and input with **no examples**. It relies on what the model already learned during training.
- **Few-shot (multishot) prompting** includes a small set of concrete input/output pairs (typically **3 to 5** canonical examples) wrapped cleanly in `<examples>` and `<example>` tags.

Examples act like "pictures worth a thousand words" (Anthropic *Context Engineering*). Instead of writing ten paragraphs trying to describe an exact tone, classification boundary, or formatting quirk, you show the model the pattern directly so it continues the distribution you demonstrated.

### Bad prompt (zero-shot on a fuzzy classification boundary)

```text
Classify this support ticket as Billing, Bug, or Feature. Be accurate and don't add extra text.

Ticket: "The export button downloads a blank CSV whenever a row has a comma in the name, and honestly I'd rather get a refund if this isn't fixed soon."
```

### Improved prompt (balanced, diverse few-shot with XML tags)

```xml
Classify each customer ticket into exactly one label: Bug, Billing, or Feature.
Precedence rule: if a ticket mentions both a broken product behavior and a refund threat, label it Bug.
Output only the single label.

<examples>
  <example>
    <ticket>I was charged twice for my Pro plan on March 3.</ticket>
    <label>Billing</label>
  </example>
  <example>
    <ticket>Could you add dark mode to the mobile settings page?</ticket>
    <label>Feature</label>
  </example>
  <example>
    <ticket>Password reset links return a 500 error; cancel my invoice if you cannot fix this.</ticket>
    <label>Bug</label>
  </example>
  <example>
    <ticket>I upgraded mid-month and expected a prorated credit, not the full fee.</ticket>
    <label>Billing</label>
  </example>
</examples>

<ticket>The export button downloads a blank CSV whenever a row has a comma in the name, and honestly I'd rather get a refund if this isn't fixed soon.</ticket>

Return only the single label (`Bug`, `Billing`, or `Feature`) with no XML tags, quotes, or extra commentary.
```

*(Historical note: older Claude 3 examples sometimes ended with an unclosed `<label>` assistant prefill as a continuation cue; explicit formatting instructions or Structured Outputs are cleaner and avoid HTTP 400 errors on Claude 4.6+ APIs that removed terminal assistant prefills.)*

### Why it works better

- Shows the exact **precedence boundary** (`Bug` beats `Billing` refund threat) using a parallel example instead of hoping the model infers it.
- Balances labels across categories so the model does not drift toward whichever label appeared most often.
- Mirrors the exact output format (one word, no punctuation or explanation).

### When to use

- Strict tone, voice, or phrasing that prose struggles to capture.
- Subtle classification rules or ambiguous edge cases.
- Custom extraction or transformation formats (e.g., turning free text into a specific note style).

### Limitations and traps

- **Label bias & order bias:** Repeating one label heavily (or always putting the tricky class last) biases predictions. Keep labels balanced and vary order.
- **Format mimicry:** Accidental typos, extra spaces, or boilerplate in your examples get copied faithfully.
- **Edge-case bloat:** Stuffing 25 niche examples wastes attention budget. Curate 3 to 5 *diverse, canonical* examples instead.
- **Reasoning-model nuance:** OpenAI's reasoning guide advises starting **zero-shot** with reasoning models and adding few-shot examples only if outputs miss a requirement.

---

## 2. Structured Outputs (Tables, Markdown, XML, and JSON)

### Explanation

Free-form prose is easy to skim and hard to consume in scripts, spreadsheets, or grading workflows. Asking for an explicit **output schema** turns an LLM into a reliable data transformer.

Three reliability tiers exist:

1. **Markdown tables / labeled XML tags** (great for human readers and simple regex parsing, e.g., `<summary>...</summary>`).
2. **Prompt-specified JSON + local validation** (specify keys, types, allowed enums, null policy, and parse with `json.loads()` plus a retry loop if parsing fails).
3. **API-level Structured Outputs / JSON Schema enforcement** (supported by modern OpenAI and Anthropic APIs): constrains decoding against a strict JSON Schema (`required` fields, `additionalProperties: false`, enum limits). This guarantees syntactic compliance, unlike prompt-only "JSON mode."

> **Model-version note:** Older Claude 3 tutorials (`05_Formatting_Output_and_Speaking_for_Claude`) suggested prefilling the assistant message with `{` to force JSON. On **Claude 4.6 and newer**, terminal assistant prefills return **HTTP 400**. Use explicit schema instructions or API Structured Outputs instead.

### Bad prompt

```text
Read this bug report and give me all the important info in JSON.

"Checkout crashed on Safari 18 when promo code SAVE20 was entered. Worked fine on Chrome. Happens every time."
```

### Improved prompt (explicit schema, enums, null rule, no fences)

```text
Extract bug report metadata from <report> and return ONLY valid JSON matching the schema below.
Do not wrap the output in markdown code fences or add commentary.

Rules:
- Use null if a field is not stated in <report>. Never guess missing fields.
- "severity" must be one of: "low", "medium", "high", "unknown".
- "reproducible" must be true, false, or null.

Schema:
{
  "component": "string | null",
  "environment": "string | null",
  "reproducible": "boolean | null",
  "severity": "low | medium | high | unknown",
  "trigger": "string | null",
  "summary": "string (max 15 words)"
}

<report>
Checkout crashed on Safari 18 when promo code SAVE20 was entered. Worked fine on Chrome. Happens every time.
</report>
```

Expected valid JSON output (verified parseable by Python `json.loads()`):

```json
{
  "component": "checkout",
  "environment": "Safari 18",
  "reproducible": true,
  "severity": "unknown",
  "trigger": "Entering promo code SAVE20",
  "summary": "Checkout crashes consistently on Safari 18 when SAVE20 is applied"
}
```

*(Notice `severity` is `"unknown"`, not guessed as `"high"`, because the report never stated severity.)*

### Validate in code (never trust prompt-only JSON blindly)

```python
import json

REQUIRED_KEYS = {"component", "environment", "reproducible", "severity", "trigger", "summary"}
ALLOWED_SEVERITY = {"low", "medium", "high", "unknown"}

data = json.loads(raw_model_output)  # raises JSONDecodeError on invalid JSON
assert set(data.keys()) == REQUIRED_KEYS
assert data["severity"] in ALLOWED_SEVERITY
assert data["reproducible"] in (True, False, None)
```

### Why it works better

- Pins exact key names, value types, allowed enums, and the `null`/`"unknown"` escape hatch so downstream code does not crash or silently accept invented defaults.
- Eliminates chatter (`"Sure! Here is the JSON:"`) that breaks `json.loads()`.

### When to use

- Feeding model outputs into Python scripts, CSVs, databases, grading harnesses, or UI tables.
- Comparing 10 documents side by side (Markdown table with fixed columns).

### Limitations

- **Syntax != Truth:** Valid JSON can still contain factually wrong values. Always validate *semantics* (grounding, ranges, business rules), not just JSON syntax.
- **Formatting overhead hurts reasoning:** Forcing a model to emit a bare JSON answer *first* without reasoning space can lower accuracy on hard tasks. Include a short `"evidence"` or `"reasoning"` field *before* `"verdict"`, or split reasoning and formatting into two steps.

---

## 3. Step-by-Step Decomposition (Classic CoT vs Reasoning Models)

### Explanation

Asking a model to jump straight to a final verdict on a tricky multi-step problem forces it to commit to token 1 of its answer before working through constraints. Breaking the reasoning into intermediate steps lets later tokens condition on earlier deductions.

Classic **Chain-of-Thought (CoT)** patterns (Anthropic tutorial `06_Precognition`) include:
- Writing brief analysis inside `<scratchpad>` tags before `<answer>`.
- Listing the best evidence for *both sides* (`<arg_for>`, `<arg_against>`) before classifying nuanced sentiment.

### Modern caveat: reasoning models and adaptive thinking

- **Standard / non-reasoning / fast models** (or when thinking is disabled): explicit step-by-step decomposition reliably boosts accuracy on arithmetic, logic, parsing, and multi-rule checks.
- **Reasoning models & adaptive-thinking modes** (e.g., OpenAI reasoning models, Claude 4.6+ adaptive thinking): give a **clear goal, constraints, and verification criteria**, and let the model choose its intermediate steps. Hand-crafted rigid step scripts can actually constrain better reasoning.
- **Classifier caveat:** Current Anthropic docs warn that some models with safety classifiers may **refuse** prompts explicitly demanding verbatim hidden reasoning inside `<thinking>` tags. Ask for a concise visible explanation or summary of key steps, or use the API's built-in thinking feature instead.

### Bad prompt

```text
Is this change safe to deploy right now? Answer Yes or No.

Diff: Changed cache TTL from 300s to 0s on `/api/feed` (12,000 req/min). Database pool max is 20 connections. Each feed query takes 45ms.
```

### Improved prompt

```text
Decide whether the change below is safe to deploy without capacity changes.

Change: Cache TTL on `/api/feed` reduced from 300s to 0s.
Traffic: 12,000 requests/min (200 requests/sec).
Database: Pool size = 20 connections; average feed query duration = 45ms.

Before giving your verdict:
1. Compute the minimum average concurrent DB connections required at 100% cache miss rate (Little's Law: L = lambda * W).
2. Compare against pool capacity and note any missing factors (burst traffic, retries, other endpoints).
3. Conclude with: Safe / Not safe / Needs load test, plus one concrete next step.
```

*(Note: 200 req/s × 0.045 s = 9 average connections, which fits under 20 on average, yet ignores spikes, slow queries, and other endpoints sharing the pool.)*

### Why it works better

- Surfaces the exact quantitative check (`L = lambda * W`) before the verdict, preventing a hasty `"Yes"` or `"No"`.
- Explicitly asks for missing factors so uncertainty is visible.

### When to use

- Math, capacity estimation, code tracing, logic puzzles, policy compliance checks, and nuanced judgment calls.

### Limitations

- **Order sensitivity:** Anthropic's Notebook 06 demonstrates that on borderline cases, asking for `<negative-argument>` before `<positive-argument>` (vs the reverse) can actually **flip** the final label. Test both orders on high-stakes classifiers.
- **Cost & latency:** Extra output tokens cost money and time; skip CoT for trivial lookups or boilerplate reformatting.

---

## 4. The Iterative Prompt Refinement Loop

### Explanation

Both DeepLearning.AI (which dedicates an entire lesson to *Iterative* prompting) and Anthropic's docs emphasize the same truth: **nobody writes an optimal prompt on draft one.** Prompt engineering is an empirical engineering loop:

```text
1. Define success criteria + 3 to 5 realistic test inputs (include 1 edge case)
2. Draft the simplest clear prompt
3. Run it across ALL test inputs (not just one)
4. Inspect failures -> diagnose the root cause (ambiguity? missing rule? bad delimiter? noisy context?)
5. Change ONE variable to address that specific failure
6. Re-run ALL test inputs to confirm the fix AND catch regressions
```

### Bad workflow (vibe-tweaking)

```text
Draft 1 fails on an edge case -> rewrite the whole prompt, add 4 capitalized warnings ("MUST", "NEVER", "CRITICAL"), re-run ONLY the failing input, declare victory.
```

### Improved workflow (single-variable iteration log)

Suppose you want a prompt that summarizes lecture notes for exam prep:

- **v1 (baseline):** `"Summarize these lecture notes."`
  - *Observed failure:* 500-word essay paraphrasing examples; omits formulas and never flags unclear spots.
- **v2 (add audience + format + cap):** Added `"Audience: undergrad exam prep. Output: max 5 bullets of core concepts + separate 'Formulas' section. Max 150 words."`
  - *Observed failure:* Format great on 4 inputs, but invented a formula definition on a messy transcript snippet.
- **v3 (add grounding rule):** Added `"Copy formulas verbatim from <notes>; if a symbol is undefined in <notes>, write [undefined]."`
  - *Result:* Passed all 5 inputs with no regression.

**Production tip (OpenAI guide):** Keep prompts in **version control** alongside your code, just like source files, with representative test fixtures and pinned model snapshots.

### Why it works better

- Changing one variable at a time isolates *what* actually fixed the failure.
- Re-running earlier passing inputs prevents fixing case B by breaking case A.

### When to use

- Always, for any prompt you will reuse more than twice or embed inside a script/app.

### Limitations

- **Overfitting to 2 inputs:** Fixing a prompt strictly for two sample inputs can make it brittle on real traffic. Keep held-out edge cases.
- **Wrong lever:** If failures come from missing source docs, a too-weak model, or bad tool definitions, tweaking wording will plateau.

---

## 5. Reusable Prompt Templates

### Explanation

When you repeat a task (code review, study quiz, PR summary, data extraction), retyping instructions wastes time and drifts in quality. A **reusable prompt template** separates:
- **Static scaffold:** role, rules, output schema, and optional examples (reusable & cache-friendly).
- **Dynamic slots:** clearly named `[PLACEHOLDERS]` wrapped inside XML tags or fenced blocks.

Anthropic's Notebook 09 (*Complex Prompts from Scratch*) offers a 10-element blueprint (role/task context, tone, detailed rules + "out", examples, input data, immediate task, reasoning cue, output format, and historically prefill). Its best practical advice: **you rarely need all 10 elements.** Start with the few that matter; add more only when testing exposes a gap.

### Bad prompt (copy-pasted prose with no slots)

```text
Hey can you convert my meeting notes into action items like you did last time, keeping the same format please? Here: talked to Priya she'll ship auth fix Tue, maybe Ben looks at tests later, also we still need API key rotation docs.
```

### Improved prompt (modular reusable template)

```xml
# Role
You extract clear action items from raw meeting notes for an engineering team.

# Rules
- List only concrete actions mentioned in <notes>. Do not invent owners or deadlines.
- If an owner or deadline is missing, write "Unassigned" or "TBD".
- Mark tentative language ("maybe", "later") with [tentative].

# Output Format
Markdown table with columns: Action | Owner | Due | Status / Notes
Follow with one line listing "Open questions:" or "None."

# Input
<notes>
[PASTE RAW MEETING NOTES HERE]
</notes>

Extract the action items from <notes>.
```

### Why it works better

- Zero re-explanation every week; identical structure makes outputs comparable across meetings.
- Placeholders wrapped in tags prevent notes from colliding with rules.

### When to use

- Recurring workflows for coding, studying, writing, triage, or team ops.

### Limitations

- Templates go stale as tasks evolve or models change. Review templates periodically and prune obsolete rules.

---

## Common Mistakes

- **Unbalanced few-shot labels:** Showing three `Bug` examples and one `Feature` example skews borderline predictions toward `Bug`.
- **Treating valid JSON as truthful JSON:** Passing `json.loads()` proves syntax only; invented dates, severities, or labels still slip through without `null`/`"unknown"` rules and grounding.
- **Using assistant prefill `{` on newer APIs:** Works in older Claude 3 tutorials, but fails with HTTP 400 on Claude 4.6+ models.
- **Micromanaging reasoning models:** Rigid step-by-step scripts can constrain reasoning or adaptive-thinking models that work better with clear goals, constraints, and verification criteria.
- **Changing five things at once during iteration:** Multi-variable rewrites hide what helped and silently break previously passing inputs.

---

## Practical Exercises

1. **Balance a few-shot classifier:** Extend the support-ticket example with a fourth label (`Account Access`) and write 4 balanced `<example>` entries including one borderline case where a locked user also asks about billing.
2. **Validate extracted JSON:** Save the Section 2 JSON output (and a deliberately broken sample with a missing key or invalid `severity`) into a Python script and verify your assertion checks catch the bad sample cleanly.
3. **Run a 3-version iteration log:** Take one messy paragraph of notes, design 3 test cases (normal, missing fields, noisy/ambiguous), and evolve a prompt from `v1` -> `v2` -> `v3` changing **one variable per step**. Record each failure mode before editing.

---

## Quick Revision

| Technique | Best fit | Main trap |
| --- | --- | --- |
| **Few-shot (3 to 5 examples)** | Subtle tone, formatting, or boundary rules | Label/order bias; edge-case bloat; start zero-shot on reasoning models |
| **Structured JSON / schemas** | Downstream scripts, tables, parsers | Syntax != truth; always validate keys/enums + allow `null` |
| **Step-by-step decomposition** | Math, tracing, multi-rule logic (non-reasoning/fast models) | Option-order flips on borderline cases; extra token cost |
| **Iterative refinement loop** | Any reused prompt | Vibe-tweaking multiple variables; testing only one happy path |
| **Reusable templates** | Recurring workflows | Stale rules across model updates; prune unused elements |

---

## Self-Test Questions

1. Why should few-shot examples stay balanced across labels?
   - Answer: Models pick up label frequencies and ordering from the prompt. If 3 of 4 examples are labeled `Bug`, the model becomes biased toward predicting `Bug` on borderline inputs.
2. What is the difference between valid JSON and truthful JSON?
   - Answer: Valid JSON (`json.loads()` succeeds) checks only syntax. It does not guarantee the extracted facts are accurate, supported by the input, or free of guessed values. Schema checks plus source grounding are still required.
3. Why can replacing assistant prefill `{` with Structured Outputs prevent breakage?
   - Answer: Newer API generations (e.g., Claude 4.6+) reject terminal assistant prefills with HTTP 400, whereas Structured Outputs enforce a declared JSON Schema cleanly at the API level.
4. In the iterative refinement loop, why change only one variable per run?
   - Answer: Changing five things at once hides which edit fixed the bug, which edit did nothing, and which edit silently hurt another test case.
5. How does prompting a reasoning model differ from prompting a classic non-reasoning model for step-by-step tasks?
   - Answer: Non-reasoning models often benefit from explicit intermediate steps (`<scratchpad>`), while reasoning or adaptive-thinking models generally perform better when given a clear goal, constraints, and verification criteria (and starting zero-shot before adding examples).

---

## Sources

- [Anthropic Prompt Engineering Interactive Tutorial (`Anthropic 1P`)](https://github.com/anthropics/prompt-eng-interactive-tutorial/tree/master/Anthropic%201P) (`05_Formatting_Output_and_Speaking_for_Claude`, `06_Precognition_Thinking_Step_by_Step`, `07_Using_Examples_Few-Shot_Prompting`, `09_Complex_Prompts_from_Scratch`)
- [Anthropic Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OpenAI Reasoning Models Guide](https://developers.openai.com/api/docs/guides/reasoning)
- [OpenAI Structured Outputs Guide](https://developers.openai.com/api/docs/guides/structured-outputs)
- [DeepLearning.AI: ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)
- [Anthropic: Effective Context Engineering for AI Agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

---

**Next:** [Chapter 3: Advanced Practical Techniques](03-advanced-practical-techniques.md) (prompt chaining, context management, grounding, RAG & tools conceptually, evaluation, prompt injection defense, and workflows vs agents).
