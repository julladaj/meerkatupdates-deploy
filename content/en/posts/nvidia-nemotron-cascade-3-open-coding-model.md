---
title: "NVIDIA releases Nemotron-Labs Cascade-3, an open 30B mixture-of-experts model with 3B active parameters built for agentic coding"
date: 2026-12-18T15:00:00+07:00
lastmod: 2026-12-18T15:00:00+07:00
categories: ["AI"]
tags: ["Nvidia", "Nemotron", "Cascade-3", "open weights", "mixture-of-experts", "agentic coding", "OpenMDW", "Mamba", "Hugging Face"]
description: "NVIDIA released Nemotron-Labs Cascade-3 on December 18, 2026, an open 30B mixture-of-experts model that activates about 3B parameters per token and targets agentic coding. The model card on Hugging Face says it was post-trained from NVIDIA-Nemotron-3-Nano-30B-A3B-Base over nearly 1M environments and tasks across software engineering, terminal use, front-end coding, cybersecurity and 3D creation, with a 1,048,576-token context and weights under the OpenMDW License Agreement v1.1. NVIDIA's own table puts it at 75.7 on SWE Verified and 85.3 on Terminal Bench 2.1; the scores are NVIDIA's."
summary: "NVIDIA released Nemotron-Labs Cascade-3 on December 18, 2026, described on its Hugging Face model card as an open 30B mixture-of-experts model with 3B activated parameters that delivers best-in-class agentic coding capabilities, a claim the card itself makes. To get there NVIDIA says it massively scaled environments and data for agentic coding, building nearly 1M environments and tasks across software engineering, terminal use, front-end coding, cybersecurity and 3D creation. Cascade-3 builds on the earlier Nemotron-Cascade and Cascade-2 work and is trained with Cascade RL and multi-domain on-policy distillation; it is post-trained from NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, the same base model as Nemotron-Cascade 2, and is released under the OpenMDW License Agreement version 1.1. The card lists 31,577,937,344 total parameters across 52 layers (23 Mamba, 23 MoE and 6 attention), a hidden size of 2,688, 128 routed experts with 6 selected per token, 1 shared expert, and a context limit of 1,048,576 tokens. NVIDIA's own benchmark table puts Cascade-3 at 75.7 on SWE Verified, 73.1 on SWE Multilingual, 59.4 on SWE Pro V1, 95.3 on SWE Pro V2, 55.4 on DeepSWE v1.1, 85.3 on Terminal Bench 2.1, 55.6 on NL2Repo and 74.5 on CyberGym, comparing against Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B and Qwen4 35B-A3B. The model supports mini-swe-agent, Claude Code, OpenCode and OpenHands for agentic coding, has a thinking mode by default, and runs on vLLM 0.25.1 or newer with an OpenAI-compatible endpoint; NVIDIA lists test hardware from 1 to 8 H100 or H200 GPUs and GB200."
images: ["images/nvidia-nemotron-cascade-3-open-coding-model-480.webp", "images/nvidia-nemotron-cascade-3-open-coding-model-800.webp", "images/nvidia-nemotron-cascade-3-open-coding-model-900.webp"]
image_credit:
  description: "News illustration from huggingface.co: original image from the source article page"
  credit: "Original image: Hugging Face (social thumbnail on the model page at huggingface.co); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with Hugging Face"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source page's original illustration; image content unaltered"
  source: "https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B"
---

NVIDIA released Nemotron-Labs Cascade-3 on December 18, 2026, an open 30B mixture-of-experts model with 3B activated parameters that targets agentic coding, according to its research blog post and the model card NVIDIA published on Hugging Face. The card describes the model as delivering best-in-class agentic coding capabilities, a claim NVIDIA makes about its own model.

## What it is

NVIDIA says it reached that positioning by massively scaling environments and data for agentic coding, building nearly 1M environments and tasks across software engineering, terminal use, front-end coding, cybersecurity and 3D creation. Cascade-3 builds on the earlier Nemotron-Cascade and Cascade-2 work and is trained with Cascade RL and multi-domain on-policy distillation, known as MOPD. It is post-trained from NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, the same base model as Nemotron-Cascade 2, and is released under the OpenMDW License Agreement, version 1.1.

The card lists 31,577,937,344 total parameters, about 30B, across 52 layers built from 23 Mamba layers, 23 MoE layers and 6 attention layers, with a hidden size of 2,688, 128 routed experts and 6 selected per token, 1 shared expert, 32 attention heads against 2 KV heads, a vocabulary of 131,072 and a configured context limit of 1,048,576 tokens.

## NVIDIA's own numbers

