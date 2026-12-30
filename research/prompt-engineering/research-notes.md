# Research Notes & Cross-Source Synthesis: Prompt Engineering (Subject 5)

Compiled from the verified primary sources listed in [sources.md](sources.md). Focus is on durable, transferable principles, cross-vendor comparisons, and model-generation caveats.

## 1. Core Mental Model: From "Magic Words" to Token-State Engineering

Across Anthropic, OpenAI, and DeepLearning.AI, one unifying model emerges:
- A prompt is not a polite chat with a human who shares your unspoken office norms; it is the exact **configuration of tokens** passed into a non-deterministic next-token predictor (Anthropic Context Engineering, 2025; OpenAI Prompt Engineering Guide).
- Every token competes inside a finite **attention budget**. In transformer architectures, every token attends to every other token ($n^2$ pairwise relationships), and training distributions favor shorter sequences, producing **context rot** (gradual recall and reasoning degradation as irrelevant tokens accumulate).
- Goal: find the **smallest set of high-signal tokens** that maximizes the likelihood of the desired output (Anthropic Context Engineering). Minimal does not mean terse or underspecified; it means cutting fluff while keeping necessary goal, context, rules, and format explicit.
- **Practical calibration test** (Anthropic Best Practices & Notebook 02): show the prompt to a brilliant colleague with zero background on your project. If they would hesitate or guess, the model will too.

## 2. Cross-Source Technique Synthesis

| Concept | Anthropic (Tutorial + Current Best Practices) | OpenAI (Prompt Engineering + Reasoning Docs) | DeepLearning.AI (Fulford & Ng syllabus) | Study Hub synthesis |
| --- | --- | --- | --- | --- |
| **Instruction hierarchy / roles** | `system` prompt sets role/rules; `user` and `assistant` alternate in Messages API (`01_Basic_Prompt_Structure`, Best Practices). Note preserved-thinking prefix sensitivity on newer models. | `instructions` (single turn) or first `developer` message (multi-turn) prioritized ahead of `user`; analogy: `developer` = function definition, `user` = arguments. | Syllabus highlights chatbot system/role setup (Lesson 8) alongside developer API prompting. | Teach roles as an explicit authority and separation layer: durable rules vs per-request input data. |
| **Delimiters & structure** | Strong emphasis on **XML tags** (`<email>`, `<documents>`, `<document index="1">`, `<examples>`) to prevent data/instruction bleed (`04_Separating_Data_and_Instructions` `"Yo Claude"` bug). Long docs at top, query at end (up to ~30% improvement noted by Anthropic). | Hybrid **Markdown headers** (`# Identity`, `# Instructions`, `# Examples`, `# Context`) + **XML tags** with attributes (`id="example-1"`). Places dynamic context near the end and static reusable prefix first to preserve **prompt caching**. | Public course highlights clear prompting guidelines (Lesson 2), though notebook delimiter syntax itself is gated (see `unresolved.md`). | Notice the subtle **ordering tradeoff**: Anthropic long-context RAG puts big static docs *above* the query; OpenAI puts reusable static prefix (instructions + examples + shared docs) *first* for caching and variable request *last*. Both keep the immediate changing user query separate from instructions! |
| **Output formatting & JSON** | Classic Claude 3 tutorial (`05_Formatting`) uses XML extraction tags and assistant prefill (`{`). **Current docs deprecate assistant prefill on Claude 4.6+** (HTTP 400) and point to **Structured Outputs**, direct rules, XML tags, or tool enums. | Distinguishes prompt-only **JSON mode** from schema-enforced **Structured Outputs** (strict JSON Schema: `required` all fields, `additionalProperties: false`, nesting/enum limits). | Summarizing, Inferring, Transforming, Expanding task patterns rely on constrained target formats. | Teach three tiers of reliability: (1) prose/Markdown conventions, (2) tagged XML/JSON prompt specs + validation, (3) API-level Structured Outputs / JSON Schema enforcement. |
| **Few-shot prompting** | Classic `07_Using_Examples` uses examples for tone and format. Current Best Practices: **3-5 relevant, diverse, XML-wrapped examples**; Context Engineering warns against stuffing edge-case laundry lists instead of canonical examples. | Recommends diverse input/output examples in `<examples>` (e.g., Positive/Neutral/Negative review classification). **Reasoning guide nuance**: start *zero-shot*; add examples only if outputs miss a requirement. | Covered as core application pattern; exact notebook examples gated. | Use few-shot when *format, tone, or boundary judgments* are hard to specify in prose; keep labels balanced to avoid label/order bias; start zero-shot with reasoning models. |
| **Step-by-step reasoning** | Classic `06_Precognition` uses explicit steps, `<positive-argument>` / `<negative-argument>`, and `<scratchpad>`. Warns that **ordering changes judgment** on borderline cases! Current Best Practices: use **adaptive thinking** (`output_config.effort`) and high-level prompts ("think thoroughly") rather than rigid human scripts. | Reasoning guide: specify goal, constraints, and output format, and **let the model pick intermediate steps**; tune `reasoning.effort` for quality vs latency vs cost. | Iterative task breakdown (public description). | Teach *when* to decompose: explicit CoT / scratchpads help standard/fast models on tricky multi-step logic; reasoning models prefer clear goals, constraints, and verification criteria. |
| **Iterative refinement** | Overview: define success criteria + evals + first draft *before* tuning; test a minimal prompt first, then add targeted rules for observed failures. | Pin model snapshots (e.g. dated IDs), version prompts in code with typed inputs/fixtures, run evals on every prompt or snapshot change. | Dedicates Lesson 3 (13m) specifically to **Iterative** prompt development. | Standardize a disciplined loop: Draft -> Test on representative cases -> Inspect failure -> Diagnose -> Change *one variable* -> Re-test & regression-check. |
| **Hallucination reduction** | `08_Avoiding_Hallucinations` + `reduce-hallucinations.md`: allow "I don't know", quote-first extraction before analysis (fixes Matterport distractor error), claim-by-claim citation & retraction with `[]`, Best-of-N consistency check, external knowledge restriction. | Supplying relevant proprietary/curated context (RAG) and explicit verification/done criteria reduce unsupported guesses. | Not directly detailed in public landing page. | Combine **grounding** (supply sources, quote-first), **permission to abstain**, and **external verification** (execute code/tests, check primary docs). |

