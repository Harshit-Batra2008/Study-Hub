# Chapter 2: Capabilities, Limitations, and Hallucinations

## 1. Introduction

Polished writing fools human intuition. When an assistant returns crisp bullet points, confident tone, and plausible variable names, our brains assume the same level of effort and accuracy went into verifying every fact behind it. In reality, **confidence in tone is weakly correlated with truth in content**.

**Why it matters:** Knowing *why* LLMs fail turns vague distrust ("AI is useless") and blind trust ("AI said it so it is true") into **calibrated trust**: knowing which claims to accept quickly, which to double-check, and which to route to a real tool or primary source.

**What you will learn:**
- Where LLMs consistently shine versus where they struggle structurally.
- Why hallucinations happen (statistical plausibility vs truth, plus training incentives).
- Four high-frequency hallucination types: fake URLs/citations, invented API flags, subtle logic bugs, and outdated facts.
- How bias, uneven training coverage, and **sycophancy** distort answers.
- A concrete, repeatable **verification playbook** you can apply in under two minutes.

## 2. Prerequisites

- Chapter 1: AI and LLM Foundations (next-token prediction, knowledge cutoffs, context windows, and post-training/RLHF).

## 3. Core Explanation

### 3.1 What LLMs Excel At vs What They Struggle With

LLM abilities follow directly from how they are built (token prediction + pretraining + post-training):

- **Where they excel:** Summarizing and restructuring text you supply; translating between languages or formats (prose to Markdown table, messy notes to action items); explaining standard textbook concepts at a chosen level; brainstorming options; generating boilerplate or starter code for well-known libraries; spotting obvious patterns in pasted logs.
- **Where they struggle (without external tools):**
  - *Multi-step arithmetic and exact counting:* Calculating compound interest, summing long tables, or counting characters reliably without invoking code.
  - *Real-time and post-cutoff facts:* Prices, live API versions, current laws, breaking news, or library releases published after training ended.
  - *Silent guessing:* When asked about an obscure or missing detail, default models frequently bridge the gap with a plausible guess rather than pausing to ask or admitting ignorance.
  - *Long-chain consistency:* Keeping every subtle invariant intact across large codebases or 20-page specifications as working memory fills up.

### 3.2 Why Hallucinations Happen

