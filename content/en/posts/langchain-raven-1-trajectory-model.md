---
title: "LangChain releases raven-1, a model class it calls Trajectory Models, that evaluates million-token agent trajectories with evidence spans at a modeled $1.14 per 1,000 trajectories"
date: 2026-12-16T07:00:00+07:00
lastmod: 2026-12-16T07:00:00+07:00
categories: ["AI"]
tags: ["LangChain", "raven-1", "Trajectory Model", "agent evaluation", "LangSmith", "OpenRouter", "Vercel AI Gateway", "Qwen3.6-35B-A3B", "mixture-of-experts", "AI agents"]
description: "LangChain released raven-1 on December 16, 2026, a model the company calls a Trajectory Model, built specifically to evaluate agent trajectories, the full record of an agent session including its messages, tool calls and results. It costs $0.00075 per request plus $0.0025 per million input tokens, with tokens beyond 200,000 billed at 20 percent of the standard rate, and it returns evidence spans that point to the exact messages and tool calls behind each answer. In LangChain's internal benchmark, raven-1 scores 77.3 at a modeled cost of $1.14 per 1,000 trajectories, about 90 percent of Claude Opus 5.5's accuracy at 450 times lower cost, and LangChain says no configuration it tested offered a higher score at the same or lower cost. The model is free at launch in LangSmith Online Evaluators and on OpenRouter until December 31, 2026, and LangChain says it is trained without customer traces, is zero data retention compliant and is deployed exclusively in the US."
summary: "The announcement, by Ankush Gola, Eugene Yurtsev and Nick Hollon, and the accompanying technical report, by Nick Hollon and Eugene Yurtsev, describe a two-pass architecture: a 70-million-parameter projection model reads an entire trajectory in 128-token chunks and selects the parts relevant to each evaluation question, and a decision model fine-tuned from Qwen3.6-35B-A3B, a mixture-of-experts model with eight of its forty layers removed, answers all questions in one pass and cites the supporting evidence. LangChain says the system handles trajectories of up to 5 million tokens; in its example, a projection cut a 23,300-token coding-agent trajectory to 1,400 tokens. The training corpus was 385,200 question/answer pairs, 83 percent of them from NVIDIA's public Open-SWE-Traces and Nemotron-SFT-Agentic-v4 datasets, 13 percent synthetic and 4 percent from public classification datasets. On an evaluation set of 23,767 question/answer pairs over trajectories from six internal agents, with a median trajectory length of 72,000 tokens, raven-1's evidence spans matched the reference evidence 74.8 percent of the time. On trajectories longer than one million tokens, only long-context Jev 1.14 and Opus 5.5 scored higher than raven-1, at substantially higher costs, and LangChain argues the cost profile makes continuous evaluation of every production agent run feasible for the first time."
images: ["images/langchain-raven-1-trajectory-model-480.webp", "images/langchain-raven-1-trajectory-model-800.webp", "images/langchain-raven-1-trajectory-model-900.webp"]
image_credit:
  description: "News illustration from www.langchain.com: original image from the source article page"
  credit: "Original image: www.langchain.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.langchain.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories"
---

LangChain has released raven-1, a new type of model the company calls a Trajectory Model, designed to evaluate agent trajectories, the chronological record of an agent session including messages from humans, AI and tools, across the main agent and any subagents. The announcement was published December 16, 2026 on the LangChain blog by Ankush Gola, Eugene Yurtsev and Nick Hollon, with a companion technical report, "How we built raven-1 to evaluate million-token agent trajectories", by Nick Hollon and Eugene Yurtsev. LangChain positions raven-1 as cheap enough to run on every agent production run rather than a sample, and says it "pushes the Pareto frontier for evaluating agent trajectories".

## What a trajectory is and why evaluating them is hard

A trajectory aggregates messages from humans, AI and tools across an agent session and any subagents, in the order they first appeared. LangChain says trajectories have become the standard record of agent work and are derived from traces in its LangSmith platform, and that they show what problems agents face, which tools they call and where they fail.

