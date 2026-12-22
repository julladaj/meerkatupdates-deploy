---
title: "Moonshot AI releases Kimi K3.2 Flash, a 1M-context small model for everyday work"
date: 2026-12-22T09:10:43+07:00
lastmod: 2026-12-22T09:10:43+07:00
draft: false
categories: ["AI"]
tags: ["Kimi", "K3.2 Flash", "Moonshot AI", "Kimi K3.1 Pro", "open weights", "1M context", "multimodal", "Huawei Ascend", "agentic coding", "browser use", "AI models"]
description: "Moonshot AI has released Kimi K3.2 Flash, the first Flash model in its Kimi family, a smaller and cheaper model with a 1M-token context window and native image and video input, rolling out today across the Kimi products with API access and open weights promised in the coming weeks."
summary: "Kimi K3.2 Flash is priced at $0.30 per million input tokens and $1.20 per million output tokens, with cached input at $0.006, and the post says it has been adapted to Huawei Ascend 950DT and T-Head Zhenwu M890 chips. Moonshot is candid about the gaps: K3.1 Pro is still stronger on demanding tasks, and the post lists over-explaining, overthinking at Max effort and scope overreach as known limitations."
images: ["images/kimi-k3-2-flash-everyday-work-480.webp", "images/kimi-k3-2-flash-everyday-work-800.webp", "images/kimi-k3-2-flash-everyday-work-900.webp"]
image_credit:
  description: "News illustration from kimi.ai: original image from the source announcement page"
  credit: "Original image: Kimi K3.2 Flash announcement og:image (kimi.ai); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with Moonshot AI"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source announcement's original image; image content unaltered"
  source: "https://www.kimi.ai/blog/kimi-k3-2-flash"
---

Moonshot AI has released Kimi K3.2 Flash, the first "Flash" model in its Kimi family, a smaller and cheaper model built for speed and cost efficiency in everyday work, announced on its blog on December 22, 2026. The model carries a 1M-token context window and native image and video input, and it is rolling out today across the Kimi products, with API access and open model weights promised in the coming weeks.

## What the model is

Kimi K3.2 Flash is Moonshot's first attempt at a smaller model focused on speed and cost efficiency, the post says, answering requests for a faster and more affordable option since the release of Kimi K3. The model has a 1M context window and native support for image and video inputs, and Moonshot says it delivers strong performance across coding, reasoning and agentic tasks. The post is candid about where it sits in the family: within the Kimi line, K3.1 Pro is still stronger on more demanding tasks, and a performance gap remains between K3.2 Flash and other frontier models. Moonshot's benchmark chart compares K3.2 Flash against DeepSeek-V4.1-Flash-1214, MiniMax M4, GPT 6.2 Sol and Claude Opus 5.5 across coding, agentic, reasoning, knowledge and multimodal tasks; the post presents the results as a chart rather than numbers in text. The small-model race is on: four days earlier Mistral previewed [Mistral 5 Nano and Flash](https://www.meerkatupdates.com/en/posts/mistral-5-nano-flash-open-weights/), open-weight models built with Nvidia that challenge China's open frontier, and Moonshot's Flash now answers with its own open-weights promise.

## Tuned for Chinese chips

The post says K3.2 Flash has been adapted and optimized on a variety of chips, including the Huawei Ascend 950DT and the T-Head Zhenwu M890, to fully leverage their compute capacity and generate tokens efficiently without any loss in model quality. The chip names matter in the current context of export restrictions on the most advanced AI hardware, and the post makes no further claims about them.

## The price

Through the Kimi API, Moonshot lists K3.2 Flash at $0.30 per million input tokens and $1.20 per million output tokens. Cached input costs $0.006 per million tokens, which the post describes as 98% less than uncached input; 5-minute cache writes cost $0.30 per million tokens and 1-hour cache writes $0.60.

## What it is for

The post lays out the workloads Moonshot sees as a fit: high-volume work such as document processing, information extraction and classification, and latency-sensitive applications like real-time assistants and browser use, where hundreds of sequential interactions make inference latency add up. A second pattern is the K3.1 Pro orchestrator with K3.2 Flash executors: the Pro model handles planning and code review while Flash subagents explore the codebase, implement changes and run tests in parallel. Moonshot also pitches everyday research workflows, from literature review, data cleaning and publication-quality figures to financial data extraction from filings, and video editing tasks such as footage analysis, shot planning and motion graphics, saying its own marketing team has been experimenting with custom skills to automate parts of video tutorial production.

## Known limitations

The post lists three limitations it has noticed in day-to-day use. K3.2 Flash tends to over-explain: ask for a sentence and you may get an essay, so specifying length or format helps. It tends to overthink at Max reasoning effort, and Moonshot recommends Low or High for everyday use and Max only for the most challenging tasks, calling Max an early attempt at inference-time scaling for smaller models. And it may occasionally explore files or directories outside a task's scope, so the post recommends explicit boundaries in the prompt or in an AGENTS.md file, alongside sandboxing, directory permissions or approval controls.

## Availability

Kimi K3.2 Flash rolls out today across the Kimi product family: Kimi.ai, the Kimi mobile apps for iOS, Android and HarmonyOS, the Kimi Work desktop app for Windows and macOS, and Kimi Code, where it can be selected with the /model command. The rollout may take up to 12 hours to reach all users. API access through the Kimi API Platform and the open model weights are both promised "in the coming weeks" and "shortly" respectively; neither is live yet.

## Caveats

The primary source is Moonshot AI's own announcement blog, so the performance claims, pricing and limitations are the vendor's own. The benchmark comparison appears as a chart image without numbers in the text, and no independent evaluation was available at staging time. The post carries a date (December 22, 2026) but no publish time; the front-matter timestamp uses the earliest verified report time found, a Hacker News thread from December 22, 2026 02:10 UTC. API access and open weights are forward-looking promises, not available features. Pre-launch chatter about the model circulating in early testing since December 18, 2026 was seen in search results but not verified against a primary source and is not relied on here.

## Sources

- [Kimi blog: Meet Kimi K3.2 Flash, Our First Flash Model for Everyday Work](https://www.kimi.ai/blog/kimi-k3-2-flash): fetched in full; primary source, Moonshot AI, December 22, 2026, including the model description, the benchmark chart, the pricing table, the use cases, the known limitations and the availability plan
- [Hacker News thread: Kimi K3.2 Flash](https://news.ycombinator.com/item?id=51000756): via the Algolia API, 124 points at December 22, 2026 02:10 UTC, the earliest verified report time found for the launch

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).