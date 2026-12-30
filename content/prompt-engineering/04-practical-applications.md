# Chapter 4: Practical Applications (Worked Before/After)

This chapter translates the principles from Chapters 1 to 3 into **seven real everyday workflows**. Each example shows a realistic weak prompt, a tightened prompt, *why* the changes matter, and the **verification step** you must still run yourself.

*(Note: These are original worked study examples demonstrating structure grounded in primary docs, not recorded outputs from a paid API benchmark.)*

---

## Prerequisites

- **Prior knowledge:** [Chapter 1](01-foundations-and-mental-model.md) through [Chapter 3](03-advanced-practical-techniques.md) (especially delimiters, quote-first grounding, rubrics, and scope bounds).
- **Tools:** Local Python/Git environment for verifying coding, debugging, and diff outputs.

---

## 1. Programming (Implementing from Spec)

### Before (weak)

```text
Write a Python function to parse durations like "2h30m" into seconds. Make it clean and handle errors well.
```

What goes wrong: the model guesses accepted units (`d`? `ms`? spaces? decimals? negative values?), adds unrequested CLI/classes/dependencies, and picks arbitrary error behavior (return `0`? `None`? raise `ValueError`?).

### After (improved)

```xml
Implement `parse_duration(raw: str) -> int` in Python 3.12 (standard library only).

<spec>
- Accepted grammar: one or more `<non-negative integer><unit>` tokens with optional whitespace between tokens (e.g., "2h30m", "1h 15m 5s", "45s").
- Supported units: `d` (86400s), `h` (3600s), `m` (60s), `s` (1s). Case-insensitive.
- Reject invalid inputs by raising `ValueError` with a short descriptive message: empty/whitespace-only string, negative values, decimals, unknown units, duplicate units (e.g., "2h1h"), or trailing garbage.
</spec>

Constraints:
- Do not add wrapper classes, CLI code, or third-party packages.
- Include brief docstring and 8+ `assert`-based test cases covering valid inputs, case/whitespace variation, and every rejection rule above.
- Output two labeled code blocks: `Implementation` and `Tests`.
```

**Why it works better:** pins the exact contract, units, duplicate-unit edge case, error type, and scope ceiling (no over-engineering).

**Verify:** save both blocks to a `.py` file and run `python` locally. Treat unexecuted code as unverified, and add one edge case the model did not write (e.g., `"0s"` or `"10m 2h"`).

---

## 2. Debugging (Minimal Repro + Exact Error)

### Before (weak)

```text
My Python script crashes when reading my JSON config file. Can you fix it?
```

What goes wrong: with no traceback, file contents, or runtime version, the model lists 10 generic guesses (`FileNotFoundError`, permissions, bad UTF-8, trailing commas) and burns turns.

### After (improved)

```xml
Diagnose the root cause of the traceback below and propose the smallest safe fix.

Environment: Python 3.12.4 on Windows 11.
Expected: load `settings.json` into a dict and print `timeout`.
Actual traceback:
<traceback>
Traceback (most recent call last):
  File "load_cfg.py", line 8, in <module>
    cfg = json.load(f)
  File ".../json/__init__.py", line 293, in load
    return loads(fp.read(), ...)
json.decoder.JSONDecodeError: Unexpected UTF-8 BOM (decode using utf-8-sig): line 1 column 1 (char 0)
</traceback>

Relevant code:
<code lang="python">
import json

with open("settings.json", "r", encoding="utf-8") as f:
    cfg = json.load(f)
print(cfg["timeout"])
</code>

Rules:
- State the exact root cause in 1 to 2 sentences.
- Give the minimal patch (do not rewrite unrelated lines).
- State one prevention check (e.g., editor encoding setting or test).
- If additional files are needed to be certain, ask for them instead of guessing.
```

**Why it works better:** supplies the exact error text, OS/Python version, minimal repro code, and an out against guessing. Because the traceback reveals the UTF-8 BOM explicitly, the fix shrinks cleanly to `encoding="utf-8-sig"`.

