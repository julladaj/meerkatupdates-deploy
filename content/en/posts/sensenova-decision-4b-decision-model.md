---
title: "SenseTime has released SenseNova-Decision-4B, a 4-billion-parameter multimodal decision model that skips prose and answers with structured JSON (option probabilities, bounding boxes and video event timestamps) under Apache 2.0, with quantized GGUF builds following on December 24"
date: 2026-12-23T07:00:00+07:00
lastmod: 2026-12-23T07:00:00+07:00
draft: false
images: ["images/sensenova-decision-4b-decision-model-480.webp", "images/sensenova-decision-4b-decision-model-800.webp", "images/sensenova-decision-4b-decision-model-900.webp"]
image_credit:
  description: "News illustration from SenseTime: grounding demo from the SenseNova-Decision-4B model card (multi-object desk scene with bounding boxes, source file assets/showcase/desk.png)."
  credit: "Original image: SenseTime (model card showcase asset); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with SenseTime"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the model card's original showcase image; image content unaltered"
  source: "https://huggingface.co/sensenova/SenseNova-Decision-4B"
categories: ["AI"]
tags: ["SenseTime", "SenseNova", "decision model", "structured output", "image grounding", "video temporal grounding", "open weights", "Apache 2.0", "Qwen3.5-4B", "Hugging Face", "GGUF", "multimodal", "256K context", "model release", "China AI", "video understanding"]
description: "SenseTime released SenseNova-Decision-4B on Hugging Face on December 23, 2026 under Apache 2.0: a 4-billion-parameter multimodal decision model, built on the Qwen3.5-4B base, that takes text, image and video inputs plus candidate answers and returns structured JSON instead of prose (the probability of each option, true/false statement probabilities, expected scores, object bounding boxes in images and start/end timestamps of events in videos), with a context window of up to 256,000 tokens. Quantized GGUF builds (Q8 at 4.502 GB and Q4_K_M at 2.763 GB, sharing a 0.672 GB vision projector) followed on December 24, and the model card reports a Decision Index score of 79.02 on its Vision Public set, first among 4B-scale models per the card, and 75.80 on Text Public."
summary: "SenseTime has released SenseNova-Decision-4B, a lightweight multimodal decision model that unifies structured prediction, spatial grounding and temporal grounding, on Hugging Face on December 23, 2026 under the Apache 2.0 license, with the repository built on the Qwen3.5-4B base model and carrying Chinese and English support. The model does not generate chat prose: given a context, a question and candidate answers, optionally with an image or one video, it returns JSON containing option probabilities, probabilities for true/false statements, expected scores, bounding boxes for objects in images, and the start and end times of events in videos, over a context window of up to 256,000 tokens; the card frames the use cases as intent classification, routing requests to tools, selecting evidence and verifying content. Quantized GGUF builds arrived on December 24: Q8 at 4.502 GB and Q4_K_M at 2.763 GB, both using a shared 0.672 GB F16 vision projector, alongside the BF16 safetensors weights and Python inference code in the main repository and an inference runtime on GitHub. On SenseTime's own Decision Index benchmark the card reports 79.02 on Vision Public, first among 4B-scale models per the card's claim, and 75.80 on Text Public; the card's showcase images include a desk scene where the model localizes six named objects with bounding boxes and long-video demos where it predicts event time ranges against ground-truth annotations."
---

SenseTime released SenseNova-Decision-4B on Hugging Face on December 23, 2026, under the Apache 2.0 license: a 4-billion-parameter multimodal model whose job is not to talk but to decide. The repository, built on the Qwen3.5-4B base model per its Hugging Face metadata, carries BF16 weights, Python inference code and a GitHub runtime, and supports Chinese and English. Quantized GGUF builds followed on December 24: a Q8 at 4.502 GB and a Q4_K_M at 2.763 GB, both loading a shared 0.672 GB F16 vision projector.

## A model that answers in JSON