## 3. Model-Generation Caveats & Evolution (Critical Nuances)

1. **Assistant prefill deprecation (Claude 3 tutorial vs modern docs):**
   - Anthropic's GitHub tutorial (`05_Formatting_Output_and_Speaking_for_Claude.ipynb` and `09_Complex_Prompts_from_Scratch.ipynb`) teaches prefilling the last `assistant` message (e.g., `PREFILL = "{"` or `"[Joe] <response>"`).
   - Current Anthropic documentation (`claude-prompting-best-practices.md`) explicitly states that **prefilled responses on the last assistant turn return HTTP 400 starting with Claude 4.6 models and Claude Mythos Preview**. Replace prefills with Structured Outputs, tool enums, explicit "skip preamble" system instructions, or user-turn continuation prompts.
2. **Explicit `<thinking>` tags vs built-in reasoning / adaptive thinking:**
   - Tutorial `06_Precognition` asks Claude 3 to think step by step in explicit tags.
   - Current OpenAI reasoning docs advise against micromanaging intermediate reasoning steps. Current Anthropic docs move from `budget_tokens` (extended thinking, HTTP 400 on Claude 4.7+) to **adaptive thinking** with `effort`, and warn that models with safety classifiers can **refuse requests that ask them to write out verbatim hidden reasoning** (e.g., `<thinking>` tags). When thinking is off on standard models, explicit step-by-step reasoning still helps; on reasoning models, check whether high-level goals + verification criteria beat rigid plans.
3. **Anti-laziness & over-prompting drift:**
   - Older models often needed emphatic instructions (`"CRITICAL: You MUST..."`). Newer models follow instructions far more literally and proactively, causing over-triggering of tools, overthinking, extra file creation, unnecessary abstractions, or over-verification (Anthropic Best Practices: "Overeagerness", "Overthinking and excessive thoroughness"). Modern guidance favors calm, calibrated language and explicit scope limits.
4. **Positive framing vs negative prohibitions:**
   - Saying `"Do not use markdown"` can underperform `"Write in smoothly flowing prose paragraphs"` (Anthropic Best Practices). Adding the *reason* (`"because text-to-speech cannot pronounce ellipses"`) lets the model generalize to adjacent cases.
5. **Formatting leakage & literalness:**
   - Formatting in the prompt itself (heavy bullets, bolding, markdown) biases the model toward mirroring that formatting in its output. Also, models are sensitive to **option ordering** (`06_Precognition`: swapping `<positive-argument>` vs `<negative-argument>` flipped a borderline movie-review sentiment!).
