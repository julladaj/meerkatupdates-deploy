---
title: "Alibaba's Qwen team released Qwen-Image-3.5 on 30 December 2026, a single model that combines text-to-image generation and multi-round image editing and that the company says keeps the parts of an image the user did not ask to change pixel-consistent through more than 100 consecutive edits, accepts up to ten reference images in one request, and generates native RGBA transparent images, offered as an API-only service on Alibaba Cloud Model Studio, QwenCloud and fal.ai with no downloadable weights"
date: 2026-12-31T07:00:00+07:00
lastmod: 2026-12-31T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["Qwen", "Alibaba", "Qwen-Image-3.5", "image generation", "image editing", "text-to-image", "RGBA", "AI models", "Alibaba Cloud Model Studio", "QwenCloud"]
description: "Alibaba's Qwen team released Qwen-Image-3.5, a unified image generation and editing model announced on 30 December 2026 that the company says preserves pixel-level consistency in untouched regions across more than 100 rounds of continuous editing, supports up to ten reference images per request and native RGBA transparency, and is available as a paid API on Alibaba Cloud Model Studio, QwenCloud and fal.ai at $0.012 per 1K output image, with no open weights; the model entered the Arena Image Edit leaderboard at 1,481 points, tied for third."
summary: "Qwen-Image-3.5 is a new image model from Alibaba's Qwen team that handles text-to-image generation, image-to-image generation and multi-round editing in one model. The company's announcement says the model confines each edit to the region the user selects and keeps the rest of the image pixel-consistent for more than 100 consecutive edit rounds - demonstrated with sequences of up to 500 edits - accepts up to ten reference images fused in a single request, renders text in dozens of languages, and generates native RGBA images with transparent backgrounds. The model uses a new agentic architecture that rewrites prompts in agent mode by default. It is available only as a hosted API (model ID qwen-image-3.5 on Alibaba Cloud Model Studio in six regions, QwenCloud, and fal.ai) at $0.008 per input image, $0.012 per 1K output image and $0.024 per 2K output image; no weights have been released, and Qwen's open image line ends at Qwen-Image-2.1 under a research-only license. On launch day the model scored 1,481 points in the Arena Image Edit leaderboard, tied for third, and entered the Artificial Analysis image-editing leaderboard at fifth place."
images: ["images/qwen-image-3-5-generation-editing-model-480.webp", "images/qwen-image-3-5-generation-editing-model-800.webp", "images/qwen-image-3-5-generation-editing-model-900.webp"]
image_credit:
  description: "News illustration from felloai.com: original image from the source article page"
  credit: "Original image: felloai.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with felloai.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://felloai.com/qwen-image-3-5"
---

Alibaba's Qwen team released Qwen-Image-3.5 on 30 December 2026, a new image model that combines generation and editing in a single system and that the company positions around endurance rather than first-draft quality: according to the announcement, the model preserves pixel-level consistency in the parts of an image the user did not ask to change through more than 100 rounds of continuous editing. The model is available only as a hosted API - on Alibaba Cloud Model Studio, the QwenCloud international platform and fal.ai - and no downloadable weights have been released.

## What the model does

Qwen-Image-3.5 handles text-to-image generation, image-to-image generation and multi-round editing in one model. The central claim is consistent iterative editing: the company says a user can mark the region of an image to change, describe the change, and repeat, with the rest of the image staying pixel-identical across more than 100 consecutive rounds. To demonstrate the claim the Qwen team published edited sequences of up to 500 rounds - including a Mona Lisa put through 500 outfit changes, a handwritten letter extended one character at a time over 158 edits, and a terrarium filmed as time passed through 365 days, one edit per day.

The consistent-editing behaviour is a dedicated mode (the consistent_edit setting) that is off by default, and each round means sending the previous image back with the new instruction, according to Alibaba Cloud's documentation. The model also accepts up to ten reference images in a single request - the company's example dresses a model in a red coat, adds sunglasses and places the subject in a new setting while preserving each subject's distinctive features and aligning scale, perspective and lighting across the sources.

Two further capabilities head the announcement: native transparency, meaning the model generates RGBA images with genuinely transparent backgrounds, can extract a subject from an existing photograph or edit an existing transparent asset while keeping its transparency; and multilingual text rendering, with the company showing advertising copy adapted across languages while the product, lighting and layout stay fixed. Alibaba Cloud's documentation says the model supports region selection, masking and brush annotations and prompt rewriting, but not negative prompts.

