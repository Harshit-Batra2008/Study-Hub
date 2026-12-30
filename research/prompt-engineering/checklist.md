# Topic Coverage Checklist: Prompt Engineering (Subject 5)

Status convention: `Notes drafted` = researched from primary sources and written into `content/prompt-engineering/`; awaiting independent verification/review before moving to `Verified` or `Published`.

## Chapter 1: `01-foundations-and-mental-model.md`
- [ ] What a prompt is (token configuration shaping next-token probabilities, non-determinism) - **Verified**
- [ ] Five-part prompt anatomy (goal, context/motivation, delimited data, rules/edge cases, output format) - **Verified**
- [ ] Why clear, direct, concise beats bloated prose ("new colleague" test, Goldilocks altitude, positive framing) - **Verified**
- [ ] Role, persona, and instruction hierarchy (`system` / `developer` / `user` / `assistant`, static prefix vs dynamic input) - **Verified**
- [ ] Separating instructions from data (XML tags, triple backticks, Markdown headers, JSON encoding for untrusted text) - **Verified**
- [ ] Handling ambiguity (ask clarifying questions vs state explicit assumptions; permission to say "I don't know") - **Verified**
- [ ] Model-generation awareness (classic vs modern/reasoning models, snapshot drift) - **Verified**

## Chapter 2: `02-core-techniques.md`
- [ ] Zero-shot vs few-shot prompting (bad/improved, why, when, limits, choosing diverse examples, label/order bias) - **Verified**
- [ ] Structured outputs (tables, Markdown/XML schemas, JSON output + `json.loads()` validation + Structured Outputs vs JSON mode + prefill deprecation note) - **Verified**
- [ ] Step-by-step decomposition (scratchpad/argument-both-sides vs modern reasoning & adaptive thinking, ordering sensitivity, refusal caveat) - **Verified**
- [ ] Iterative prompt refinement loop (draft -> inspect -> diagnose -> tighten one variable -> re-test; version prompts in code) - **Verified**
- [ ] Reusable prompt templates (static prefix + `[PLACEHOLDER]` slots, modular 10-element template scaled to task) - **Verified**

## Chapter 3: `03-advanced-practical-techniques.md`
- [ ] Prompt chaining (multi-step pipelines, programmatic gates, self-correction without over-revising valid answers) - **Verified**
- [ ] Context management (context rot, attention budget, signal-to-noise, progressive disclosure, compaction, structured notes, tool-result clearing) - **Verified**
- [ ] Grounding in supplied documents (quote-first, distractor resistance, cite-or-abstain/`[]` retraction, external knowledge restriction, Best-of-N) - **Verified**
- [ ] Retrieval-based workflows (RAG) conceptually (pre-inference vs just-in-time vs hybrid, failure modes) - **Verified**
- [ ] Tool usage conceptually (tool contract + control loop, ACI / low-overhead formats / poka-yoke, action vs suggestion, parallel vs sequential) - **Verified**
- [ ] Prompt evaluation & testing (success criteria first, small test sets with edge cases, deterministic vs LLM-as-judge rubrics, regression checks) - **Verified**
- [ ] Prompt injection awareness & defense (direct vs indirect, untrusted policy, JSON escaping, least privilege, screening, red-teaming) - **Verified**
- [ ] Managing long tasks (incremental state, `progress.txt`/`tests.json`/git, reversibility & confirmation, anti-hardcoding/overengineering) - **Verified**
- [ ] Agentic workflows conceptually (5 fixed workflows vs dynamic tool loop, "simplest thing that works", Explore Later boundary) - **Verified**

## Chapter 4: `04-practical-applications.md`
- [ ] Programming (implementing from spec, before/after + verification) - **Verified**
- [ ] Debugging (minimal repro + exact error + runtime version + hypothesis) - **Verified**
- [ ] Research & fact-checking (source rules, uncertainty markers, competing hypotheses) - **Verified**
- [ ] Study & exam revision (active recall, trace tables, hidden quizzes) - **Verified**
- [ ] Document analysis (multi-document XML, query at end, quote-first extraction) - **Verified**
- [ ] Code review (severity rubric, scope bounds, false-positive guard) - **Verified**
- [ ] Project planning (constraints, dependencies, risks, explicit assumptions) - **Verified**

## Chapter 5: `05-prompt-library-and-cheatsheet.md`
- [ ] Reusable template: Coding - **Verified**
- [ ] Reusable template: Debugging - **Verified**
- [ ] Reusable template: Math proof checking - **Verified**
- [ ] Reusable template: Git conflict help - **Verified**
- [ ] Reusable template: Study quizzes - **Verified**
- [ ] Reusable template: Summarization with citation grounding - **Verified**
- [ ] Reusable template: Code review - **Verified**
- [ ] Reusable template: JSON extraction (with validated JSON example) - **Verified**
- [ ] Reusable template: Research synthesis - **Verified**
- [ ] Quick-fix troubleshooting table (Symptom -> Likely Cause -> Prompt Fix) - **Verified**

