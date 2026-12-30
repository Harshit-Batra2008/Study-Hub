# Chapter 1: AI and LLM Foundations

## 1. Introduction

Before you can trust, critique, or steer an AI assistant, you need a reliable mental model of what it actually is. Without that model, AI behavior feels magical one minute and mysteriously broken the next: it writes a clean sorting function in seconds, then gets a simple character count wrong or forgets a constraint you gave twenty messages ago.

**Why it matters:** Treating a large language model (LLM) like a database, a calculator, or a human mind causes predictable mistakes. Understanding tokens, probabilities, context windows, and the gap between training and inference lets you predict where an AI will excel and where it will stumble.

**What you will learn:**
- The nested differences between AI, machine learning (ML), deep learning (DL), and generative AI.
- How LLMs generate text conceptually via next-token prediction, probability distributions, and temperature.
- What tokens and context windows are, why words do not equal tokens, and why long chats degrade ("lost in the middle" and context rot).
- How training (pretraining and post-training/RLHF) differs from inference, and why a normal chat does not permanently teach the model.

## 2. Prerequisites

- Comfort using a web-based AI chat assistant for basic questions or writing tasks.
- No calculus, linear algebra, or Python required (optional familiarity with programming terms like strings and lists helps with the tokenizer examples).

## 3. Core Explanation

### 3.1 AI vs ML vs Deep Learning vs Generative AI

These four terms are nested circles, not synonyms. Each layer narrows how the system learns and what it produces.

- **Artificial Intelligence (AI):** The broad field of building machines that perform tasks usually associated with human judgment, such as playing chess, routing packages, or reading text. Early AI relied heavily on hand-written `if/then` rules rather than learning from data.
- **Machine Learning (ML):** A subset of AI where systems learn statistical patterns from data instead of following only hand-coded rules. Example: a spam filter trained on labeled emails learns which word patterns indicate junk mail.
- **Deep Learning (DL):** A subset of ML that uses multi-layered artificial neural networks to learn rich representations automatically from large datasets such as images, audio, or raw text.
- **Generative AI (GenAI):** A branch of deep learning (and related models) that *creates new content* such as text, code, images, or audio rather than only classifying or scoring existing inputs. Modern **Large Language Models (LLMs)** are transformer-based generative models trained on vast corpora of text and code.

As Claude Academy's *Generative AI fundamentals* lesson highlights, three ingredients converged to make modern LLMs possible: the **transformer architecture** (which lets models weigh relationships across tokens efficiently), **massive digital datasets**, and **large-scale compute**.

### 3.2 How LLMs Work Conceptually: Next-Token Prediction

An LLM does not look up a pre-written answer in a hidden file cabinet. It generates text **one token at a time** by predicting a probability distribution over its entire vocabulary for the next token, given all tokens seen so far.

Consider the partial sentence: `"The capital of France is"`.
Inside the model, layers of matrix multiplications turn that sequence into scores for every token in its vocabulary (often tens of thousands to over a hundred thousand tokens). After normalization (softmax), the model might assign rough probabilities like:
- `" Paris"` -> very high probability
- `" Lyon"` -> tiny probability
- `" banana"` -> essentially zero probability

Notice the crucial consequence: **next-token prediction optimizes for plausible continuation, not verified truth.** Because training text contains huge amounts of true facts, code, and reasoning, plausible often equals accurate. Whenever the prompt asks about rare facts, private context, or arithmetic not easily solved in one jump, plausibility and truth quietly drift apart.

#### Temperature Intuition
Once the model outputs a probability distribution for the next token, a sampling strategy picks which token to emit:
- **Low temperature (near `0`):** Sharply favors the highest-probability token. Output is more deterministic, focused, and repeatable (useful for structured extraction, classification, or code edits).
- **Higher temperature (for example, `0.7` to `1.0`):** Flattens the distribution somewhat so lower-ranked plausible tokens get picked more often. Output becomes more varied and creative, but also carries a higher risk of drifting off-topic or inventing details.
- Even at temperature `0`, exact reproducibility across calls is not always guaranteed on distributed hardware due to floating-point differences and batching.