## Architecture and access

According to Alibaba Cloud, Qwen-Image-3.5 uses a new agentic architecture that rewrites prompts for both generation and editing in agent mode by default; the earlier Qwen-Image-3.0 and 2.1 versions did not. The model is served under the model ID qwen-image-3.5 on Alibaba Cloud Model Studio in six regions, with a limit of 60 requests per minute and 10 concurrent asynchronous tasks, and is also available through QwenCloud and fal.ai. Generated image URLs expire after 24 hours, so Alibaba Cloud advises downloading outputs promptly.

Pricing on QwenCloud's international region is $0.008 per input image, $0.012 per 1K output image and $0.024 per 2K output image; the company says the 1K output price is roughly a 70% reduction from the previous generation. Because every edit round bills an input and an output image, heavy editing chains cost proportionally more - one analysis estimated 500 rounds at 1K resolution at about $10 - and new QwenCloud users get a free quota of 10 images. The model is not available on the consumer chat.qwen.ai site, and no weights have been released: Qwen's open image line ends at Qwen-Image-2.1, which carries a research-only license.

## Leaderboard position

On launch day, 30 December 2026, the Arena leaderboard put Qwen-Image-3.5 at 1,481 points in its Image Edit Arena, tied for third place and - as Arena's own post noted - making Alibaba the second-ranked lab overall. Artificial Analysis placed the model fifth on its image-editing leaderboard and eighth on text-to-image, and first in the specific action of adding, removing or replacing objects within an image. Both rankings measure blind human preference rather than production reliability, and neither says whether edit number 87 in a long chain holds up.

## Caveats

The 100-plus-round editing consistency is the vendor's own claim, demonstrated with edit sequences the company selected; no independent long-chain tests had been published as of 31 December 2026, and the consistent-editing mode is off by default. The Arena and Artificial Analysis positions are leaderboard results measured on launch day, not production benchmarks. The official announcement was fetched on 31 December 2026: the Qwen blog page's title and metadata were retrieved directly, while the page body is rendered by JavaScript and the announcement's details are quoted via the Qwen blog, Alibaba Cloud Model Studio documentation and the corroborating technology press listed in Sources. No parameter count or underlying architecture detail was disclosed in the announcement.

## Sources

- [Qwen blog: "Qwen-Image-3.5正式发布：生编一体，百轮如初" (Qwen-Image-3.5 release: generation and editing unified, a hundred rounds as the first) (30 December 2026)](https://qwen.ai/blog?id=qwen-image-3.5): the primary announcement - fetched 31 December 2026; title and metadata verified directly, body rendered by JavaScript
- [Alibaba Qwen on X: Qwen-Image-3.5 announcement post (30 December 2026)](https://x.com/Alibaba_Qwen/status/2138184689110405281): the primary announcement post - feature list, pricing and the Arena result as posted by the Qwen team; not fetched directly
- [Alibaba Cloud Model Studio: Qwen-Image-3.5 documentation](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5): model ID, regions, rate limits, the consistent_edit and force_rgba settings, and the unsupported negative-prompt note, as quoted via the corroborating coverage below
- [MarkTechPost: "Alibaba Qwen-Image-3.5: Image Editing Model" (30 December 2026)](https://www.marktechpost.com/2026/12/30/alibaba-qwen-image-3-5-image-editing-model/): launch-day technical coverage of the announcement
- [Fello AI: "Qwen Image 3.5: Price, Access and the 100-Edit Claim Explained" (30 December 2026)](https://felloai.com/qwen-image-3-5): pricing tables, the consistent-editing conditions from the API documentation, and the Artificial Analysis and Arena placements
- [AI Frontier Post: "Alibaba's Qwen-Image-3.5 promises pictures that survive their 100th edit" (30 December 2026)](https://aifrontierpost.com/articles/alibaba-qwen-image-3-5-100-edits-dec30): the edit-chain cost estimate and the competitive pricing context (Nano Banana 3, GPT Image 2.6, Meta's Muse Image 2)
- [YSK: "Alibaba / Official: Qwen releases Qwen-Image-3.5" (30 December 2026)](https://ysk.hk/en/news/2785/): verification of the Qwen team's official announcement against the Alibaba Cloud Model Studio documentation
- [Artificial Analysis and Arena leaderboard posts on X (30 December 2026)]: the Arena Image Edit 1,481-points tie for third and the Artificial Analysis image-editing, text-to-image and object-action placements, as reported via the coverage above; not fetched directly

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).