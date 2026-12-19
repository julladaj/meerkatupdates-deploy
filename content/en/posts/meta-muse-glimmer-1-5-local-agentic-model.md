---
title: "Meta releases Muse Glimmer 1.5, a 30B open-weights model that Meta says handles agentic and coding work on a single consumer GPU"
date: 2026-12-18T21:00:00+07:00
lastmod: 2026-12-18T21:00:00+07:00
categories: ["AI"]
tags: ["Meta", "Muse Glimmer 1.5", "open weights", "local AI", "muse-inference", "Apache 2.0", "agentic models", "quantization"]
description: "Meta released Muse Glimmer 1.5 on December 18, 2026, a 30-billion-parameter dense multimodal language model under the Apache 2.0 license that the company says achieves best-in-class agentic and coding performance on a Mac or PC with a single consumer GPU. The weights are available on dev.meta.ai and Hugging Face in full precision plus INT4 and NVFP4 quantized variants, alongside muse-inference, an open-source inference engine Meta also released for running the model locally on Apple Silicon, NVIDIA and AMD hardware."
summary: "Muse Glimmer 1.5 is built on the same efficient architecture as Muse Glimmer 1.0 but fully retrained; Meta says it delivers performance previously only possible with hundreds of billions of parameters, reasons more efficiently with fewer tool calls, and runs faster on local hardware. The model card describes a dense causal transformer with a dedicated ~1.8B-parameter perception encoder (29.6B parameters total), natively multimodal input for images and video, 1M+ token context and a February 28, 2026 knowledge cutoff. Meta's own evaluation table puts it ahead of the compared models on every listed agent and coding benchmark, including 1,547 Elo on AA-Briefcase v1.1 versus 480 for Muse Glimmer 1.0 and 74.1 on DeepSWE v1.1 versus 4.4. The INT4 and NVFP4 checkpoints cut memory to roughly 22 GiB for weights plus a 1M-token KV cache, with what Meta measured as 2.0% and 1.3% average accuracy degradation, and DFlash-2 speculative-decoding drafters ship with all checkpoints. muse-inference starts a local OpenAI-compatible server that existing AI applications and coding agents can point at, with no API key needed."
images: ["images/meta-muse-glimmer-1-5-local-agentic-model-480.webp", "images/meta-muse-glimmer-1-5-local-agentic-model-800.webp", "images/meta-muse-glimmer-1-5-local-agentic-model-900.webp"]
image_credit:
  description: "News illustration from research.meta.ai: original image from the source article page"
  credit: "Original image: research.meta.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with research.meta.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://research.meta.ai/blog/muse-glimmer-1-5"
---

Meta released Muse Glimmer 1.5 on December 18, 2026, a 30-billion-parameter dense multimodal language model that the company says achieves best-in-class agentic and coding performance on a Mac or PC with a single consumer GPU. The weights are out under the Apache 2.0 license on dev.meta.ai and Hugging Face, in full precision and in two quantized variants, together with muse-inference, an open-source inference engine Meta also released for running the model locally.

## What Muse Glimmer 1.5 is

Muse Glimmer 1.5 uses the same efficient architecture as Muse Glimmer 1.0 but is fully retrained, and Meta says it delivers "performance previously only possible with hundreds of billions of parameters." The company describes it as the best locally deployable model of its size: it reasons more efficiently with fewer tool calls, runs faster on local hardware, and works with or without an internet connection because it runs on the user's own device.

The model card, published by Meta Superintelligence Labs on Hugging Face, describes a dense causal transformer with a dedicated perception encoder: 29.6B parameters in total, including a roughly 1.8B-parameter ViT-G/14 vision encoder, 52 layers, a repeating local-global attention pattern with a 2048-token sliding window, and a 1M+ token context length. It accepts text, image and video input and produces text. Its knowledge cutoff is February 28, 2026. Reasoning effort is controllable from low to xhigh, and the model carries over scaffold and harness compatibility from Muse Glimmer 1.0.

## The benchmarks, in Meta's own numbers

Meta's evaluation table, run at xhigh reasoning effort, puts Muse Glimmer 1.5 ahead of every model it compared on all eight listed agent and coding evaluations:

| Evaluation | Muse Glimmer 1.5 (xhigh) | Muse Glimmer 1.0 (high) | Qwen 3.8-27B (xhigh) | Qwen4-35B-A3B (xhigh) |
|---|---|---|---|---|
| AA-Briefcase v1.1 Elo | 1,547 | 480 | 1,391 | 1,485 |
| GDP.pdf-AA | 26.8 | 10.0 | 16.4 | 15.6 |
| AutomationBench-AA | 65.0 | 6.8 | 48.2 | 57.9 |
| Agents' Last Exam (ALE v1.1) | 39.7 | 13.2 | 24.8 | 28.9 |
| DeepSWE v1.1 | 74.1 | 4.4 | 49.1 | 63.0 |
| FrontierCode-AA 2.0 | 26.2 | 1.3 | 14.9 | 16.1 |
| Terminal-Bench-Science 0.1-AA | 18.1 | 0.0 | 0.5 | 5.2 |
| Terminal-Bench 4.1-AA | 34.9 | 0.5 | 5.6 | 21.2 |