### 3.3 Tokens and Context Windows

LLMs do not read letters or whole words directly. A **tokenizer** splits raw text into integer IDs representing **tokens** (common words, subword pieces, punctuation, whitespace, or code symbols).

Why **counting words does not equal counting tokens**:
- A common short English word like `"cat"` or `" the"` is usually 1 token.
- Long, rare, or misspelled words split into multiple subwords (for example, `"unbelievable"` or `"tokenization"` might become 2 to 4 tokens).
- Punctuation, indentation, JSON braces, numbers, and non-Latin scripts often consume *more* tokens per word than plain English prose.
- Rough rule of thumb for everyday English text: **1 token is about 0.75 words** (or roughly 4 characters), though code, tables, and non-English languages can use far more tokens per unit of meaning.

That mismatch explains why LLMs famously stumble on character-level tasks like "count every `r` in strawberry" unless they spell it out step by step or run a script: the model sees token IDs, not individual characters laid out cleanly in a grid.

#### The Context Window as Working Memory
The **context window** is the maximum number of tokens an LLM can inspect during a single request, combining *everything* in the turn:
- System instructions and hidden developer framing.
- Every prior message in the conversation (plus uploaded documents, images, or tool definitions).
- The new response the model generates (including internal reasoning/thinking tokens where enabled).

Two realities govern long context windows:
1. **Cost and memory scale up:** Longer prompts require more compute and memory, and chat interfaces may silently truncate or summarize older turns once you hit the limit (rolling FIFO or compaction), while APIs return an overflow error if input exceeds the window.
2. **Capacity does not equal uniform attention:** Research by Liu et al. (2023), *"Lost in the Middle"*, showed a U-shaped recall curve in long-context tasks: models recall facts placed at the **beginning** (primacy) or **end** (recency) more reliably than facts buried in the middle. Developer documentation also notes **context rot**: as token counts climb with noisy history, accuracy and instruction adherence degrade even inside a nominally huge window.

### 3.4 Training vs Inference

It helps to separate an LLM's life into distinct phases:

1. **Pretraining:** Over weeks or months on massive compute clusters, the model reads vast text and code corpora and repeatedly predicts the next token, updating billions of numerical weights (parameters) so its predictions improve. This builds broad language skill, world patterns, and a fixed **knowledge cutoff** (it cannot know events that happened after its training data was collected unless given external tools or pasted text).
2. **Post-training (Supervised Fine-Tuning and RLHF / Preference Tuning):** Developers refine the pretrained base model on curated instruction-response pairs and human/automated preference feedback so it answers questions, refuses harmful requests, and follows instructions instead of merely completing documents.
3. **Inference:** This is what happens every time you send a prompt. The model's weights are **frozen**. It performs a forward pass over your prompt tokens, streams out generated tokens, and returns no lasting weight change when the session ends.

Because weights are frozen during inference, **your chat does not permanently retrain the model**. When an assistant seems to "remember" something across turns, the app is simply resending the earlier conversation inside the context window. When a tool offers a "memory" feature, it saves a short text note externally and pastes that note back into future context windows.

## 4. Worked Good-vs-Bad Examples

### Example A: Managing the Context Window
- **Bad approach:** Pasting an entire 40-page course PDF, three unrelated homework drafts, and 60 back-and-forth messages, then asking at the bottom: `"Remember rule #2 from message 4 and summarize page 19."`
  - *Why it fails:* Signal drowns in noise. Important instructions sit deep in the middle of a bloated context window, raising cost, latency, and the chance of context rot or silent truncation.
- **Good approach:** Starting a fresh chat with only the relevant excerpt from page 19, putting the exact rule right at the top or bottom of the prompt, and stating: `"Using only the excerpt below, write a 5-bullet summary obeying Rule #2: define every technical term on first use."`
  - *Why it succeeds:* High signal-to-noise ratio, critical instructions positioned in high-attention regions, and bounded working memory.