In NVIDIA's benchmark table, Cascade-3 scores 75.7 on SWE Verified, 73.1 on SWE Multilingual, 59.4 on SWE Pro V1, 95.3 on SWE Pro V2 and 79.2 on SWE Pro V2 Hard, 55.4 on DeepSWE v1.1, 85.3 on Terminal Bench 2.1, 19.1 on Terminal Bench 4.0 and 18.5 on Terminal Bench 4.1, 55.6 on NL2Repo, 74.5 on CyberGym, 70.5 on BrowseComp, 72.9 on Tau3, 93.8 on AIME26, 84.2 on LiveCodeBench v6, 84.8 on GPQA-Diamond and 15.4 on HLE without tools. The table compares Cascade-3 against Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B (loop) and Qwen4 35B-A3B; a dash in the table means a score is unavailable or omitted from the other model's official report.

For agentic coding, Cascade-3 supports mini-swe-agent, Claude Code, OpenCode and OpenHands. The card's evaluation setup uses mini-swe-agent 2.1.0 with temperature 1.0 and top_p 0.95 for SWE evaluations, and mini-swe-agent 2.4.6 with Claude Code 2.1.332 for terminal evaluations.

## Running it

The model ships with a ChatML chat template and two modes: thinking mode, the template default, and instruct mode, which opens the assistant turn with an empty reasoning block. Reasoning and the final answer are separated by a closing think tag, and multi-turn conversations retain prior reasoning by default. NVIDIA's quick start serves the model with vLLM 0.25.1 or newer behind an OpenAI-compatible endpoint on a single GPU, with a nano_v3 reasoning parser plugin, and lists test hardware from 1 to 8 H100 or H200 GPUs and GB200 systems. The Hugging Face page counted 1,392 downloads in the month before it was fetched for this article, plus 12 fine-tunes and 9 quantizations in the model tree.

## Caveats

Every benchmark figure and the best-in-class claim are NVIDIA's own, from its model card and blog, and were not independently verified for this article; the comparison set and the readings of the other vendors' models are NVIDIA's choices, and some comparison cells are missing. OpenMDW License Agreement v1.1 is an open license but not one of the familiar Apache or MIT texts, as aifrontierpost notes. On timing: the NVIDIA blog carries a date-only marker (2026-12-18T00:00:00-08:00, midnight US Pacific), which the front matter converts to 2026-12-18T15:00:00+07:00 per the original-post rule; the Hugging Face card was live by the time the HuggingPapers account posted at 02:04 UTC on December 19, 2026 (decoded from the post ID; X blocks direct fetch); MLQ's "Thursday, Dec. 18" weekday label is wrong, December 18, 2026 was a Friday; and ai24updates timestamps the announcement at December 19, 07:24 CET (via the search index, not fetched).

## Sources

- [NVIDIA Research: Nemotron-Labs Cascade-3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/): primary; fetched; December 18, 2026; the page time element gives 2026-12-18T00:00:00-08:00, the timestamp used for the front matter
- [Hugging Face: nvidia/Nemotron-Labs-Cascade-3-30B-A3B model card](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B): primary; fetched in full; architecture table, benchmark table, evaluation setup, quick start, license and model tree
- [MLQ: Nvidia releases open Nemotron Cascade-3, a 3B-active coding agent model](https://mlq.ai/news/nvidia-releases-open-nemotron-cascade-3-a-3b-active-coding-agent-model): via the search index, not fetched; its "Thursday, Dec. 18" weekday label is wrong (December 18, 2026 was a Friday)
- [AI Frontier Post: Nvidia's Cascade-3 is a 30B open coder that activates 3B](https://aifrontierpost.com/articles/nvidia-nemotron-cascade-3-30b-open-agentic-coding-dec18): via the search index, not fetched; notes the OpenMDW license is not Apache or MIT
- [vramglass: NVIDIA releases Nemotron-Labs-Cascade-3-30B-A3B on Hugging Face](https://vramglass.com/news/966-nvidia-releases-nemotron-labs-cascade-3-30b-a3b): via the search index, not fetched
- [kblip: NVIDIA releases Nemotron-Labs-Cascade-3-30B-A3B](https://kblip.com/releases/nvidia-releases-nemotron-labs-cascade-3-30b-a3b-an-open-30b-1SYoMve): via the search index, not fetched
- [HuggingPapers on X](https://x.com/HuggingPapers/status/2134107485401235845): post ID decoded to 2026-12-19T02:04:08Z; X blocks direct fetch
- [ai24updates: NVIDIA Nemotron-Labs Cascade-3 event entry](https://ai24updates.com/events/nvidia-nemotron-labs-cascade-3-30b-a3b-2026-12-18): via the search index, not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).