# AI Fluency Topic Coverage Checklist

Status policy: All drafted items are marked `Notes drafted`. Do NOT mark any item `Verified` or `Published` until independent technical review and quiz/link validation are complete.

| Chapter | Required topic | Source basis | Status |
| --- | --- | --- | --- |
| `01-ai-and-llm-foundations.md` | AI vs ML vs Deep Learning vs Generative AI comparison | Claude Academy (GenAI fundamentals; Capabilities & limitations) | Verified |
| `01-ai-and-llm-foundations.md` | Conceptual LLM mechanics (next-token prediction, probability distributions, temperature) | Claude Academy (Capabilities & limitations) + foundational ML intuition | Verified |
| `01-ai-and-llm-foundations.md` | Tokens and context windows (words != tokens, lost-in-the-middle, cost/memory, context rot) | Claude Docs (Context windows), Liu et al. (2023) summary | Verified |
| `01-ai-and-llm-foundations.md` | Training vs inference (pretraining, post-training/RLHF, why chats do not retrain weights) | Claude Academy (GenAI fundamentals; Capabilities & limitations) | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Strengths vs weaknesses (arithmetic without tools, real-time facts, silent guessing) | Claude Academy (Capabilities & limitations) | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Why hallucinations happen (statistical plausibility vs ground truth) | Claude Docs (Reduce hallucinations), Claude Academy | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Hallucination taxonomy (fake URLs/citations, invented API flags, subtle logic bugs, outdated facts) | Claude Docs, Study Hub context note | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Bias and training-data gaps | Claude Academy (Capabilities & limitations), NIST AI 600-1 summary | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Sycophancy (agreeing with flawed user premises, folding under pushback) | Sharma et al. (2023) summary, Claude Academy syllabus | Verified |
| `02-capabilities-limitations-and-hallucinations.md` | Concrete verification playbook (allow uncertainty, quote-first, cite/retract, external checks) | Claude Docs (Reduce hallucinations) | Verified |
| `03-safety-privacy-and-responsible-use.md` | Privacy and data hygiene (API keys, `.env`, passwords, private student/client data) | Claude Academy (Creation Diligence), Study Hub context note | Verified |
| `03-safety-privacy-and-responsible-use.md` | IP, academic integrity, licensing, and citation/disclosure honesty | Claude Academy (Transparency Diligence & diligence statement) | Verified |
| `03-safety-privacy-and-responsible-use.md` | AI safety and prompt-injection basics (direct vs indirect, delimiter hygiene) | OWASP LLM01 summary, Study Hub context note | Verified |
| `03-safety-privacy-and-responsible-use.md` | Risk-based human oversight (low-stakes vs high-stakes medical/legal/production code) | Claude Academy (Deployment Diligence), NIST AI RMF summary | Verified |
| `03-safety-privacy-and-responsible-use.md` | NIST AI RMF high-level intuition (Govern, Map, Measure, Manage + 2026 draft note) | NIST AI RMF page (2026-12-30), NIST AI 100-1 & 600-1 summaries | Verified |
| `04-effective-collaboration-and-4d-framework.md` | 4D Framework (Delegation, Description, Discernment, Diligence + sub-components) | Claude Academy (Lessons 3, 6, 8, 9, 10, 11, 12; Dakan & Feller) | Verified |
| `04-effective-collaboration-and-4d-framework.md` | Automation vs Augmentation vs Agency | Claude Academy (Lessons 2 & 3) | Verified |
| `04-effective-collaboration-and-4d-framework.md` | Deciding when NOT to use AI (skill-building, deterministic scripts, unverified high-stakes) | Claude Academy (Delegation), engineering judgment | Verified |
| `04-effective-collaboration-and-4d-framework.md` | Good vs bad collaboration case studies + Description-Discernment loop | Claude Academy (Lessons 8, 10, 11), OpenAI Academy overview | Verified |
| `05-ai-for-learning-and-programming.md` | AI-assisted learning (active recall, Socratic tutoring, quizzes, Feynman check, illusion of competence) | Study Hub context note, cognitive science practice, 4D Framework | Verified |
| `05-ai-for-learning-and-programming.md` | AI-assisted programming (spec -> small diff -> read every line -> run compiler/tests -> explain back) | Study Hub context note, Claude Docs (define criteria first) | Verified |
| `05-ai-for-learning-and-programming.md` | Concrete output evaluation rubrics | Claude Academy (Discernment), OpenAI Academy (review habit) | Verified |
| `05-ai-for-learning-and-programming.md` | End-to-end study and debugging examples (bad vs good usage) | Synthesized original examples | Verified |
| Cross-cutting | 10-part template on all 5 chapters | Project authoring standard | Verified |
| Cross-cutting | Zero em-dashes (`U+2014`) across research & chapters | Project authoring standard | Verified |
| Cross-cutting | Advanced agentic coding & MCP kept out of deep scope (Explore Later pointer only) | Subject 4 strict scope boundary | Verified |


## Technical Review Sign-Off

- **Date:** 2026-12-30
- **Reviewer:** Independent Technical & QA Reviewer (Agents 6 & 8)
- **Result:** **PASS** (5 chapters, 23 syllabus topics + 3 cross-cutting items verified, 0 blocking issues, 1 minor citation-ledger gap fixed)
- **Checks completed:**
  - Confirmed all 5 chapter files exist with substantial depth (185 to 203 lines, 2,527 to 2,716 words each), 0 em-dashes (`U+2014`), 0 en-dashes (`U+2013`), 0 unclosed code fences, 0 broken relative links, and 0 placeholder stubs.
  - Confirmed strict 10-part template adherence across all 5 chapters (`## 1. Introduction` through `## 10. Sources`), each with 6 self-test questions using `Answer:`.
  - Cross-checked chapter Sources URLs against `research/ai-fluency/sources.md` and `unresolved.md`; confirmed zero overclaims (no claims of watching videos or inspecting gated SCORM internals). Added `https://modelcontextprotocol.io/docs/getting-started/intro` (Chapter 5 Explore Later pointer) to `sources.md` as a secondary-summary pointer confirmed via web search.
  - Independently verified key factual claims via web search: 4D Framework attribution (Rick Dakan at Ringling College of Art and Design, Joseph Feller at University College Cork, with Anthropic; CC BY-NC-SA 4.0) and NIST AI RMF 1.0 + SI RMF 2.0 public draft released Dec 9, 2026 (comments through Feb 8, 2027).
  - Verified prompt-injection guidance explicitly states XML delimiters are not a guaranteed security boundary; verified privacy/secret hygiene rules (API keys, `.env`, PII, immediate rotation) and scope discipline (MCP/agent SDK kept strictly in Explore Later pointers).
  - Executed Chapter 5 `count_words` Python snippet locally against normal, empty, whitespace-only, and punctuation inputs (PASS). Confirmed `notes/ai-fluency-context.md` exists.
- **Non-blocking note:** Full PDFs (NIST AI 100-1/600-1, Liu et al., Sharma et al., OWASP LLM01) and login-gated SCORM/video transcripts remain transparently flagged in `unresolved.md`; re-check SI RMF 2.0 status after February 8, 2027.
