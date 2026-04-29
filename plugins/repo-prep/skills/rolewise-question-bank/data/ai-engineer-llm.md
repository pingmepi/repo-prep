# Interview Question Bank: AI Engineer (LLM)

**Role slug:** `ai-engineer-llm`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through how you'd design a RAG pipeline from document ingestion to response generation. What are the bottlenecks and where do most RAG systems fail?
2. How do you think about chunking strategy for a RAG system — what factors influence chunk size and overlap, and what breaks when you get it wrong?
3. What's the difference between dense retrieval and sparse retrieval (BM25)? When would you use hybrid search?
4. Walk me through how you approach prompt versioning and change management in a production system. What breaks if you don't?
5. How do you evaluate an LLM-powered feature before deploying it? What does your eval harness look like?
6. What's the difference between zero-shot, few-shot, and fine-tuning? Walk me through how you decide which to use for a new task.
7. How do you handle context window limits in practice — what strategies exist and what are their tradeoffs?
8. Walk me through the lifecycle of a tool call in an LLM agent. What are the failure points?
9. How do you think about LLM output parsing — when do you use structured outputs vs. free-text parsing?
10. What's prompt injection, and how do you protect against it in a system that accepts user-provided input as context?
11. How do you approach cost management for LLM API calls at scale — what levers do you have?
12. Walk me through how you'd implement a fallback strategy when an LLM API is unavailable or returns errors.
13. How do you think about latency in an LLM application — what contributes to it, and what can you actually control?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has the shift to multi-modal models changed what LLM applications can do? What new product patterns have become feasible?
2. What's your take on the "context is all you need" vs. fine-tuning debate for customizing model behavior?
3. How do you think about agentic systems vs. single-call LLM integrations — what problems does each solve, and what does each introduce?
4. What's changed about LLM observability and tracing? How do tools like LangSmith or Arize Phoenix differ from traditional APM?
5. How has the emergence of smaller, capable models (Llama 3, Mistral, Phi) changed your architecture decisions for production systems?
6. What's your opinion on LLM orchestration frameworks (LangChain, LlamaIndex, DSPy) — when do they help vs. when do they add complexity?
7. How has streaming output changed UX patterns for LLM applications? What engineering considerations does it introduce?
8. What's your take on using LLM-as-a-judge for automated evaluation — where does it work, where does it break down?
9. How do you think about caching LLM responses — what are the use cases and the consistency tradeoffs?
10. What's changed about prompt engineering as models have gotten more capable? What practices have become obsolete?
11. How has the emergence of structured output features (JSON mode, function calling, tool use) in LLM APIs changed application architecture?
12. What's your opinion on the current state of AI agent reliability — what's genuinely production-ready vs. still experimental?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. Design a customer support chatbot that handles a 1000-article knowledge base and needs to escalate to human agents. Walk through your architecture decisions.
2. Your RAG system is returning irrelevant documents for a significant portion of queries. Walk me through your debugging and improvement process.
3. You need to build an LLM-powered code review tool that leaves inline comments. What are the architectural components and what are the failure modes?
4. Design an eval pipeline for an LLM feature where ground truth is hard to define (e.g., a writing assistant). How do you know if you're improving?
5. Your LLM application is hallucinating factual claims about your product. How do you detect this in production and reduce it?
6. Design a multi-agent system for a complex workflow (e.g., research + write + review). How do you handle failures and partial completions?
7. Your LLM API costs tripled last month. Walk me through how you'd investigate and reduce costs without killing product quality.
8. You need to build a system that keeps answers grounded in a specific document set and refuses to answer outside it. What's your approach?
9. A user reports the LLM assistant behaved unexpectedly in a way that could cause harm. Walk me through your incident response process.
10. Design a document question-answering system that needs to cite specific passages and acknowledge uncertainty. What are the key design decisions?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. What's the most common failure mode in a naive RAG implementation — where does retrieval go wrong and how do you diagnose it?
2. Walk me through how prompt injection gets introduced through user content and what the attack looks like in practice.
3. What breaks when you don't evaluate your LLM system before shipping? Walk me through a real failure scenario.
4. What's wrong with using human-written examples as few-shot prompts without any evaluation process for them?
5. What failure modes emerge when you give an agent too many tools or the tool descriptions are ambiguous?
6. Walk me through how a poorly designed eval set can mislead you about whether your LLM feature is actually working.
7. What are the failure modes of using LLMs for tasks that require strict determinism or mathematical precision?
8. What goes wrong when you don't implement any form of output validation for LLM responses in a production system?
9. Your LLM pipeline was working well in development but degrades in production. What are the most common causes of this gap?
10. What's the danger of blindly accepting LLM confidence signals ("I'm certain that...") when building downstream logic?
11. Walk me through how context poisoning attacks work and what design choices reduce the attack surface.
