---
title: "OpenAI says its models wrote and tuned inference kernels for Etched's chip from documentation alone, reaching 97% of the hardware's performance ceiling in 28 hours"
date: 2026-12-18T07:00:00+07:00
lastmod: 2026-12-18T07:00:00+07:00
categories: ["AI"]
tags: ["OpenAI", "Etched", "Sohu", "Kimi K3", "Moonshot AI", "DeepSeek", "inference", "kernels", "roofline", "MLA"]
description: "OpenAI published on December 18, 2026 that, working with chip startup Etched, its models created a numerically accurate Kimi-K3 Gated MLA kernel for Etched's accelerator from documentation alone and optimized it to 97% of roofline in 28 hours. Starting from implementations already optimized by expert kernel engineers and AI agents, the models lifted Kimi-K3-2.8T prefill throughput per chip by 14.2% in 30 hours and DeepSeek-V3.1 decode speed by 27%, 49% and 116% at concurrencies 1, 16 and 256. Etched's architecture and programming environment were not in the models' training data; all figures are OpenAI's own."
summary: "OpenAI published a post on December 18, 2026 titled \"From better models to faster inference with Etched\" describing a collaboration with the chip startup Etched in which its models automatically developed and optimized inference software for an architecture that was absent from their training data, in a matter of hours. Given documentation for Etched's programming model and architecture, the models created a numerically accurate Kimi-K3 Gated MLA kernel and optimized it to 97% of roofline in 28 hours, with outputs above 0.999 cosine similarity against the reference. Roofline estimates the performance ceiling for a workload given the hardware's compute and memory-bandwidth limits. Separately, starting from a Kimi-K3 implementation already optimized by both expert kernel engineers and AI agents, the models increased prefill throughput per chip by 14.2% in 30 hours on Kimi-K3-2.8T, with nearly identical outputs. On DeepSeek-V3.1 671B the models improved decode performance across concurrencies C=1 (27%), C=16 (49%) and C=256 (116%), with KL divergences of 0.015 or less each, and on the Kimi KDA Decode kernel at concurrency 8 they beat the engineer-optimized baseline by 21.25%. OpenAI frames the results as evidence that its models can generalize across heterogeneous compute platforms, an \"important new skill\", and says the collaboration with Etched continues as Etched scales its first-gen system into mass production."
images: ["images/openai-etched-inference-kernels-480.webp", "images/openai-etched-inference-kernels-800.webp", "images/openai-etched-inference-kernels-900.webp"]
image_credit:
  description: "News illustration from openai.com: original image from the source article page"
  credit: "Original image: OpenAI (article-page illustration on openai.com); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with OpenAI"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://openai.com/index/faster-inference-with-etched"
---

OpenAI published a post on December 18, 2026 titled "From better models to faster inference with Etched" describing a collaboration with the chip startup Etched in which its models automatically developed and optimized inference software for a hardware architecture that was absent from their training data, in a matter of hours. Developing and optimizing kernels for new silicon has traditionally required a deep understanding of the target hardware and painstaking kernel engineering, the post says; the collaboration is meant to demonstrate how far its models can accelerate that process.

## Reaching near-roofline from scratch

Given documentation for Etched's programming model and architecture, the models created a numerically accurate Kimi-K3 Gated MLA kernel and optimized it to 97% of roofline in 28 hours, according to the post. Roofline estimates the performance ceiling for a workload given the hardware's compute and memory-bandwidth limits. The optimized kernel scored above 0.999 on cosine similarity against the reference, which OpenAI presents as evidence of numerical accuracy rather than just speed.

OpenAI says this demonstrates how its models can accelerate development on new hardware, achieving in hours and days what historically has taken teams weeks and months. Kimi-K3 is Moonshot AI's open model; the kernel work targets the attention mechanism inside it, and the post's figures cover both building the kernel from scratch and tuning existing implementations.

## Optimizing implementations engineers already tuned