SenseNova-Decision-4B is what its card calls a lightweight multimodal decision model unifying structured prediction, spatial grounding and temporal grounding. The input is a context, a question and a set of candidate answers, optionally accompanied by an image or one video; the output is JSON, not prose. Depending on the task the model returns the probability of each option, probabilities for true/false statements, expected scores, bounding boxes locating an object in an image, or the start and end times of an event in a video. The context window runs to 256,000 tokens.

The card frames the intended use as pipeline work rather than conversation: classify intent, route requests to tools, select evidence, verify content. Given a natural-language description, the model locates an object in an image or an event in a video; the repository's task table shows the request type and output shape for each case. The Hugging Face repository tags the model with a text-classification pipeline, which fits the design: this is a component for agent and application pipelines, not a chat assistant.

## Benchmarks, and what the demos show

On SenseTime's own Decision Index benchmark the card reports 79.02 on the Vision Public set, which the card places first among 4B-scale models, and 75.80 on Text Public. Both figures are company-reported on a benchmark the company defines; no independent evaluation accompanied the release.

The card's showcase images show the two grounding halves. In the desk demo, which this article uses as its cover, a staged tabletop scene carries six colored bounding boxes with Chinese labels: a dark-blue thermos, a white ceramic mug, an upright transparent water bottle, a bottle lying on its side, black scissors and a glass of iced coffee at the table's right edge, matching fine-grained Chinese referring expressions to the right objects. In the timeline demos, the model watches a long video and predicts the time range of a described event: for a news-anchor segment and for a hand-held product demonstration, the predicted ranges land close to the ground-truth annotations shown beside them, with temporal-alignment scores of 0.872 and 0.737 printed on the card's figures.

## Running it

The main repository ships the BF16 safetensors weights with a safetensors inference entry point; the GitHub repository adds the GGUF runtime. The quantized builds are small enough for local use: 4.502 GB at Q8 and 2.763 GB at Q4_K_M, plus the 0.672 GB shared vision projector, which the card says must be passed to the command line even for text-only requests. Lower-precision versions were released on December 24, per the card's news list, the day after the base weights.

## Caveats

The release date (December 23, 2026) is taken from the model card's own news list, which dates the release to 2026-12-23; the Hugging Face repository record was created on December 21, 2026 (12:38 UTC), two days earlier, presumably as a staging point before the public release, and was last modified December 24, 2026 (03:55 UTC) when the GGUF variants landed. No single announcement timestamp was fetchable by this newsroom, so the front-matter date uses the date-only convention for December 23 (07:00 Bangkok time, midnight UTC). The Decision Index scores, including the first-among-4B-scale-models placement, are SenseTime's own figures on its own benchmark and are labelled as company-reported; the temporal-alignment scores (0.872, 0.737) appear on the card's showcase figures. The base-model relationship (Qwen3.5-4B) comes from the repository's Hugging Face metadata tags. TechNode reported the release on December 24 (secondary). The model's license file was not re-read beyond the Apache 2.0 tag on the repository; the GGUF file sizes and the shared-projector requirement are from the card's tables. This article's cover is the model card's own desk-grounding showcase image (assets/showcase/desk.png), resized and cropped to the site layout, per the 2026-12-20 source-images-only cover policy.

## Sources

- [Hugging Face: sensenova/SenseNova-Decision-4B model repository](https://huggingface.co/sensenova/SenseNova-Decision-4B): the primary-source weight release, verified in full this run (model card overview, task table, GGUF download table with file sizes, news list with the December 23 and December 24 dates, showcase assets)
- [GitHub: OpenSenseNova/SenseNova-Decision](https://github.com/OpenSenseNova/SenseNova-Decision): the company's repository, linked from the model card for the inference entry point, runtime and Decision Index evaluation
- [TechNode: "SenseTime open-sources 4B AI model for real-time decision-making"](https://technode.com/2026/12/24/sensetime-open-sources-4b-ai-model-for-real-time-decision-making/): the December 24 media report on the release (secondary)

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 23, 2026 · Last updated: December 23, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).