### Example B: Expecting Live Learning During a Chat
- **Bad approach:** Spending 30 minutes correcting a model in Chat A about your team's custom folder layout, then opening a brand-new Chat B and saying: `"Generate a script matching the layout I just taught you."`
  - *Why it fails:* Confuses inference with training. Chat B has an empty context window and frozen weights; it has zero access to Chat A unless you supply a summary or project instructions file.
- **Good approach:** At the end of Chat A, asking for a compact 10-line summary of the layout rules, saving it in your own notes, and pasting those 10 lines into Chat B when needed.
  - *Why it succeeds:* Treats context as portable working memory that *you* control.

## 5. Visual Tables and Diagrams

### Comparison Table: AI vs ML vs Deep Learning vs Generative AI

| Layer | Core mechanism | Typical task | Concrete example |
| --- | --- | --- | --- |
| **AI** | Rules, search, logic, or learned models | Intelligent decision-making | Chess engine, rule-based tax checker |
| **ML** | Statistical learning from labeled/unlabeled data | Classification, regression, ranking | Email spam detector, house-price predictor |
| **Deep Learning** | Multi-layer neural networks learning features from raw data | Perception and complex pattern mapping | Speech recognition, medical image classifier |
| **Generative AI (LLMs)** | Transformer predicting next token probabilities | Creating new text, code, or media | Drafting notes, explaining code, summarizing docs |

### Diagram: Training vs Inference Pipeline

```text
PHASE 1: PRETRAINING (offline, expensive, months)
[Vast text & code corpus] -> [Next-token prediction] -> [Base model weights]
                                                        (Knowledge cutoff fixed here)

PHASE 2: POST-TRAINING (offline, curated data & feedback)
[Base weights] + [Instruction pairs + RLHF/preferences] -> [Assistant weights]
                                                           (Helpful, conversational style)

PHASE 3: INFERENCE (every chat turn, weights FROZEN)
[System prompt + History + Docs + Your prompt]  <-- Context Window (working memory)
                     |
                     v
            [Forward pass only] -> [Probability dist over next token] -> [Sampled token]
                     ^                                                         |
                     +------------------ repeat token by token ----------------+
```

### Diagram: Tokenization & Context Window Accumulation

```text
Turn 1: [System][User1][Asst1]
Turn 2: [System][User1][Asst1][User2][Asst2]
Turn 3: [System][User1][Asst1][User2][Asst2][User3][Asst3]
        |<----------- grows toward hard context limit ----------->|
                 ^^^^^^
        Middle turns receive weaker attention ("lost in the middle")
```

## 6. Rules and Checklists

### Core Rules
1. **Separate knowledge from working memory:** If the model must know a private rule, exact document, or post-cutoff fact, put it in the context window (or attach a verified source).
2. **Place critical constraints at the edges:** Put key instructions at the start or end of long prompts, not buried between ten pasted sections.
3. **Start fresh on topic switches:** A new task deserves a new chat so stale guesses do not pollute the context window.
4. **Use deterministic tools for exact counting or math:** Because tokenization hides characters and digits, verify counts, dates, and arithmetic with code or a calculator.

### Context Hygiene Checklist
- [ ] Did I include only the excerpt/code needed for this exact question?
- [ ] Are my must-follow constraints easy to find at the top or bottom?
- [ ] If the thread is long and drifting, did I summarize decisions and start a fresh chat?
- [ ] Have I remembered that the model has a knowledge cutoff unless a tool fetched live data?

## 7. Common Mistakes

1. **Believing the model "looks up" stored essays:** It synthesizes tokens probabilistically from weights and context, which is why citations and quotes must be checked.
2. **Assuming 100k+ tokens means "read everything perfectly":** A huge context window allows long input; it does not prevent missed details or instruction drift in the middle.
3. **Confusing "memory" with permanent retraining:** Standard conversations never update core model weights.
4. **Blaming the prompt when the task hits a token limit:** Asking an LLM to count letters, align fixed-width ASCII art, or sort 500 numbers accurately without code fights its tokenizer representation.
5. **Expecting identical answers at higher temperature:** Creativity settings deliberately introduce randomness; use concise verification checks rather than assuming determinism.