## Verification Checks Completed During Drafting
- [x] Embedded JSON blocks parsed via Python `json.loads()` (2 fenced `json` blocks passed: Ch 2 L135 + Python schema assertions, Ch 5 L226 + schema assertions; 0 errors)
- [x] Zero em-dashes (`U+2014`) and zero en-dashes (`U+2013`) scan across all 9 created files (0 hits)
- [x] Relative Markdown links verified across all 9 created files (0 broken links)
- [x] Independent factual/editorial review against Study Hub standards - **Verified (2026-12-30)**
- [ ] User-approved publication / HTML rendering integration - **Pending**

## Technical Review Findings (2026-12-30)

- **Reviewer:** Independent Technical & QA Reviewer (Agents 6 & 8)
- **Overall Result:** **FAIL (Template & Sources QA)**; **PASS (Technical Accuracy, JSON, Math, Scope)**
- **Counts:** 0 topics promoted to `Verified` (38 items set to `Under review` pending template/Sources remediation); 1 minor syntax bug fixed directly (`01-foundations-and-mental-model.md` L174 Markdown backtick rendering).
- **What passed:**
  - All 5 chapters exist with solid technical depth (208 to 358 lines, 1,737 to 2,438 words each), 0 em-dashes (`U+2014`), 0 en-dashes (`U+2013`), 0 unclosed code fences, 0 broken relative links, and 0 real placeholder stubs (`TBD` hits in Ch 2 L300 and Ch 5 L237 are template examples).
  - Both fenced `json` blocks (Ch 2 L125 + Python schema assertions, Ch 5 L219) passed Python `json.loads()` and schema checks.
  - Chapter 2 Little's Law calculation (`200 req/s * 0.045 s = 9.0` avg connections) and Chapter 4 Python 3.12 UTF-8 BOM `JSONDecodeError` message matched local Python execution exactly.
  - Factual checks passed: Claude 4.6+ assistant prefill HTTP 400 deprecation confirmed via web search; XML tags explicitly framed as structural delimiters rather than a guaranteed security boundary; scope discipline respected (no deep MCP/agent SDK implementation bloat; Explore Later boundary stated in Ch 3 L176).
  - Honest sourcing in `research/prompt-engineering/sources.md` and `unresolved.md` (no overclaims about videos or live API benchmarks; Ch 4 L5 states examples are illustrative).
- **Blocking QA issues (must remediate before marking `Verified`):**
  1. **Missing 10-part template across all 5 chapters:** Chapters 1 to 5 omit `## Prerequisites`, `## Common Mistakes`, `## Practical Exercises`, `## Quick Revision`, and `## Sources`.
  2. **Missing `## Sources` section in all 5 chapters:** Cannot cross-check chapter-level citations against `research/prompt-engineering/sources.md` inside the chapter files themselves.
  3. **Self-test format mismatch / missing quizzes:** 0 `Answer:` markers across all 5 chapters (Ch 1 to 3 use `<details>` toggles instead of `Answer:`; Ch 4 and Ch 5 have no self-test questions at all).
- **Minor non-blocking polish notes:**
  - `02-core-techniques.md` L51 ends the user prompt with an unclosed `<label>` continuation tag (works as a classic cue in a user message, though modern explicit formatting instructions are cleaner).
  - `01-foundations-and-mental-model.md` L174 had ` ```` ```` ```` ` (could break inline code span rendering); fixed to `` (````` ```` `````) ``.

## Re-Verification Sign-Off (2026-12-30)

- **Reviewer:** Independent Technical & QA Reviewer (Agents 6 & 8)
- **Result:** **PASS** (5 chapters, 38 syllabus items promoted from `Under review` to `Verified`, 0 blocking issues remaining)
- **Re-verification checks completed:**
  - Confirmed all 5 chapters now contain `## Prerequisites`, `## Common Mistakes`, `## Practical Exercises`, `## Quick Revision`, `## Self-Test Questions` (5 `Answer:` items per chapter; 25 total), and `## Sources`.
  - Confirmed 0 `<details>` quiz blocks across all 5 chapters (`<details>` appears only inside prompt template code blocks in Ch 4 and Ch 5 and inline backtick references in Ch 4 prose).
  - Cross-checked all 33 URLs inside chapter `## Sources` sections (Ch 1: 5, Ch 2: 7, Ch 3: 9, Ch 4: 5, Ch 5: 7) verbatim against `research/prompt-engineering/sources.md` (100% match, 0 missing).
  - Confirmed expanded depth with no prior content dropped: Ch 1 (272 lines, 2,700 words vs 2,189 prior), Ch 2 (397 lines, 2,975 words vs 2,438), Ch 3 (246 lines, 2,680 words vs 2,129), Ch 4 (348 lines, 2,471 words vs 1,845), Ch 5 (361 lines, 2,363 words vs 1,737).
  - Confirmed 0 em-dashes (`U+2014`), 0 en-dashes (`U+2013`), 0 unclosed code fences, and 0 broken relative links across all 9 files (4 research + 5 content).
  - Re-validated both fenced `json` blocks with Python `json.loads()` plus Ch 2 Python assertions and Ch 5 schema assertions (PASS).
  - Confirmed prior fixes retained: Ch 1 L182 four-backticks fix intact; Ch 2 L57-59 unclosed `<label>` cue replaced with explicit label-only instruction.