**Verify:** apply the minimal patch, re-run against the failing `settings.json` AND a normal UTF-8 file with no BOM to ensure zero regressions.

---

## 3. Research & Fact-Checking

### Before (weak)

```text
Give me a thorough summary of the best studies on whether spaced repetition beats rereading, with citations and stats.
```

What goes wrong: models without live search frequently blend memory fragments, invent exact DOIs/page numbers/effect sizes, or present debated claims as settled consensus.

### After (improved)

```text
Help me build a verification plan on this question:
"How does spaced repetition compare with rereading for long-term exam retention in university learners?"

Source rules:
- You do NOT have verified live search in this session unless a tool returns results. Do NOT invent DOIs, exact sample sizes, p-values, or publication years you are uncertain about.
- Separate your response into three clearly labeled tables/sections:
  1. Broadly established consensus (mark each claim "Conceptually established; verify primary source").
  2. Nuances, boundary conditions, or competing views (e.g., cramming vs delayed recall, material type).
  3. Claims to verify manually (exact search queries + authoritative venues/terms I should look up).
- Use [uncertain] inline wherever a specific detail depends on checking a paper directly.
```

**Why it works better:** removes pressure to fabricate citations, forces competing nuances into view, and turns the model into a research navigator rather than a fake bibliography generator.

**Verify:** search primary papers/reviews yourself and check every statistic directly in the original PDF or abstract before citing it in notes or essays.

---

## 4. Study & Exam Revision (Active Recall, Not Passive Reading)

### Before (weak)

```text
Teach me Dijkstra's algorithm for my exam tomorrow.
```

What goes wrong: produces a polished textbook summary that feels familiar when read (illusion of competence) without testing whether you can actually trace the algorithm under exam pressure.

### After (improved)

```text
Coach me on Dijkstra's shortest-path algorithm using active recall. I am comfortable with BFS and Python dicts, and I keep confusing when to update distances.

Run this exact format:
1. Give a 4-bullet recap of the core invariant (include why negative edge weights break it).
2. Present a small directed weighted graph with 5 nodes (A to E) and 7 non-negative edges, then ask me to fill in the distance/visited table step by step from source A.
3. Put the complete answer key and final trace table inside a collapsed `<details><summary>Show Answer Key</summary>...</details>` block so I cannot peek accidentally.
4. End with 2 "spot the bug" exam-style questions (one about negative edges, one about stale priority-queue entries). Do NOT reveal their answers until I reply.
```

**Why it works better:** builds a personalized bridge from known concepts (BFS), forces active tracing with hidden answers, and targets the learner's stated weak spot (`when to update distances`).

**Verify:** work the trace table on paper *before* opening `<details>`, then verify the final distances independently by running a quick Python script or checking every edge satisfies `dist[v] <= dist[u] + w(u, v)`.

---

## 5. Document Analysis (Multi-Document, Query at End)

### Before (weak)

```text
Compare these two vendor policies and tell me if we are covered for accidental data deletion and how long they keep backups.
[Policy A pasted]
[Policy B pasted]
```

What goes wrong: long policy text buries near-match distractor clauses (e.g., "audit logs retained 90 days" confused with "backups retained 30 days"), and placing the question first weakens attention over multi-document comparisons.

### After (improved)

```xml
<documents>
  <document index="1">
    <source>vendor_a_sla.txt</source>
    <document_content>
      [PASTE VENDOR A POLICY]
    </document_content>
  </document>
  <document index="2">
    <source>vendor_b_sla.txt</source>
    <document_content>
      [PASTE VENDOR B POLICY]
    </document_content>
  </document>
</documents>

Task: Compare Vendor A and Vendor B on ONLY these three questions:
1. Accidental customer data deletion recovery guarantee
2. Backup retention duration (do NOT confuse audit-log retention with backup retention)
3. Notice window for policy changes

Process:
1. First, under `<quotes>`, extract verbatim supporting sentences tagged with `[Doc 1]` or `[Doc 2]`. Write `"No relevant quote found."` if missing.
2. Second, build a Markdown comparison table (`Criterion | Vendor A | Vendor B | Evidence Ref`) using ONLY the quotes above. Write `"Not stated"` if absent. Do not extrapolate legal coverage.
3. End with 2 follow-up questions to ask the vendors before signing.
```