## 8. Practical Exercises

1. **Word vs Token Estimation:** Take a 50-word paragraph of prose, a 50-word Python function with indentation, and a 50-word JSON snippet. Predict which uses the most tokens and explain why (punctuation, whitespace, identifiers, split subwords).
2. **Context Reset Test:** In a long multi-topic chat, notice when the assistant starts forgetting an early formatting rule. Summarize your goal and rules in 5 lines, open a fresh chat with only those 5 lines plus your task, and compare the output quality.
3. **Explain the Frozen-Weights Rule:** In 3 sentences of your own words, explain to a friend why telling a chatbot "remember this forever" in one tab does not train the underlying model for everyone else.
4. **Temperature Decision Drill:** Label whether you would prefer low or higher temperature for each task: (a) extracting dates from an invoice into JSON, (b) brainstorming 10 blog titles, (c) refactoring a function with strict behavior preservation, (d) writing a short analogy for recursion.

## 9. Revision Summary and Self-Test Questions

**Revision Summary:**
- AI > Machine Learning > Deep Learning > Generative AI (LLMs).
- LLMs generate one token at a time from probability distributions shaped by pretraining and post-training; temperature shifts how tightly sampling sticks to the top token.
- Tokens are subword pieces, not words; counting words does not match token usage, especially for code, symbols, or non-English text.
- The context window is the model's finite working memory; longer noisy contexts trigger context rot and middle-of-context recall drops.
- Inference keeps model weights frozen; conversations do not permanently retrain the model.

**Self-Test Questions:**

1. How does generative AI differ from a traditional machine learning spam classifier?
   Answer: A traditional classifier labels or scores existing inputs (spam vs not spam), while generative AI creates new content such as text, code, or images by predicting sequences of tokens.

2. Why can an LLM produce fluent, confident prose that is still factually wrong?
   Answer: Because next-token prediction optimizes for statistically plausible continuations given its weights and context, not for checking ground truth.

3. Give two reasons why word count is an unreliable proxy for token count.
   Answer: Tokenizers split rare, long, or non-English words into multiple subword tokens, and punctuation, whitespace, numbers, and code symbols often consume extra tokens independently of word boundaries.

4. What does the "lost in the middle" phenomenon advise about where to put critical constraints in a long prompt?
   Answer: Place critical instructions and key reference snippets near the beginning or end of the prompt (where attention/recall tends to be stronger) and strip irrelevant middle content.

5. What happens to a model's weights during a normal chat turn (inference)?
   Answer: Nothing. Model weights remain frozen during inference; apparent "memory" within a session comes from resending earlier turns or saved notes inside the context window.

6. What is the main difference between pretraining and post-training?
   Answer: Pretraining teaches broad language and world patterns by predicting next tokens across massive corpora (fixing the knowledge cutoff), while post-training (fine-tuning and preference tuning/RLHF) shapes the model to follow instructions and converse helpfully and safely.

## 10. Sources

- Claude Academy, *AI Fluency: Framework and foundations* (Lesson 4: *Generative AI fundamentals*; Lesson 5: *Capabilities & limitations*): https://academy.claude.com/courses/ai-fluency-framework-foundations
- Claude Academy, *AI capabilities and limitations* (course syllabus, four machine properties framing): https://academy.claude.com/courses/ai-capabilities-and-limitations
- Claude Platform Docs, *Context windows* (working memory, token accumulation, context rot, overflow behavior): https://platform.claude.com/docs/en/build-with-claude/context-windows
- OpenAI Academy, *AI Foundations* (course overview metadata): https://academy.openai.com/public/courses/ai-foundations-dnq5w
- Liu, N. F. et al. (2023), *Lost in the Middle: How Language Models Use Long Contexts* (arXiv:2307.03172; summary consulted).
