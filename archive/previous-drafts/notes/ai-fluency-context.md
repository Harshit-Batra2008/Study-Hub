# AI Fluency, Context Engineering, Agents & MCP (AI Academy - P0/P2)

> Status: Hosted on Study Hub. Pair with **Claude Academy (AI Fluency)**, **OpenAI Academy (AI Foundations)**, **Anthropic Engineering Blog**, and **MCP Docs**.

## Overview
- **Covers**: AI fluency (4D Framework), context engineering basics, AI-assisted coding workflows, agents vs workflows, MCP overview (P2), and limitations/verification.
- **Why it matters**: Strong developers know **when** to delegate to AI, **how** to feed the right context, and **how** to verify outputs rigorously.
- **Prerequisites**: Basic prompt writing.
- **Outcomes**: Apply the 4D Framework to study/coding, design clean context windows, and understand where agents and MCP fit (without over-engineering).

## 1. The 4D Framework (AI Fluency - P0)
*(Summary of core concepts from Claude Academy's "AI Fluency: Framework & Foundations".)*
1. **Delegation**: Decide what you should do yourself, what to co-create with AI, and what is safe to hand off.
2. **Description**: Communicate goal, audience, constraints, and examples clearly so AI knows what "good" looks like.
3. **Discernment**: Evaluate outputs critically for accuracy, bias, missing edge cases, and subtle bugs.
4. **Diligence**: Take responsibility for privacy, academic honesty, citations, licensing, and final verification before shipping or submitting.

## 2. Context Engineering Basics (P1)
- **Context > clever wording**: Models fail more often from missing or noisy context than from phrasing.
- **What belongs in context**: Exact goal, relevant files/functions only, constraints/conventions, error logs, and acceptance tests.
- **What hurts context**: Dumping whole unrelated repos, conflicting old instructions, or repeating stale guesses.
- **Compaction habit**: On long chats, summarize decisions, open bugs, and current file paths so signal stays high.

## 3. AI-Assisted Programming Workflow
1. Write a clear spec or failing test first (even 3 lines).
2. Inspect AI-suggested diffs line by line (look for invented APIs, swallowed errors, hardcoded paths, missing bounds checks).
3. Run tests / compiler / linter locally.
4. Understand the logic well enough to rewrite key lines from memory (do not outsource your learning!).

## 4. Workflows vs Agents & MCP (Later Stage - P2)
- **Workflow**: Fixed, predictable code path where LLMs handle specific steps (classification, drafting, extraction). Easier to test and debug.
- **Agent**: LLM decides in a loop which tools to call next based on observations until a stopping condition is reached. More flexible, harder to predict; needs strict guardrails and verification.
- **Model Context Protocol (MCP)**: An open standard for connecting AI clients to external tools, data sources, and prompt templates through one consistent server interface instead of custom glue code per tool.

## 5. AI Limitations & Verification Checklist
- [ ] Did I verify factual claims, URLs, and library flags against official docs?
- [ ] Did I run every code snippet locally?
- [ ] Did I remove any secrets, tokens, or personal data before pasting into a tool?
- [ ] Can I explain why the solution works without looking at the chat?

## 6. Quick Self-Check Questions
1. In the 4D Framework, which skill catches subtle bugs and hallucinations?
   - Answer: **Discernment**.
2. Why prefer a deterministic workflow over an autonomous agent when steps are known in advance?
   - Answer: Workflows are cheaper, faster, easier to test, and more predictable.
3. What problem does MCP solve?
   - Answer: It standardizes how AI apps connect to external tools and data sources so each integration does not need bespoke wiring.

## External Resources
- Claude AI Fluency: https://academy.claude.com/courses/ai-fluency-framework-foundations
- OpenAI Academy AI Foundations: https://academy.openai.com/public/courses/ai-foundations-dnq5w
- Anthropic Engineering Blog: https://www.anthropic.com/engineering
- Model Context Protocol Docs (P2): https://modelcontextprotocol.io/docs/getting-started/intro