**Why it works better:** puts structured `<documents>` at the top and the immediate task at the bottom, separates audit logs from backups explicitly, requires quote-first extraction, and forbids extrapolation.

**Verify:** spot-check every quoted snippet via Ctrl+F inside the original SLA PDFs/files (and treat legal interpretation as requiring qualified review).

---

## 6. Code Review (Scoped, Severity-Ranked)

### Before (weak)

```text
Review this pull request diff and tell me everything that could be improved.
[paste 120-line diff]
```

What goes wrong: floods you with low-value style nits (variable names, docstrings, hypothetical abstractions) and buries the one real SQL injection or race condition.

### After (improved)

```xml
You are a pragmatic senior engineer reviewing a pull request diff for correctness, security, and maintainability.

Scope rules:
- Review ONLY lines touched or directly affected by `<diff>`.
- Do NOT comment on formatting, naming preferences, or missing docstrings unless they hide a bug.
- Avoid speculative "what if we scale 100x" abstractions.
- If no meaningful defects exist in a category, write "None found." Do not invent issues to fill space.

Severity rubric:
- BLOCKER: crash, data loss, security vulnerability, or broken spec
- WARN: subtle edge-case bug, missing boundary validation, or likely regression
- NOTE: small concrete readability or performance win (max 3 items)

<diff>
[PASTE GIT DIFF]
</diff>

Output a table: `Severity | Location | Issue | Concrete Fix | How to Test`.
Follow with up to 3 lines listing any missing context (e.g., callers or tests you could not see).
```

**Why it works better:** defines a clear severity rubric, silences nitpick noise, gives an explicit `"None found"` out to prevent fake findings, and flags blind spots outside the diff.

**Verify:** reproduce every `BLOCKER`/`WARN` claim against the real repo and write a failing test before fixing; dismiss false positives confidently.

---

## 7. Project Planning (Constraints, Dependencies, Risks)

### Before (weak)

```text
Give me a project plan to build a study flashcards web app.
```

What goes wrong: returns a generic 12-week enterprise roadmap (Kubernetes, microservices, OAuth, analytics pipeline) completely mismatched to a solo student project.

### After (improved)

```text
Create a lean 4-week milestone plan for a solo student building a spaced-repetition flashcards web app.

Context & constraints:
- Time budget: 6 hours/week (24 hours total).
- Stack I know: HTML, CSS, vanilla JS, Python (FastAPI). No React, no Docker, no cloud billing.
- Must-have MVP: create/edit decks, card review with simple interval scheduling, local SQLite persistence, CSV import.
- Explicit non-goals: user accounts, mobile app, AI card generation.

Output format:
1. Assumptions (list anything you assumed about hosting/testing, max 4 bullets).
2. Week-by-week table: `Week | Deliverable | Hour Estimate | Done Check (how I verify it works)`.
3. Dependency & cut list: top 2 tasks to cut first if Week 2 slips.
4. Top 3 risks with concrete mitigations (no generic "manage time better").
```

**Why it works better:** hard constraints (24 hours, known stack, explicit non-goals) collapse the space from an enterprise fantasy into an executable plan with verifiable "Done" checks and a pre-committed cut list.

**Verify:** sanity-check whether hour estimates match your real pace after Week 1 and adjust Week 2 to 4 using actual velocity rather than sticking blindly to the draft.

---

## The Verification Habit (Applies to All 7 Workflows)

Never treat a fluent answer as a finished artifact:

- **Code & tests:** execute them locally; inspect edge cases the prompt forgot.
- **Facts & citations:** confirm directly in primary docs, specs, or papers.
- **Documents & summaries:** Ctrl+F key numbers, dates, and quoted clauses.
- **Study answers:** re-derive or trace independently before accepting.
- **Plans & diffs:** check scope boundaries and irreversible actions before executing.

