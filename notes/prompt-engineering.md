# Prompt Engineering Study Notes (AI Academy - P0)

> Status: Hosted on Study Hub. Pair with **DeepLearning.AI Prompt Engineering** and **Anthropic Prompt Engineering Interactive Tutorial**.

## Overview
- **Covers**: Clear prompting structure, delimiters, few-shot examples, step-by-step reasoning, coding prompts, and output verification.
- **Why it matters**: Better prompts turn vague retries into reliable, repeatable outputs across coding, studying, and writing.
- **Prerequisites**: None (optional basic Python for API/notebook exercises).
- **Outcomes**: Write crisp, verifiable prompts, spot hallucinations quickly, and iterate systematically instead of guessing.

## 1. Five-Part Prompt Structure
1. **Goal**: One clear action verb ("Explain", "Refactor", "Compare", "Quiz me on").
2. **Context**: Background, audience level, language/version, constraints.
3. **Input data (delimited)**: Wrap source text/code in XML tags or triple backticks so instructions and data never mix.
4. **Rules / edge cases**: State what *not* to do (e.g., "Do not invent missing values; mark unknown items explicitly").
5. **Output format**: Table, bullet limit, JSON schema, or runnable code block.

## 2. Weak vs Strong Prompt Example
- **Weak**: `"Explain binary search."`
- **Strong**:
  ```text
  Teach recursive binary search in Python to a beginner who knows loops.
  Constraints:
  - Short sentences, max 5 bullet points for the intuition.
  - Show a trace table on [2, 5, 8, 12, 16] looking for target 12.
  - List 3 common bugs (off-by-one, unsorted input, missing base case).
  - Do not use external libraries.
  ```

## 3. High-Leverage Techniques
- **Few-shot examples**: Show 2-3 exact input -> output pairs when formatting or tone matters.
- **Separate instructions from data**:
  ```text
  Summarize the notes inside <notes>...</notes> in 4 bullets.
  <notes>
  ...paste text here...
  </notes>
  ```
- **Ask for uncertainty markers**: Explicitly allow `"I cannot verify this from the provided text"` to reduce fabrication.
- **Decompose complex tasks**: Split design -> implementation -> test -> review instead of asking for everything in one pass.
- **Self-check prompt**: After getting code, ask: `"List edge cases this code fails on, then write unit tests to prove the fixes."`

## 4. Prompting for Coding & Study
- Paste **exact error messages**, minimal failing code, and runtime versions (e.g., Python 3.14, C++17).
- Ask AI to **quiz you with hidden answers** rather than only reading summaries.
- Always **run generated code** locally; treat unexecuted output as unverified.

## 5. Common Failure Modes
1. **Overstuffed vague prompts**: Contradictory instructions produce shallow prose.
2. **Assuming AI checked live sources**: Models can guess outdated flags, APIs, or citations unless verified via docs/tools.
3. **Prompt injection via pasted text**: Untrusted text inside a prompt can contain instructions; isolate it with clear delimiters.
4. **Skipping evaluation**: One lucky run does not prove a prompt is reliable; test it across 3-5 varied inputs (including tricky edge cases).

## 6. Quick Self-Check Questions
1. Why wrap user-supplied text in `<input>` or triple backticks?
   - Answer: To separate instructions from data so the model treats the content as material to process, not commands to obey.
2. What is the single best defense against hallucinated code?
   - Answer: Execute the code with tests covering normal and edge cases.
3. When are few-shot examples most helpful?
   - Answer: When you need a strict output format, style, or classification boundary that is hard to describe in prose alone.

## External Resources
- DeepLearning.AI Prompt Engineering: https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/
- Anthropic Prompt Engineering Interactive Tutorial: https://github.com/anthropics/prompt-eng-interactive-tutorial
- Claude Academy: https://academy.claude.com/courses