The table also includes Inkling 2 Mini (xhigh), which scores 1,263 on AA-Briefcase and 48.2 on DeepSWE v1.1. Third-party coverage framed the result against Anthropic's smaller models: The New Stack called it "a Haiku-level coding model" that runs locally, and the AI;DR digest reported Meta touting it as competitive with Haiku 5.5. Those comparisons come from the outlets, not from Meta's post.

## Built to run locally

Meta released two quantized checkpoints trained through quantization-aware distillation. The INT4 variant targets Apple Silicon, pre-Blackwell NVIDIA GPUs, AMD and Intel GPUs and CPUs, and needs roughly 22.1 GiB for weights plus a 1M-token KV cache; the NVFP4 variant targets NVIDIA Blackwell and later GPUs, such as the RTX 50-series, at roughly 21.8 GiB. Meta measured average accuracy degradation across 16 benchmarks at 2.0% for INT4 and 1.3% for NVFP4. With 4-bit KV-cache quantization, Meta says 32 GB of RAM is enough for a million tokens of context, and 24 GiB GPUs fit either 512K context or 1M with the vision encoder offloaded to the CPU. DFlash-2 speculative-decoding drafters ship with all checkpoints to speed up generation.

Alongside the weights, Meta released muse-inference on GitHub under Apache 2.0, an open-source inference engine built on PyTorch, ExecuTorch and Helion. It downloads the recommended export for the user's platform, starts a local HTTP server with an OpenAI-compatible API (supporting reasoning effort, tool calls and image input), and starts and stops with the coding agent or chat UI the user launches. It supports Apple Silicon on macOS 26.2 or later, Linux with NVIDIA GPUs on a CUDA 13.2-capable driver, and Linux with AMD GPUs on the ROCm 10.0 runtime, with Python 3.11 or later. The model is also supported across runtimes including llama.cpp and ExecuTorch, can be served at scale with vLLM and SGLang, and can be fine-tuned with TorchTitan.

## Safety and openness

Meta says Muse Glimmer 1.5 was post-trained to meet a strong safety bar and was evaluated in line with the Meta Superintelligence Scaling Framework, covering the most severe risks, and met the thresholds the framework requires for release; detailed results are in the model card. The model card also carries the standard open-weights caveat: because the weights are openly available, safeguards built into the model, including its refusal behavior, can be weakened or removed through fine-tuning or other modifications, and evaluation results for the released version should not be assumed to apply to modified models.

## Caveats

- Every benchmark figure and the "best-in-class" and "best locally deployable model of its size" claims are Meta's own, against a comparison set Meta selected; this library has not independently verified them.
- The "Haiku-level" and "competitive with Haiku 5.5" comparisons come from The New Stack and AI;DR, not from Meta's announcement.
- The front-matter date uses the earliest coverage time with a timestamp that was checked (All About Muse, December 18, 14:00 UTC); Meta's own blog post is dated December 18 without a time, The New Stack published at 21:00 UTC and Meta's X post at 21:16 UTC.
- Muse Glimmer 1.5 is a different product from Meta's Muse Realtime Voice, which this library already covers, and from the earlier Muse Glimmer 1.0.

## Sources

- [Meta research blog: Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models](https://research.meta.ai/blog/muse-glimmer-1-5): fetched in full via the search index; December 18, 2026; primary (Meta's own announcement, benchmarks, quantization details, safety statement)
- [Hugging Face model card: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B): fetched in full via the search index; architecture, parameters, context, knowledge cutoff, quantization schemes, open-weights caveat
- [dev.meta.ai: Muse Glimmer 1.5 model page](https://dev.meta.ai/models/muse-glimmer): fetched in full via the search index; availability, always-on agents framing
- [dev.meta.ai docs: Run Muse Glimmer locally with Muse Inference](https://dev.meta.ai/docs/muse-glimmer/muse-inference): fetched in full via the search index; muse-inference commands, supported platforms, OpenAI-compatible server
- [The New Stack: Meta's Muse Glimmer 1.5 lets you run a Haiku-level coding model locally on your Mac](https://thenewstack.io/meta-muse-glimmer-1-5-local/): December 18, 2026, 21:00 UTC; via index; the local-launch framing
- [superobserver: Meta releases Muse Glimmer 1.5, a 30B Apache 2.0 local agentic model](https://superobserver.ai/story/meta-muse-glimmer-1-5-30b-open-weight-local-agentic-model/): December 18, 2026, 21:16 UTC; via index; the AI at Meta X post (December 18, 4:16 PM ET)
- [All About Muse: Muse Glimmer 1.5: Specs, Benchmarks and How to Run It Locally](https://allaboutmuse.com/news/muse-glimmer-1-5/): December 18, 2026, 14:00 UTC; via index; muse-inference summary
- [AI at Meta on X](https://x.com/AIatMeta): X blocks direct fetch; the release post is quoted verbatim via superobserver and the nitter mirror checked this run

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).