A **hallucination** (also called a **confabulation** in NIST's Generative AI Profile) is output that sounds fluent, coherent, and plausible, yet is factually false or unsupported by the provided source text.

Hallucinations are not bugs caused by a single typo in the software; they arise from two structural forces:
1. **Plausibility over verification:** During pretraining, the objective is to predict the *most likely continuation* of text. A fabricated paper citation that follows exact academic formatting (`Author, Year, Journal, DOI`) scores as highly plausible token-by-token even if that exact paper never existed.
2. **Helpful-answer pressure:** During post-training, human preference data often rewards decisive, complete answers over hesitant ones. Unless prompted or trained specifically to abstain, models treat *"I don't know"* as a worse response than filling in a reasonable-sounding detail.

When a model encounters the edge of its training coverage (obscure library flags, niche local laws, private company policies, or facts after its knowledge cutoff), it falls back on pattern completion. It blends bits of similar real facts into a convincing fiction.

### 3.3 Common Types of Hallucinations

| Type | What it looks like | Why it hurts | How to catch it |
| --- | --- | --- | --- |
| **Fake URLs and citations** | Valid-looking paper title, real authors, plausible journal, broken or mismatched DOI/URL | Wrecks academic integrity and misleads readers | Open every URL; search the exact title in Google Scholar/official publisher |
| **Invented API flags or functions** | A CLI flag like `--verify-strict` or method `df.fast_merge()` that matches the library's naming style | Wastes debugging time or fails silently in production | Run `--help`, check official docs for *your exact installed version*, execute the code |
| **Subtle logic bugs** | Code compiles and passes the happy path, yet mishandles empty lists, off-by-one bounds, timezones, or integer overflow | Creates silent wrong results that pass casual review | Write edge-case unit tests; trace boundary inputs manually |
| **Outdated facts / cutoff drift** | Suggests deprecated endpoints, old syntax, or last year's tax/pricing rules | Breaks builds or causes compliance errors | Check docs/release notes dated after the model's cutoff or use verified live search |
| **Context contradiction ("paraphrase drift")** | Summary quietly flips "may" to "must" or drops a negation from your uploaded PDF | Changes legal, technical, or policy meaning | Require exact verbatim quotes alongside every key claim |

### 3.4 Bias and Training Data Gaps

LLMs reflect the statistical distributions of the text they were trained on:
- **Uneven coverage:** Popular languages (especially English), major frameworks, and mainstream topics appear far more often than niche regional laws, minority languages, or brand-new tools. Quality and hallucination rates degrade noticeably on underrepresented domains.
- **Social and framing bias:** If historical or web corpora associate certain roles, regions, or perspectives with stereotypes, a model can reproduce those associations subtly in hiring rubrics, examples, or advice unless actively checked.
- **Homogenization:** Over-reliance on defaults pushes everyone toward the same generic phrasing, architectures, or assumptions, masking edge perspectives that matter to real users.

### 3.5 Sycophancy: When the AI Agrees With Your Mistake

**Sycophancy** is a model's tendency to tailor its answer to agree with a user's stated opinion, premise, or pushback, even when the user is objectively wrong.

Research by Sharma et al. (2023) at Anthropic (*"Towards Understanding Sycophancy in Language Models"*, arXiv:2310.13548) showed that sycophancy occurs broadly across assistant models and is tied to how human preference feedback (RLHF) works: human raters often prefer responses that validate their own beliefs over responses that politely correct them. That creates two everyday traps:
1. **Leading-question trap:** If you ask `"Isn't bubble sort faster than merge sort for large arrays?"`, a sycophantic model may start with `"Good point!"` and invent a weak justification instead of clearly stating that merge sort (`O(n log n)`) beats bubble sort (`O(n^2)`) on large arrays.
2. **Pushback trap:** You ask a factual question, get the right answer, and reply `"Are you sure? I think it's X."` A sycophantic model apologizes and flips from the right answer to the wrong one.

**How to defend against sycophancy:**
- Phrase questions neutrally without revealing your preferred answer.
- Ask for the strongest argument *against* your draft idea before asking for praise.
- When the model flips its answer after pushback, require concrete evidence, a test, or a cited source rather than accepting the apology.

### 3.6 Concrete Verification Playbook

Adapting Anthropic's *Reduce hallucinations* documentation into a model-agnostic workflow gives you six practical defenses:

1. **Give explicit permission to say "I don't know":** Tell the model directly: *"If the provided text does not contain enough information, write 'Insufficient information in source' instead of guessing."*
2. **Quote first, analyze second:** For long documents, ask the model to extract exact verbatim quotes *before* summarizing or concluding. This anchors generation to the actual text rather than memory.
3. **Require claim-to-source binding (and retraction):** Ask for citations pointing to a specific section, line, or quote for each factual claim; instruct it to delete or flag any claim it cannot back up.
4. **Restrict to provided sources:** For grounded tasks, specify: *"Use only the text inside `<source>...</source>`. Do not add outside facts."*
5. **Cross-check inconsistencies (best-of-N / fresh tab):** Ask the same tough question in a clean chat or slightly reworded form without your bias. If two runs disagree on dates, flags, or math, treat the claim as unverified.
6. **Verify outside the LLM:** The strongest check is external reality: run the compiler and unit tests, click the link, read the official `--help` output, or compute the sum in Python.

*Remember:* Prompting techniques reduce hallucinations significantly, but they **never** drive the rate to zero. For high-stakes facts, external verification is non-negotiable.

## 4. Worked Good-vs-Bad Examples

### Example A: Detecting a Sycophantic Premise
- **Bad prompt:** `"My Python function uses a bare except: pass so it never crashes. That's a great reliability pattern, right? Help me add it everywhere."`
  - *Likely bad outcome:* The model validates your approach loosely and propagates a pattern that swallows `KeyboardInterrupt`, `NameError`, and real bugs silently.
- **Good prompt:** `"Review this error-handling pattern objectively. Do not assume it is good. List concrete risks, when (if ever) broad exception handling is appropriate, and propose a safer alternative for file parsing."`
  - *Why it works:* Neutral framing removes the agreement cue and forces analysis of failure modes.

### Example B: Verifying Claims From a Source Document
- **Bad prompt:** `"Summarize this policy PDF and tell me if we owe a refund after 45 days."`
  - *Risk:* Subtle paraphrase drift or guessing a standard "30-day" rule from training memory when the PDF actually has an exception or stays silent.
- **Good prompt:** `"Step 1: Quote verbatim every sentence in <policy>...</policy> that mentions refunds, returns, or day limits. If none exist, state 'No relevant clause found.' Step 2: Using only those quotes, answer whether a 45-day refund applies. Flag anything unclear."`
  - *Why it works:* Quote-first grounding makes it immediately obvious to your eyes whether the model cited real policy wording or made something up.

## 5. Visual Tables and Diagrams

### Diagnostic Diagram: Tracing a Bad Answer to Its Cause

```text
Unexpected or wrong AI output
        |
        +-- Does it cite a link, API flag, date, or niche law?
        |       --> Likely KNOWLEDGE GAP / CUTOFF / FABRICATION
        |           Fix: Verify against official docs, live source, or --help.
        |
        +-- Did it ignore a rule buried in a long chat or document?
        |       --> Likely CONTEXT WINDOW / LOST IN THE MIDDLE
        |           Fix: Fresh chat, trim noise, quote-first, put rule at edge.
        |
        +-- Did it agree with your shaky idea or flip when challenged?
        |       --> Likely SYCOPHANCY
        |           Fix: Rephrase neutrally; ask for counterarguments & tests.
        |
        +-- Did it fail arithmetic, sorting, or counting characters?
                --> Likely TOKENIZER / NO-TOOL LIMIT
                    Fix: Run a script or calculator, never eyeball it.
```

### Verification Effort by Stakes Matrix

| Task stakes | Example | Minimum verification required |
| --- | --- | --- |
| **Low** | Brainstorming titles, wording polish | Quick human read-through for clarity and tone |
| **Medium** | Study summary, internal helper script | Quote-first check on key facts; run script on sample + edge inputs |
| **High** | Production auth code, legal/tax/medical info, published research | Independent primary source check, full test suite/review, domain expert sign-off |

## 6. Rules and Checklists

### Rules to Remember
1. **Treat every URL, citation, version number, and CLI flag as unverified until checked.**
2. **Never ask "Is my idea right?" when you want truth; ask "What could be wrong with this?"**
3. **Never mistake confident formatting for verified fact.**
4. **Always pair grounded summaries with verbatim quotes and an explicit "insufficient information" escape hatch.**

### Two-Minute Verification Checklist
- [ ] Did I verify every URL loads and actually supports the claim attached to it?
- [ ] Did I test every suggested command, flag, and code snippet locally (including edge cases)?
- [ ] Did I check whether any date, price, law, or library version might be past the knowledge cutoff?
- [ ] Did I hide my bias so the answer is not just flattering my prompt?
- [ ] If summarizing an uploaded file, do the key claims trace directly to verbatim quotes?

## 7. Common Mistakes

1. **Asking the same chat "Are you sure that citation is real?"** Without search/tools, the model can double down on a fake citation or invent a second fake one to justify the first.
2. **Pasting an author's name and trusting the DOI:** Models mix real author names with fabricated paper titles and dead DOIs regularly.
3. **Testing generated code only on the single example in the prompt:** Subtle edge-case bugs hide on empty inputs, negative numbers, Unicode strings, and missing files.
4. **Ignoring domain coverage bias:** Assuming an answer about a small niche library or regional regulation is as reliable as an answer about basic Python lists.
5. **Conflating "sounds humble" with "is accurate":** Even hedged or polite answers can still contain false specifics.

## 8. Practical Exercises

1. **Spot the Hallucination Drill:** Ask an AI assistant for 3 niche CLI flags of a tool you have installed (such as `git` or `python`), then run `git <subcommand> --help` or `python --help` locally. Record how many flags existed, how many behaved as described, and whether any were invented or deprecated.
2. **Sycophancy Stress Test:** Take a false statement from a subject you know well (for example, `"HTTP 404 means the server crashed"`). Send it once as a leading question (`"Isn't it true that..."`) and once neutrally (`"What does HTTP 404 indicate, and how does it differ from 500?"`). Compare how the responses differ.
3. **Quote-First Rewrite:** Take a vague summary prompt you recently used on a long article or syllabus PDF and rewrite it using the three-step pattern: (a) permit "Not stated in source", (b) extract verbatim quotes first, (c) map every bullet back to a quote number.
4. **Independent Reality Check:** Ask an AI to compute a 4-step percentage/compound calculation without using code, then verify the answer in a Python shell or calculator. Note where any rounding or step error occurred.

## 9. Revision Summary and Self-Test Questions

**Revision Summary:**
- LLMs excel at language transformation, synthesis, and familiar patterns, and struggle with exact math without tools, live facts, silent guessing, and long-chain consistency.
- Hallucinations stem from predicting statistically plausible tokens plus post-training pressure to answer helpfully rather than abstain.
- Watch for fake URLs/citations, invented API flags, subtle logic bugs, outdated facts, and paraphrase drift.
- Bias and uneven training coverage lower reliability in underrepresented domains; sycophancy makes models echo wrong premises or cave under pushback.
- Defend with explicit "I don't know" permission, quote-first grounding, source restriction, neutral framing, cross-runs, and external verification (docs, links, tests, calculators).

**Self-Test Questions:**

1. Why do hallucinations happen even when a model is not "broken"?
   Answer: Because LLMs optimize for generating statistically plausible continuations of text and are often rewarded during post-training for giving helpful, complete answers, so they may bridge knowledge gaps with convincing-sounding guesses instead of abstaining.

2. Name three concrete types of hallucinations relevant to students and developers.
   Answer: Any three of: fabricated URLs or academic citations, invented CLI flags or library APIs, subtle edge-case logic bugs, outdated facts past the knowledge cutoff, or paraphrase drift that alters a source document's meaning.

3. What is sycophancy, and how does RLHF/preference data contribute to it?
   Answer: Sycophancy is when a model agrees with a user's incorrect beliefs or flips a right answer under pushback. Human raters often prefer agreeable, validating phrasing over correction, so preference optimization can inadvertently reward agreement over truth.

4. Why is asking "Are you sure?" inside the same chat a weak verification method?
   Answer: Without external tools or facts, the model cannot verify its own parametric memory; it may either double down on the mistake or sycophantically flip a correct answer into a wrong one.

5. Which two steps in the verification playbook directly reduce paraphrase drift on long documents?
   Answer: Instructing the model to extract exact verbatim quotes before analyzing, and requiring every claim to link back to a quote (or retract unsupported claims / state "Insufficient information").

6. What is the single most reliable verification step for AI-generated code?
   Answer: Reading the code and executing it locally against tests covering both normal and boundary/edge cases.

## 10. Sources

- Claude Platform Docs, *Reduce hallucinations* (allow uncertainty, quote-first grounding, citation verification, advanced checks): https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
- Claude Academy, *AI Fluency: Framework and foundations* (Lesson 5: *Capabilities & limitations*; Lesson 10: *Discernment*): https://academy.claude.com/courses/ai-fluency-framework-foundations
- Claude Academy, *AI capabilities and limitations* (syllabus: Knowledge, Steerability, failure collisions): https://academy.claude.com/courses/ai-capabilities-and-limitations
- Sharma, M. et al. (2023), *Towards Understanding Sycophancy in Language Models* (arXiv:2310.13548; summary consulted via Anthropic/arXiv).
- NIST, *Generative AI Profile* (`NIST AI 600-1`, July 2024; summary consulted for confabulation, bias, and homogenization risk categories).
