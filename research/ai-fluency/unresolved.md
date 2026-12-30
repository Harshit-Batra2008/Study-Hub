# Unresolved & Uninspected Items

Honest record of material that could not be directly inspected during the 2026-12-30 research pass. Do not cite details inside these items as directly verified until inspected in an authenticated browser or by downloading the primary documents.

## 1. Login-Gated / SCORM-Packaged Course Content
- **OpenAI Academy: *AI Foundations* (`https://academy.openai.com/public/courses/ai-foundations-dnq5w`)**
  - What was inspected: Public Next.js `__NEXT_DATA__` JSON (course title, subtitle, ~70 min duration, prerequisites, accredible badge pass threshold of 80%, and two `SCORM_SCO` item titles: *AI Foundations* and *AI Foundations Assessment*).
  - What was NOT inspected: Rendered client-side UI, internal SCORM lesson slides, video content, interactive exercises, specific module titles inside the SCORM package, and assessment questions (requires signing in with a ChatGPT/OpenAI Academy account).

## 2. Video Streams & Dynamic Transcripts
- **Claude Academy: *AI Fluency: Framework and foundations***
  - What was inspected: Full static HTML text of the course landing page and Lessons 2 through 12 (objectives, video summary blurbs, key takeaways, exercise instructions, reflection prompts, diligence statement, license).
  - What was NOT inspected: Actual video recordings, interactive `Transcript` tab contents (tabs exist in DOM markup but transcripts are not embedded in static HTML), Lessons 1, 13, and 14 (intro, conclusion, additional activities), quiz questions, and companion role-specific tracks (such as *AI Fluency for students* and *AI Fluency for builders*).
- **Claude Academy: *AI capabilities and limitations***
  - What was inspected: Course overview and 13-lesson syllabus page (static HTML).
  - What was NOT inspected: Individual lesson pages (Lessons 1 through 13), interactive practice widgets, videos, transcripts, and course quiz.

## 3. Full PDFs & Primary Articles Consulted Only via Summaries or Index Pages
- **NIST AI RMF 1.0 (`NIST.AI.100-1`) & NIST AI RMF Playbook:** Overview page (`nist.gov/itl/ai-risk-management-framework`) was fetched directly; the full PDF (`nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf`) and interactive Playbook pages were not downloaded. Function definitions (Govern, Map, Measure, Manage) were cross-checked via web search summaries.
- **NIST Draft *Super Intelligence Risk Management Framework (SI RMF) 2.0* (Dec 9, 2026):** Only the announcement notice on `nist.gov/itl/ai-risk-management-framework` was read (public comment window open until Feb 8, 2027). The draft text itself was not inspected; chapters keep AI RMF 1.0 as the stable baseline and flag the draft transparently.
- **NIST AI 600-1 (*Generative AI Profile*, July 2024):** Referenced via search summary only; full PDF not downloaded.
- **Anthropic Engineering Blog (`anthropic.com/engineering`):** Only the index page listing 30 article titles and dates was fetched; individual article bodies were not fetched (most are agent/MCP/eval deep dives outside Subject 4 core scope).
- **Liu et al. (2023) *Lost in the Middle*, Sharma et al. (2023) *Towards Understanding Sycophancy in Language Models*, and OWASP LLM01 (*Prompt Injection*):** Used via web search summaries rather than full PDF/spec downloads. Exact quantitative benchmark percentages were intentionally omitted from chapters unless verified directly in primary papers.

## 4. Follow-Up Review Needed Before Marking "Verified"
- Verify exact wording and section numbers if citing specific subcategories of NIST AI 100-1 (for example, `GOVERN 1.1`, `MAP 2.3`) or if SI RMF 2.0 is finalized after Feb 2027.
- Spot-check external links periodically for redirects or URL changes (note `docs.anthropic.com` already redirects to `platform.claude.com/docs`).
- Run a technical accuracy review and learner read-through of all 5 chapters plus self-test answers before promoting checklist items from `Notes drafted` to `Verified`.
