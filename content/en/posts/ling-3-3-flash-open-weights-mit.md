---
title: "Ant Group's inclusionAI open-sources Ling-3.3-flash, a 560B-parameter multimodal mixture-of-experts model under the MIT license with a 1M-token context window"
date: 2026-12-26T02:44:32+07:00
lastmod: 2026-12-26T02:44:32+07:00
draft: false
categories: ["AI"]
tags: ["Ling-3.3-flash", "inclusionAI", "Ant Group", "open weights", "MIT license", "mixture of experts", "multimodal", "1M context", "Hugging Face", "ModelScope", "SGLang", "vLLM", "DSpark", "AI models"]
description: "Ant Group's inclusionAI team has open-sourced Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token, a 1M-token context window accepting text, image and video input, and downloadable weights under the MIT license on Hugging Face and ModelScope, announced through the team's official X account on December 25, 2026 at 19:44 UTC with an API promised for later."
summary: "Ling-3.3-flash scores 41 on the Artificial Analysis Intelligence Index v5.1.1, up 11 points from the 30 scored by its Ling-3.2-flash predecessor at the same parameter scale, and the vendor's model card reports gains on scientific reasoning (Terminal-Bench-Science 0.1 from 19.1 to 39.0 percent), document understanding (GDP.pdf from 24.8 to 38.0 percent of tasks with every requirement met) and a 40 percent cut in the AA-Omniscience hallucination rate; the architecture is a hybrid-linear MoE with 72 layers, 512 routed experts and 8 active experts, and day-zero serving recipes ship for SGLang with a DSpark speculative-decoding draft model and for vLLM; the weights are public under MIT but no hosted endpoint exists yet and the API is only a promise."
images: ["images/ling-3-3-flash-open-weights-mit-480.webp", "images/ling-3-3-flash-open-weights-mit-800.webp", "images/ling-3-3-flash-open-weights-mit-900.webp"]
image_credit:
  description: "News illustration from huggingface.co: original image from the source article page"
  credit: "Original image: huggingface.co (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with huggingface.co"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://huggingface.co/inclusionAI/Ling-3.3-flash"
---

Ant Group's inclusionAI team has open-sourced Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token, a 1M-token context window that accepts text, image and video input, and downloadable weights under the MIT license on Hugging Face and ModelScope. The team announced the release through its official X account on December 25, 2026 at 19:44 UTC, a day after the weights first appeared on Hugging Face, and its press release distributed the same day headlines agentic gains and up to 2.75x serving throughput at the same model scale; an API is promised for later but is not live.

## What the model is

Ling-3.3-flash is inclusionAI's follow-up to Ling-3.2-flash, kept at the same parameter scale: 560B total parameters with 25B activated per token in a mixture-of-experts design, a 1M-token context window and native text, image and video input. The Hugging Face model card describes the architecture as a hybrid-linear MoE with 72 transformer layers, an attention stack of 63 KDA and 9 CSA layers in a 7:1 mix, 4 dense layers, 512 routed experts plus 1 shared expert with 8 activated per token, 32 indexer heads with a 4x compression ratio and top-k 2048, a 157,184-token vocabulary and a 4096 hidden size; the card's file listing reports the model size as 564B parameters in BF16, F8_E4M3 and F32 tensors, and the downloadable weights include FP8. The official announcement post pitches the model with demos that build 3D games, recreate the Forbidden City and analyze PDFs, and notes that it solves harder science problems and completes multi-step tasks more reliably than Ling-3.2-flash, with fewer missed prompt requirements on complex PDFs.

## The numbers the vendor reports

The model card scores Ling-3.3-flash at 41 on the Artificial Analysis Intelligence Index v5.1.1, up 11 points from the 30 its predecessor scored at the same scale. Against Ling-3.2-flash it reports Terminal-Bench-Science 0.1 rising from 19.1 to 39.0 percent, HLE Diamond from 18.5 to 37.1, AutomationBench-AA from 64.4 to 78.7, GDP.pdf tasks with every requirement met rising from 24.8 to 38.0 percent, and an AA-Omniscience hallucination rate cut by 40 percent from 34.7 to 20.8 while accuracy rises from 31.8 to 34.0. The benchmark table attached to the announcement post compares the model against MiniMax-M4, Kimi K3.1 Pro, Qwen4-Max, DeepSeek-V4.1-Flash-1214, GLM-5.4, GPT 6.2 Sol, Claude Opus 5.5 and Gemini 4 Neon across coding, agentic, STEM, vision-language and document tasks; the card marks FrontierCode-AA 2.0 as evaluated by Artificial Analysis, and carriers report that score as 23.9. All of these figures are the vendor's own self-reported results, with no independent evaluation available at staging time.