The company lists three problems with evaluating them today. First, length: long-running agents produce trajectories that routinely exceed hundreds of thousands of tokens, and even large context windows struggle to read a multi-million-token trajectory in one pass, so teams truncate or summarize and can lose the parts that matter. Second, interpretability: an evaluation result alone does not tell a developer which messages or tool calls caused a failure. Third, volume: at production scale some agents produce tens of thousands of traces per second, so most teams evaluate only a small sample and miss patterns across their runs. In a chart accompanying the announcement, LangChain sampled 700 threads from seven internal agents and found 22 of the 700 exceeded one million tokens, nearly all from its coding, content and go-to-market agents, with the longest reaching 6.6 million tokens.

## How raven-1 works: a projection pass and a decision pass

The key design insight, LangChain writes, is that only a small fraction of a trajectory is relevant to any given question, so the system can decouple identifying relevant information from reasoning over it. The architecture has two passes:

- A projection model, a 70-million-parameter model that reads the entire trajectory in 128-token chunks, scores each chunk against the evaluation questions, and compiles the highest-ranked chunks into a compact "projection" that fills the decision model's context window. In the company's example, a projection for two questions, "Was the user frustrated?" and "Did the agent rerun the tests after the fix?", cut a coding-agent trajectory from 23,300 tokens to 1,400 tokens.
- A decision model fine-tuned from Qwen3.6-35B-A3B, a mixture-of-experts model, with eight of its 40 layers removed to trade some quality for less compute per token. It activates four routed experts per token when processing the trajectory and eight when processing the questions, and it reuses the key-value cache of the shared trajectory across all questions in a request.

LangChain considered two alternatives before settling on this design: smart deterministic preprocessing, which keeps short excerpts from the beginning and end of messages and iteratively expands them to fill the context window, and program writing, in which a fine-tuned 0.8B Qwen model writes a small extraction program. Both were outperformed because the model had to decide which parts were relevant without being able to inspect the trajectory itself.

The technical report says the system handles trajectories of up to 5 million tokens. Training used a corpus of 385,200 question/answer pairs: 83 percent from NVIDIA's public Open-SWE-Traces and Nemotron-SFT-Agentic-v4 datasets covering coding and non-coding agent trajectories, 13 percent synthetic questions about real and synthetic documents, and 4 percent from public classification datasets.

## Benchmarks: accuracy at a fraction of the cost

LangChain's evaluation set contains trajectories from six internal agents and 23,767 question/answer pairs, with questions of the kind it uses in online evals, such as "Is the user frustrated?" and "Did the agent call a tool that failed?". The median trajectory in the set was 72,000 tokens, with a 5th percentile of 16,000 and a 95th percentile of 1.6 million. Each question is scored as macro-averaged balanced accuracy for yes/no questions or macro-F1 for multiple choice, then averaged across 27 questions.

In that benchmark, raven-1 scored 77.3 at a modeled cost of $1.14 per 1,000 trajectories. Claude Opus 5.5 had the highest score measured, 85.3, at $497 per 1,000 trajectories. Standard Jev 1.14 scored 4.9 points lower at nearly the same cost, and its long-context variant scored higher than raven-1 at a higher cost. Liquid d1.3-ultra scored 1.0 point higher overall, but LangChain reports raven-1 achieved both higher scores and lower costs on trajectories exceeding one million tokens; only long-context Jev 1.14 and Opus 5.5 scored higher in that length range, at substantially higher costs. None of the configurations tested offered a higher score at the same or lower cost than raven-1, the company says. LangChain summarizes the result as delivering 90 percent of Opus 5.5's accuracy at 450 times lower cost.

When benchmarking the other models, LangChain used its smart deterministic preprocessing projection step so they could operate on trajectories exceeding their context window, which the company says provides a realistic benchmark of how teams would handle long trajectories in practice.

## Evidence spans