Etched's architecture and programming environment were not included in the models' training data, the post states. Starting from a Kimi-K3 implementation already optimized by both expert kernel engineers and AI agents, the models increased prefill throughput per chip by 14.2% in 30 hours on Kimi-K3-2.8T, with outputs that scored above 0.999 on cosine similarity against the original. Strong prefill performance matters for modern inference workloads, which process increasingly long context lengths and prompt sizes, the post notes.

For the decode phase, where a model generates an output to return to the user, the models improved performance on DeepSeek-V3.1 671B across concurrencies: 27% at C=1, 49% at C=16 and 116% at C=256, with KL divergences of 0.015 or less at each level. The approach also generalized to other classes of kernels within the model: on the Kimi KDA Decode kernel at concurrency 8, the models beat the engineer-optimized baseline by 21.25%. OpenAI says the results show the models applying optimization techniques to hardware outside their training data, using measured feedback to discover which changes work, and that generalization across heterogeneous compute platforms is becoming an important new skill.

The post closes with OpenAI saying it is excited to continue collaborating with Etched to unlock the best possible performance on Etched's first-gen system as the company scales into mass production. Secondary coverage names the first-gen system as Sohu, Etched's transformer-focused accelerator chip, though the post itself does not use the chip name.

## Caveats

All performance figures are OpenAI's own claims in the post and were not independently verified for this article. The 97% figure is relative to a roofline estimate for the hardware; OpenAI's own feed description calls it "its estimated performance ceiling". The post does not say which OpenAI model or models performed the kernel work. The 14.2% prefill gain is measured against an implementation that expert kernel engineers and AI agents had already optimized, not against a from-scratch baseline; the from-scratch result is the 97%-of-roofline kernel built from documentation. The Sohu chip name comes from secondary coverage, not the post. On timing: the page carries the date December 18, 2026 with no publish time, OpenAI's news RSS gives a pubDate of Fri, 18 Dec 2026 00:00:00 GMT, which the front matter uses per the feed-pubDate rule, and cellcog reports the post went up at 22:30 UTC on December 18 (cellcog was not fetched; its claim is via the search index).

## Sources

- [OpenAI: From better models to faster inference with Etched](https://openai.com/index/faster-inference-with-etched): primary; fetched in full; December 18, 2026; OpenAI's news RSS gives pubDate Fri, 18 Dec 2026 00:00:00 GMT, the timestamp used for the front matter; the full text used for this article
- [cellcog: OpenAI's Models Wrote a Kernel for Etched's New Chip](https://cellcog.ai/blog/openai-etched-kernel): reports the post went up at 22:30 UTC on December 18, 2026; via the search index, not fetched
- [MLQ: OpenAI models tune Etched chip kernels to 97% of roofline in 28 hours](https://mlq.ai/news/openai-models-tune-etched-chip-kernels-to-97-of-roofline-in-28-hours): via the search index, not fetched
- [Alpha Signal: OpenAI Agents Hit 97% of Roofline in 28 Hours](https://alphasignal.ai/news/openai-agents-write-etched-s-sohu-chip-to-97-peak-speed-in-28-hours): names the Sohu chip; via the search index, not fetched
- [Interesting Engineering: OpenAI models write software for unfamiliar chips, hit 97% of peak speed in 28 hours](https://interestingengineering.com/ai-robotics/openai-models-etched-chips-97-percent-roofline-28-hours): via the search index, not fetched
- [emergent.sh: OpenAI Models Optimize Etched Inference Kernels in Hours](https://emergent.sh/news/openai-models-optimize-etched-inference-kernels-hours): carries the 14.2% prefill and 0.999 cosine figures; via the search index, not fetched
- [AI Weekly alert](https://aiweekly.co/alerts/openai-says-its-models-wrote-an-etched-kimi-k3-kernel-to-97-of-roofline-in-28): via the search index, not fetched
- [Sulat: OpenAI's models wrote a Kimi K3 kernel for Etched's chip](https://news.sulat.com/2026/12/19/openai-etched-kernels): December 19, 2026; via the search index, not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).