---

## Common Mistakes

- **Asking `"fix my code"` without traceback or runtime version:** Forces the model to guess across dozens of unrelated errors.
- **Requesting citations without live search/tools:** Encourages fabricated DOIs, sample sizes, and publication years.
- **Passive study prompts (`"Teach me X"`):** Feels productive to read while skipping active recall, trace practice, and misconception checks.
- **Pasting two policies with the question at the top and no quote step:** Mixes distractor clauses (like audit-log retention vs backup retention).
- **Open-ended `"review everything"` code review prompts:** Drowns real bugs in style nits and hypothetical abstractions.

---

## Practical Exercises

1. **Test the spec contract:** Run Section 1's `parse_duration` improved prompt (or implement it yourself), execute all tests locally, and add 3 nasty edge cases (`"0s"`, `"2h1h"`, `"1.5h"`).
2. **Convert a passive summary into active recall:** Take one topic you are revising this week and adapt Section 4's prompt to include a trace table, collapsed `<details>` answer key, and 2 `"spot the bug"` questions.
3. **Audit a real diff:** Run Section 6's scoped rubric prompt on a small recent `git diff` of your own and verify every flagged `BLOCKER`/`WARN` against the actual repo before editing.

---

## Quick Revision

| Domain | Highest-leverage addition | Mandatory verification |
| --- | --- | --- |
| **Programming** | Exact grammar, edge cases, error type, non-goals | Run code + add untested edge cases |
| **Debugging** | Environment, expected vs actual, exact traceback, minimal repro | Re-run failing + passing baseline cases |
| **Research** | No-live-search honesty rule, `[uncertain]`, manual search queries | Check primary PDF/abstract directly |
| **Study** | Baseline knowledge, weak spot, trace table, hidden `<details>` answers | Solve on paper before revealing |
| **Document QA** | `<documents>` top, query end, quote-first, distractor warning | Ctrl+F every quoted figure/clause |
| **Code Review** | Diff-only scope, severity rubric, `"None found"` out | Reproduce defects with failing test |
| **Project Planning** | Time budget, known stack, non-goals, `"Done"` checks, cut list | Recalibrate after Week 1 velocity |

---

## Self-Test Questions

1. Why should a coding prompt specify exact error behavior (for example, `ValueError` on duplicate units) and non-goals?
   - Answer: Without explicit error rules and scope limits, models guess arbitrary return values (`None`, `0`) and over-engineer with unrequested classes, wrappers, or dependencies.
2. What three details turn a vague debugging question into a high-signal repro prompt?
   - Answer: The exact traceback/failing output, the minimal failing code snippet, and the runtime environment (language version, OS, and expected behavior).
3. Why does asking a model without live search to produce a `"verification plan"` beat asking for `"citations and stats"`?
   - Answer: It removes pressure to fabricate DOIs, sample sizes, and exact figures, separates broadly established concepts from nuances, and outputs concrete queries you can verify against primary sources.
4. In multi-document comparison prompts, why name known distractors explicitly (for example, `"do not confuse audit-log retention with backup retention"`)?
   - Answer: Near-match clauses attract attention in long documents; naming the distractor alongside quote-first extraction forces the model to verify which entity each quoted duration actually describes.
5. Why include `"None found."` as an explicit option in a code-review prompt?
   - Answer: It gives the model permission to report zero defects in a severity bucket instead of inventing low-value nits or false positives to fill the table.

---

## Sources

- [Anthropic Prompt Engineering Interactive Tutorial (`Anthropic 1P`)](https://github.com/anthropics/prompt-eng-interactive-tutorial/tree/master/Anthropic%201P) (`04_Separating_Data_and_Instructions`, `08_Avoiding_Hallucinations`)
- [Anthropic Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Anthropic Reduce Hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [DeepLearning.AI: ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)

---

**Next:** [Chapter 5: Prompt Library and Cheatsheet](05-prompt-library-and-cheatsheet.md) (9 copy-ready templates + quick-fix troubleshooting table).