## Serving it yourself

Day-zero serving support is part of the release. The model card ships a quickstart for SGLang, with a dedicated Docker image (lmsysorg/sglang:ling-3.3-flash), a launch matrix covering 4x GB300, 8x B200 and 8x H200 configurations, HiCache and prefill-decode disaggregation, and an optional DSpark speculative-decoding path using a separate draft model (inclusionAI/Ling-3.3-flash-dspark). A vLLM recipe follows the same shape, with the ling3 reasoning and tool-call parsers, expert parallelism and 8x 141GB-class GPUs for the native 1M context, or 4-GPU Blackwell nodes at tensor-parallel 4. Thinking is enabled by default through the chat template and can be switched off per request, with recommended sampling at temperature 1.0, top_p 0.95 and top_k 20. The press release, as relayed by carriers, claims up to 2.75x throughput on 128K-256K token sequences and 51.9 to 63.6 percent gains on 20K-128K token sequences on 8x H20-3E GPUs with DSpark, and a first-token latency cut from 25.11 to 12.34 seconds on a 32-image workload; those throughput figures are vendor-reported and not independently replicated. One carrier analysis adds a practical caveat: the model is verbose, generating around 195,000 output tokens per task in their measurements.

## Availability and license

The weights are public under the MIT license: the Hugging Face repository was created on December 24, 2026 with the weight shards uploaded over December 24-25 and the model card finalized on December 25, according to carrier reports of the repository history, and ModelScope carries the same weights. There is no hosted endpoint, the Hugging Face page states the model is not deployed, and the official post says only that an API is coming soon; the release arrived as weights and a model card first, with the official blog, English docs and pricing pages still describing Ling-3.2-flash when carriers checked. The card links a public training-content summary PDF in the inclusionAI AI-Transparency repository, dated December 25 for the European Union AI Act transparency requirement, while the training data and training code remain private. At fetch time the model had 1,283 downloads in the last month and 288 likes, with 20 quantizations already listed in its model tree.

## Caveats

The primaries are the vendor's own model card and the official X announcement, so every performance figure is self-reported except FrontierCode-AA 2.0, which the card marks as evaluated by Artificial Analysis, and no independent evaluation was available at staging time. The X announcement is not directly fetchable from this newsroom; its text and timestamp come from carrier mirrors and from decoding the snowflake of the post ID (2026-12-25T19:44:32 UTC, the front-matter timestamp). The Business Wire press release of December 25, 2026 returned HTTP 403 to direct fetches, so its existence and headline are corroborated by multiple carrier reports and its throughput figures ride on those carriers, labeled as such. The repository timeline (December 24 creation, December 25 card finalization) comes from carrier reports of the Hugging Face commit history rather than a fetched API. There is no technical report or training description beyond the training-content summary, the training data and code are not public, and the parameter count appears as both 560B (card text) and 564B (file listing). The API is a forward-looking promise, not an available feature, and the vendor's verbosity and multi-GPU serving requirements are part of the picture carriers report.

## Sources

- [Hugging Face model card: inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash): fetched in full; primary technical source, inclusionAI, model card finalized December 25, 2026, including the architecture table, benchmark scores, SGLang and vLLM quickstarts, MIT license and training-content summary link
- [Official announcement post by Ant Ling on X](https://x.com/AntLingAGI/status/2136548667024883920): December 25, 2026 19:44:32 UTC (snowflake-decoded from the post ID); text read via carrier mirrors; announces the open-source release, the 560B/25B/1M specification, the demo list and the API promise
- [Business Wire press release: Ant Group Open-Sources Ling-3.3-flash](https://www.businesswire.com/news/home/20261225944009/en/Ant-Group-Open-Sources-Ling-3.3-flash-with-Major-Agentic-Gains-and-Up-to-2.75x-Throughput-at-the-Same-Model-Scale): December 25, 2026; HTTP 403 to direct fetch, existence and headline corroborated by carrier reports; throughput figures taken from carriers that quote it
- [Neural Brew: Ling-3.3-flash MIT open-weight MoE coverage](https://neuralbrew.ai/en/articles/2026/12/ant-group-ling-3-3-flash-mit-560b-verbosity-throughput): December 26, 2026; carrier report quoting the Business Wire release, the Artificial Analysis index position and the verbosity caveat
- [CloudNavi: Ling-3.3-flash release timeline](https://cldnavi.com/en/blog/ling-3-3-flash-2026): December 26, 2026; carrier report of the repository timeline (December 24 creation, December 25 card finalization, SGLang image and vLLM merge) and the quiet-release framing

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 26, 2026 · Last updated: December 26, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).