6. **Preserved-thinking / append-only history & caching:**
   - On some newer API modes with preserved thinking, mutating earlier messages, rebuilding system prompts mid-turn, or summarizing earlier turns in place invalidates prefix/thinking blocks (Anthropic Migration Considerations #7). Similarly, OpenAI notes keeping static instructions/examples first preserves prompt caching.
7. **Always note uncertainty around model versions:**
   - Both vendor docs emphasize that prompt behavior shifts even across snapshots of the same model family. Treat model-specific quirks as hypotheses to test on your own evals, not timeless laws.

## 4. Extracted Advanced Principles (Grounded for Chapter 3)

### Prompt Chaining & Self-Correction (`10.1_Appendix`, Best Practices, Building Effective Agents)
- Breaking a hard task into sequential calls improves accuracy by making each step narrower and **inspectable** (you can add programmatic checks/gates between calls).
- Watch out for **sycophantic self-correction**: in `10.1_Appendix`, asking a model to "double check" a *correct* list can occasionally cause it to swap valid items anyway. Always include an "out": *"If the answer is already completely valid, return it unchanged."*

### Context Management (Effective Context Engineering, Best Practices)
- **Goldilocks altitude**: avoid both brittle hardcoded `if/else` prompt scripts and vague, assumption-heavy platitudes.
- **Just-in-time retrieval & progressive disclosure**: hold lightweight references (paths, queries, links) and fetch details only when needed instead of dumping an entire corpus upfront. Hybrid approaches (small core reference upfront + targeted search) balance speed and precision.
- **Long-horizon tactics**:
  1. **Compaction**: summarize older conversation history preserving decisions, open bugs, and key facts while discarding noisy tool outputs (tool-result clearing is the safest lightweight step).
  2. **Structured external note-taking**: persist milestones/tests/state outside the context window (`progress.txt`, `tests.json`, `git` log).
  3. **Starting fresh vs compacting**: sometimes opening a clean window pointed at filesystem state + test suite beats carrying a compacted summary.
  4. **Sub-agent isolation**: delegate noisy parallel exploration so the main context receives only distilled summaries.

### Grounding, RAG & Tool Use (`08_Avoiding_Hallucinations`, `10.2_Appendix`, `10.3_Appendix`, `reduce-hallucinations.md`, `building-effective-agents`)
- **Distractor trap**: long documents containing near-match figures cause plausible wrong answers (Matterport example in Notebook 08). Quote-first extraction forces attention onto exact evidence spans before synthesis.
- **Claim-retraction pass**: verify drafted claims against supporting quotes; delete unsupported claims or mark `[]`.
- **ACI (Agent-Computer Interface) design** (Appendix 2 of `building-effective-agents`): formats that are "lossless" in software aren't equally easy for LLMs. Writing unified diffs (pre-counting line numbers) or escaped code inside JSON causes errors; natural formats and poka-yoke parameters (e.g., requiring absolute filepaths) prevent mistakes.
- **Action vs suggestion framing**: `"Can you suggest changes?"` yields advice; `"Change this function..."` triggers action/edits.

### Evaluation & Testing (`overview`, `define-success.md`, OpenAI Guide)
- Define success criteria *before* endlessly editing wording.
- Small task-specific test sets should include **edge cases**: empty/irrelevant input, overly long input, sarcasm/mixed signals, ambiguous cases.
- Mix cheap deterministic checks (exact match, JSON parsing, unit tests, regex) with **LLM-as-judge rubrics** (specific binary or 1-5 criteria, grader reasoning enabled).
- Pin model snapshots and re-run the test set whenever changing prompts or models.

### Prompt Injection Awareness & Defense (`mitigate-jailbreaks.md`)
- Two threat models:
  1. **Direct injection / jailbreak**: end user tries to override rules.
  2. **Indirect injection**: trusted user asks the model to read untrusted third-party text (email, webpage, PDF, tool output) containing hidden directives.
- **Critical security rule**: prompts *guide* behavior; application code *enforces* boundaries.
- Layered defenses: explicit untrusted-content policy in system prompt, **JSON-encoding untrusted text** (escaping stops tag-closing breakout attempts that plain XML tags alone cannot always block!), never putting trusted instructions inside `tool_result` blocks, least-privilege tool scoping/sandboxing, lightweight screening classifiers returning structured booleans, and adversarial red-teaming.

### Workflows vs Agents (Conceptual Scope Boundary)
- **Workflows**: LLMs and tools orchestrated through **predefined code paths** (chaining, routing, parallelization sectioning/voting, orchestrator-workers, evaluator-optimizer). Predictable, easier to debug, lower variance.
- **Agents**: LLMs **dynamically direct their own steps and tool calls in a loop** guided by environmental feedback (tests, tool outputs, stopping conditions). Best for open-ended tasks where step count cannot be predicted; carry higher cost, latency, and compounding-error risk.
- Core rule: **"Do the simplest thing that works."** Single prompt -> few-shot/RAG -> fixed workflow -> autonomous agent, only escalating when evals justify it. Deep agent SDKs, MCP server engineering, and multi-agent framework implementation belong in **Explore Later**, not this core prompting track.

## 5. DeepLearning.AI Four Task Archetypes (Mapping to Practice)

From the inspected course overview:
1. **Summarizing** (distill reviews/docs with length/audience constraints)
2. **Inferring** (sentiment, topic extraction, structured labels)
3. **Transforming** (translation, tone shift, grammar, format conversion like HTML/JSON)
4. **Expanding** (drafting emails/outlines/scaffolds from compact notes)

These four archetypes, plus software-specific tasks (coding, debugging, code review, proof/math auditing, active-recall studying), structure Chapters 4 and 5 cleanly.

## 6. Note on Verified vs Drafted Status

All findings in this file are synthesized from inspected primary docs and notebooks, while the Study Hub chapters contain **original worked examples** written to demonstrate these principles without running paid API benchmarks. Per Study Hub workflow, `checklist.md` marks chapters `Notes drafted` (not `Verified` or `Published`).
