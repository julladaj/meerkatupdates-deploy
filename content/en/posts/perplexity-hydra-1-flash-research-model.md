---
title: "Perplexity has released Hydra 1 Flash, an open-weight research model that works in parallel agent teams and ranks first among open-weight models on a legal research benchmark"
date: 2026-12-18T15:00:00+07:00
lastmod: 2026-12-18T15:00:00+07:00
images: ["images/perplexity-hydra-1-flash-research-model-480.webp", "images/perplexity-hydra-1-flash-research-model-800.webp", "images/perplexity-hydra-1-flash-research-model-900.webp"]
image_credit:
  description: "News illustration from huggingface.co: original image from the source article page"
  credit: "Original image: huggingface.co (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with huggingface.co"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://huggingface.co/perplexity-ai/hydra-1-flash"
categories: ["AI"]
tags: ["Perplexity", "Hydra 1 Flash", "open weight", "reinforcement learning", "multi-agent", "research model"]
description: "Perplexity has released Hydra 1 Flash, a 321-billion-parameter open-weight research model trained with asynchronous multi-agent reinforcement learning; under the MIT license it ranks first among open-weight models on Vals AI's Legal Research Bench v2 and, per Perplexity, matches Claude Opus 5.5 on its WANDR benchmark at a fraction of the cost."
summary: "The model is post-trained from Z.ai's GLM-5.3-Flash base with pure reinforcement learning and can run as a single agent or as a team of peers sharing the same weights; Perplexity reports it scales cleanly with training compute, reasoning effort and team size."
---

Perplexity has released Hydra 1 Flash, a 321-billion-parameter open-weight model designed to carry out web research either on its own or as part of a team of agents. The model weights are published on Hugging Face under the MIT license, alongside a standalone Rust harness and a technical report. Perplexity announced the release on December 16, 2026.

Hydra 1 Flash is a mixture-of-experts model: of its 321 billion parameters, 8 of 288 experts are active for each token of text it processes. Perplexity built it by post-training Z.ai's GLM-5.3-Flash base model with large-scale asynchronous reinforcement learning rather than training it from scratch. According to the model card, the training used about 212 billion tokens across 12,000 sandboxed test environments on 1,000 NVIDIA GB300 GPUs, over roughly five days.

## Agents that share weights and coordinate

The distinguishing feature of Hydra is how it scales. Each agent, which Perplexity calls a peer, runs the same policy weights, writes and executes short programs in a JavaScript sandbox to search the web and filter pages, and coordinates with the other peers over a shared message board. One peer, Peer 0, divides the work and submits the final answer. Notably, Perplexity did not supervise the agents' messages to each other during training, so the coordination behavior emerged on its own. The model was trained in teams of up to four agents yet keeps improving with eight and sixteen, and the lead agent shifts from doing an equal share of the work to delegating and coordinating as the team grows.

## Results

On Perplexity's own WANDR benchmark for wide and deep research, a single Hydra agent at high reasoning effort scores 65.5%, and a team of four agents raises the score to 80.6% while cutting modeled latency from 97 to 69.3 minutes. Perplexity says the setup generalizes to larger teams without specific training. On the same benchmark at high effort, Perplexity reports a single Hydra agent matches Claude Opus 5.5 at under a fifth of the cost, and that a team of four outperforms GPT-6.2 Sol at lower cost.

Independent evaluations by Vals AI, run under external harnesses and retrieval tools, found Hydra to be the number one open-weight model on Legal Research Bench v2 as of December 16, 2026. It scored 55.77% at $0.09 per task, versus 47.60% at $0.23 for its GLM-5.3-Flash base, and reached the public cost-accuracy Pareto frontier. On Finance Agent v2.1, Hydra improved from 60.59% to 63.52%.

## Availability

The weights are available on Hugging Face in merged FP8-GPTQ quantized format under the MIT license. The separate Hydra harness and command-line tool are written in Rust and released under Apache 2.0. For hosted use, the harness provides JavaScript Code Mode, a shared message board and OpenAI-compatible inference; the weights can also be served locally with an inference engine such as vLLM or SGLang. Because the model is large, self-hosting requires substantial hardware.

## Caveats

The WANDR benchmark is Perplexity's own, and the headline comparisons, including matching Claude Opus 5.5, are the company's reported figures. The Vals AI evaluations are independent but were run by a third party under its own harnesses. Hydra is post-trained from another company's base model, Z.ai's GLM-5.3-Flash, so part of its underlying capability derives from that base. The benchmark and cost claims were not independently reproduced for this article.

## Sources

- [Perplexity Hydra 1 Flash model card (Hugging Face)](https://huggingface.co/perplexity-ai/hydra-1-flash): the primary source, fetched in full, including the model and training summary, the WANDR and Vals AI evaluation results and the quickstart
- [Perplexity on X: Hydra 1 Flash announcement](https://x.com/perplexity_ai/status/2133248476440117552): the December 16, 2026 announcement and follow-up posts on training scale and results; verified via the search index
- [Hydra technical report: Scaling Multi-Agent Reinforcement Learning for Research](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf): the technical report linked from the model card
- [Hydra harness and CLI (GitHub)](https://github.com/perplexityai/hydra): the standalone Rust harness linked from the model card
- [Vals AI Legal Research Bench](https://www.vals.ai/benchmarks/legal_research): the independent benchmark referenced in the model card; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).