Behind its responses, raven-1 returns evidence spans: the exact text offsets within the trajectory's messages and tool calls that support each answer, expressed as JSON paths relative to the trajectory state. In the LangSmith trajectory view, the "Show evidence" feature jumps directly to the highlighted message or tool call behind an evaluation result; in the report's example, for the question refunded_wrong_customer, raven-1 cites the issue_refund call. On the internal benchmark, 74.8 percent of the evidence spans raven-1 returned matched the reference evidence.

## Availability, pricing and terms

raven-1 costs $0.00075 per request plus $0.0025 per million input tokens, with tokens beyond 200,000 billed at 20 percent of the standard rate. It is built into LangSmith Online Evaluators and was free at launch until December 31, 2026; users attach an evaluator to a project, pick raven-1 and write questions directly with no judge prompt to maintain. It supports LangSmith messages, OpenAI Chat Completions, OpenAI Responses, Anthropic Messages and ATIF trajectory formats, the last being a structured format that grew out of the Harbor framework. It is also callable as langchain/raven-1, with or without LangSmith, on OpenRouter through the System One API and on the Vercel AI Gateway. LangChain says raven-1 was trained without any customer traces, is zero data retention (ZDR) compliant and is deployed exclusively in the US.

## Serving economics

The technical report works backward from a serving cost target: assuming a GPU costing $4 per hour and sustaining 400 TFLOP/s, and a target of $0.04 per million input tokens in GPU compute, the system needs to average roughly 28,000 tokens per second over billed GPU time, or 56,000 while working if the GPU is busy half the time. At 50 percent GPU busy time the compute budget is about 72 TFLOP per 10,000-token input; the dense 27B candidate needed about seven times that, while Qwen3.6-35B-A3B, which activates only about 3 billion of its 35 billion parameters per token and lost 8 layers, fits at about 46 TFLOP. LangChain scales workers on demand with Modal and uses CPU and GPU memory snapshots to reduce startup overhead, optimizing for cost per completed evaluation including preprocessing, startup and idle time. The report notes a B200 running FP4 may be cheaper per token than an H100 running FP8 despite a higher hourly rate, provided quality and latency remain acceptable.

LangChain closes by saying it is actively working to refine raven-1 on large agent trajectories and to push performance on both the accuracy and price axes, and that it believes "all online evals will move to trajectory models".

## Caveats

All benchmark figures, costs and percentages are LangChain's own internal measurements, reported on the company's blog; no independent evaluation is cited. The announcement's 700-thread sample from seven internal agents and the technical report's 23,767-pair evaluation set from six internal agents are different datasets, and the announcement's chart caption contains an internal inconsistency (it describes 100 sampled threads alongside the 22-of-700 figure); the 22-of-700 and 6.6-million-token figures follow the chart's own title. The comparison models named in the posts, including Claude Opus 5.5, Jev 1.14 and Liquid d1.3-ultra, are named as LangChain named them; their providers were not contacted. The primary posts carry a date but no time; the front-matter date uses midnight UTC on December 16, 2026 per the convention for date-only primary sources. The technical report's model-architecture details, including the Qwen3.6-35B-A3B base and the layer removal, are LangChain's account and have not been independently verified.

## Sources

- [LangChain: raven-1: a model for evaluating agent trajectories](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories): fetched in full; Ankush Gola, Eugene Yurtsev and Nick Hollon, December 16, 2026; the announcement, pricing, availability, formats, evidence spans and the 700-thread trajectory-length chart
- [LangChain: How we built raven-1 to evaluate million-token agent trajectories](https://www.langchain.com/blog/how-we-built-raven-1-million-token-trajectories): fetched in full; Nick Hollon and Eugene Yurtsev, December 16, 2026; the architecture, training corpus, benchmark tables, evidence-match rate and serving economics
- [Dosa AI Tools: Today in AI, December 19, 2026](https://ai.dosa.dev/blog/today-in-ai-2026-12-19): digest item surfacing raven-1 with the pricing and accuracy claims; used as the index reference for this newsroom, not fetched for facts beyond the digest text

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 16, 2026 · Last updated: December 16, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).