# AI Fluency Research Notes & Cross-Source Synthesis

Compiled on 2026-12-30 from official course pages, developer documentation, NIST framework overview, and supporting research summaries logged in [sources.md](sources.md).

## 1. Claude Academy: AI Fluency Framework (4D)

**Origin & license (verified from course HTML):**
- Course: *AI Fluency: Framework and foundations* (`https://academy.claude.com/courses/ai-fluency-framework-foundations`), 14 lessons, ~4 hr, 1 quiz, completion badge.
- Authors: Rick Dakan (Ringling College of Art and Design) and Joseph Feller (University College Cork), in partnership with Anthropic (supported in part by Ireland's Higher Education Authority / National Forum for the Enhancement of Teaching and Learning).
- License: CC BY-NC-SA 4.0 (framework created 2023 to 2024; course copyright 2025).
- Core definition: AI Fluency means engaging with AI in ways that are **effective, efficient, ethical, and safe**, beyond memorizing short-lived prompting tricks.

### Three Modes of Human-AI Engagement (Lesson 2 & Lesson 3)
1. **Automation:** AI executes a specific, bounded task following your instructions (for example, reformatting JSON or summarizing meeting notes you provide).
2. **Augmentation:** Human and AI collaborate iteratively as thinking and execution partners (for example, critiquing an argument, exploring design trade-offs, Socratic tutoring).
3. **Agency:** Human configures AI to act more independently on their behalf by shaping its knowledge, constraints, and behavior patterns rather than micromanaging single steps. (Note: deep agent architectures and MCP are intentionally deferred to Explore Later in Subject 4.)

### The Four Core Competencies (the 4Ds)
1. **Delegation** (Lesson 6): Deciding what work to keep human, what to co-create, and what is safe to delegate.
   - *Problem Awareness:* Clarify the actual goal, quality bar, and subtasks before opening an AI tool.
   - *Platform Awareness:* Understand what different AI systems and non-AI deterministic tools can and cannot do well.
   - *Task Delegation:* Assign subtasks strategically across human and AI strengths (the goal is not maximum automation).
2. **Description** (Lesson 8 & Lesson 9): Communicating clearly to shape a productive collaboration, not treating AI like a vending machine or search database.
   - *Product Description:* What output you want (format, audience, scope, style, acceptance criteria).
   - *Process Description:* How the AI should approach the problem (steps, constraints, methods, reasoning order).
   - *Performance Description:* How the AI should behave during the interaction (concise vs detailed, supportive vs challenging, asking clarifying questions first).
   - *Six foundational prompting habits (Lesson 9 takeaways):* give context, show examples, specify constraints, break complex tasks into steps, ask the AI to think first, and define role or tone (plus a meta-habit: ask the AI to help improve the prompt).
3. **Discernment** (Lesson 10 & Lesson 11): The flip side of Description, linked in an iterative **Description-Discernment loop**.
   - *Product Discernment:* Accuracy, relevance, coherence, edge cases, and suitability of the output.
   - *Process Discernment:* Quality of reasoning, logical gaps, skipped checks, or attention lapses in how the answer was produced.
   - *Performance Discernment:* Whether the AI stayed responsive, appropriately calibrated, and helpful in its interaction style.
   - Note: Domain knowledge directly boosts Discernment; experts spot subtle errors that novices miss.
4. **Diligence** (Lesson 12): Addresses the ethical, legal, privacy, and accountability dimension.
   - *Creation Diligence:* Choosing appropriate systems and controlling what data you share (privacy, security, ethics).
   - *Transparency Diligence:* Disclosing AI's role appropriately for the context (personal, academic, professional).
   - *Deployment Diligence:* Reviewing, verifying, and taking personal ownership of any AI-assisted work shipped under your name.
   - *Diligence statement pattern:* Name the tool, describe tasks assisted, state how outputs were verified, and explicitly affirm human responsibility (modeled by the course's own AI diligence statement acknowledging Claude 3.7).

### Companion Machine-Properties Model (*AI capabilities and limitations*)
Verified from course syllabus HTML (`https://academy.claude.com/courses/ai-capabilities-and-limitations`, 13 lessons, 3.5 hr):
- **Next Token Prediction:** Explains where fluent outputs come from and where plausible-sounding fabrication concentrates.
- **Knowledge:** Shaped by pretraining corpus, uneven topic coverage, and fixed knowledge cutoffs; mitigated by retrieval/search or direct documents.
- **Working Memory (Context Window):** Hard capacity limit plus attention drop-offs; mitigated by front-loading, chunking, and re-supplying critical info.
- **Steerability:** How tightly instructions hold vs behavioral fingerprints of training (sycophancy, verbosity, over-caution, loose confidence calibration, reasoning drift, letter-over-spirit failures).
- **Failure collisions:** Real bugs often combine two or more limits at once (for example, a long document straining working memory while asking about post-cutoff facts under a vague instruction).

## 2. OpenAI Academy: AI Foundations

**Verified public metadata (`__NEXT_DATA__` from `https://academy.openai.com/public/courses/ai-foundations-dnq5w`):**
- Title: *AI Foundations* ("Build practical skills for working with AI").
- Structure: Learning path with 2 required `SCORM_SCO` items (*AI Foundations* and *AI Foundations Assessment*), self-paced, ~70 minutes, introductory level (no technical background required).
- Completion badge: Pass the assessment at 80% or higher (issued via Accredible).
- Stated practice model: Start with a **real task you perform regularly** rather than toy examples, and build four repeatable habits:
  1. Practical understanding of how AI and LLMs work.
  2. Giving clear instructions.
  3. Providing relevant context.
  4. Reviewing outputs critically and using AI responsibly.
- Limitation noted: Actual SCORM module slides, interactive exercises, and quiz items require login and were not inspected.

## 3. Claude Platform Docs: Context Windows & Hallucination Reduction

- **Prompt engineering overview:** Before tweaking phrasing, define (1) success criteria, (2) a way to test against them, and (3) a baseline draft. Prompting does not fix every failure; sometimes model selection, retrieval, or a deterministic tool is the right fix.
- **Context windows:** Working memory that holds system instructions, conversation history, documents/images, tool definitions, and generated output (including thinking tokens where enabled). As token count grows, recall and accuracy can degrade ("context rot"). Chat apps may manage overflow via rolling FIFO truncation; API requests overflow or require compaction.
- **Hallucination reduction strategies:**
  - *Basic:* Explicitly permit "I don't know"; require direct quotes first for long documents (>20k tokens) before analyzing; verify claims with supporting citations and retract unsupported statements.
  - *Advanced:* Inspect summarized reasoning steps for bad assumptions; compare multiple runs (best-of-N) to spot inconsistencies; use iterative verification prompts; restrict answers to supplied documents only.
  - *Core warning:* These reduce hallucinations but never eliminate them; critical/high-stakes claims still require independent verification.

## 4. NIST AI Risk Management Framework (AI RMF)

**Verified from `https://www.nist.gov/itl/ai-risk-management-framework` (fetched 2026-12-30):**
- **AI RMF 1.0 (NIST AI 100-1):** Voluntary framework published January 26, 2023 by NIST's Information Technology Laboratory (ITL) to help organizations build trustworthiness into AI design, development, use, and evaluation. Supported by the NIST AI RMF Playbook, Roadmap, Crosswalk, and Generative AI Profile.
- **Status update observed on 2026-12-30:** NIST's page currently reflects a December 9, 2026 draft update titled *Super Intelligence Risk Management Framework (SI RMF) 2.0* (responding to the July 2025 White House AI Action Plan; public comments open through February 8, 2027), while still hosting AI RMF 1.0 downloads and the Playbook.
- **Four core functions of AI RMF 1.0 (from `search_web` summaries of `nist.gov`):**
  1. **Govern:** Cross-cutting policies, roles, risk tolerance, accountability, and culture across the lifecycle.
  2. **Map:** Contextualize the specific use case, stakeholders, data provenance, and potential positive/negative impacts.
  3. **Measure:** Evaluate trustworthiness characteristics (accuracy, reliability, bias, safety, security, privacy, transparency) using qualitative and quantitative testing.
  4. **Manage:** Prioritize and respond to identified risks (mitigate, transfer, avoid, monitor, incident handling, decommissioning).
- **NIST AI 600-1 (Generative AI Profile, July 2024, summary only):** Adapts the four functions to generative AI, spotlighting risks including confabulation (hallucination), information security weaknesses, privacy/IP exposure, harmful bias, and human over-reliance (automation bias).

## 5. Supporting Research & Security Takeaways (Secondary Summaries)

- **Lost in the Middle (Liu et al., 2023, arXiv:2307.03172):** Accuracy in long-context tasks forms a U-shaped curve: models attend more reliably to the beginning (primacy) and end (recency) than to the middle. Practical rule: place critical constraints and key snippets at the start or end, and trim irrelevant filler.
- **Sycophancy (Sharma et al., 2023, arXiv:2310.13548):** Models trained with human preference feedback (RLHF) can favor answers that echo a user's stated beliefs or cave under pushback ("Are you sure?"), because human raters often prefer agreeable phrasing over correction. Practical rule: ask neutrally, hide your preferred answer, and invite steel-manned counterarguments.
- **OWASP LLM01: Prompt Injection (summary):** Because LLMs process instructions and untrusted data inside the same token stream, hidden commands in emails, web pages, PDFs, or pasted text (*indirect prompt injection*) can hijack behavior alongside direct jailbreaks. Practical rule: isolate untrusted text with delimiters, enforce least privilege, and require human confirmation for high-impact actions.

## 6. Cross-Source Synthesis & Chapter Mapping

| Theme | Converging sources | Target chapter |
| --- | --- | --- |
| Mental model: AI/ML/DL/GenAI, next-token prediction, training vs inference, tokens & context limits | Claude Academy (GenAI fundamentals; Capabilities & limitations), Claude Docs (Context windows), Liu et al. (2023), OpenAI Academy overview | `01-ai-and-llm-foundations.md` |
| Failure modes: hallucinations, cutoffs, bias, sycophancy, verification playbook | Claude Academy (Capabilities & limitations; Discernment), Claude Docs (Reduce hallucinations), Sharma et al. (2023), NIST AI 600-1 | `02-capabilities-limitations-and-hallucinations.md` |
| Safety, privacy, IP/academic integrity, prompt injection, human oversight, NIST RMF | Claude Academy (Diligence), NIST AI RMF 1.0 & 600-1, OWASP LLM01, existing Study Hub note | `03-safety-privacy-and-responsible-use.md` |
| Collaboration craft: 4D Framework, Automation/Augmentation/Agency, when NOT to use AI | Claude Academy (AI Fluency Lessons 2, 3, 6, 8, 10, 11, 12), OpenAI Academy (real-task habit model) | `04-effective-collaboration-and-4d-framework.md` |
| Applied study & programming: active recall, avoiding illusion of competence, spec-diff-test-explain | Claude Academy (Description-Discernment loop, Diligence), OpenAI Academy (clear context + review), Study Hub `notes/ai-fluency-context.md` | `05-ai-for-learning-and-programming.md` |
| Explicit out-of-scope boundary | Claude Academy catalog separates AI Fluency from MCP/Agents/API courses; Anthropic Engineering lists agentic/MCP deep dives | Brief "Explore Later" pointers only (Ch 4 and Ch 5) |
