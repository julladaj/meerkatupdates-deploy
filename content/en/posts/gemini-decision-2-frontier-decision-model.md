---
title: "Google releases Gemini Decision 2, a faster frontier decision model at the same $0.10 per million input tokens"
date: 2026-12-18T22:00:00+07:00
lastmod: 2026-12-18T22:00:00+07:00
images: ["images/gemini-decision-2-frontier-decision-model-480.webp", "images/gemini-decision-2-frontier-decision-model-800.webp", "images/gemini-decision-2-frontier-decision-model-900.webp"]
image_credit:
  description: "News illustration from blog.google: original image from the source article page"
  credit: "Original image: blog.google (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with blog.google"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/"
categories: ["AI"]
tags: ["Google", "Google DeepMind", "Gemini", "Gemini Decision 2", "Decisions API", "Google AI Studio"]
description: "Google released Gemini Decision 2 on December 15, 2026, the second version of its decision model, which returns probability scores for fixed questions instead of writing text. It ties for the top spot on the Artificial Analysis Decision Index with a score of 79, runs at 120-170 ms end-to-end latency, reads text, images, audio, video and PDFs natively, and keeps the same price of $0.10 per 1M input tokens with $0 output. It is available in Google AI Studio and in public preview in Gemini for business."
summary: "A decision model takes an input plus closed questions (yes/no, multiple-choice or rubric-scoring) and returns a probability for each option in one step, without generating text. Google says more than 30 billion decisions have been scored through the Gemini Decisions API since it launched last month. The biggest practical gains are in multi-step reasoning, 256K-token long-context evaluation, rubric scoring, multilingual understanding and native multimodal tasks. Google's own teams use it for YouTube recommendation quality signals and Shopping offer selection; shared input is billed once per request no matter how many questions are asked."
---

Google released Gemini Decision 2 on December 15, 2026, the second version of its decision model, a class of AI model that does not write text at all. You hand it an input and a set of closed questions, and it returns a probability score for each allowed answer in one step. The post, by Felix Yu, Principal Scientist at Google DeepMind, and Sarah McCarthy, Product Manager at Google DeepMind, says the model is frontier on the Artificial Analysis Decision Index, reads text, images, audio, video and PDFs natively, runs faster than Gemini Decision 1, and keeps the same price of $0.10 per 1M input tokens with $0 for output tokens. It is available today through the Gemini Decisions API in Google AI Studio and in public preview in Gemini for business.

## What a decision model does

Unlike generative models that write out text word by word, a decision model takes your input (text, images, audio, video, or PDFs) along with fixed questions and directly returns probability scores for each option in one step. You can ask hundreds of yes/no, multiple-choice, or rubric-scoring questions against one shared input in milliseconds. Since Google launched the Gemini Decisions API last month, teams across Google and external developers have scored more than 30 billion decisions through the API, the post says.

## Faster and more accurate

Gemini Decision 2 ties for the top spot on the Artificial Analysis Decision Index with a score of 79, which Google says is up 13 points from the first version. It also lowers end-to-end API latency to 120-170 ms. Across Google's evaluations, the model shows the largest gains on multi-step reasoning, 256K long-context evaluation, rubric scoring, multilingual understanding, and native multimodal tasks.

Google lists five areas with the biggest practical jump:

1. Long-context document and transcript evaluation: dozens of compliance and rubric checks over contracts, PDFs, and multi-turn agent histories with up to 256K tokens in a single request.
2. Image and video judgment: stronger visual grounding and video understanding let agents verify screen state before clicking and score video frames directly.
3. Complex, knowledge-intensive tasks: higher scores on benchmarks like AA-Omniscience-Decision and MMLU-Pro enable fast grading of technical content and routing complex queries.
4. Agentic routing and tool selection: better tool-use judgment lets agents decide when to call a tool, route a query to a faster Gemini model, or escalate to deeper reasoning.
5. In-context ranking and retrieval: stronger ranking accuracy lets search and RAG pipelines rerank candidate documents or products in a single request.

The post shows four demos. Gemini Decision 2 scans 100 PDF agreements in under 1 second, flagging 97 signed and 3 unsigned contracts and drilling into each flagged file to highlight missing vendor signatures. A Call Router classifies incoming customer support audio across Billing, IT, Shipping, and Sales in a single forward pass, with routing handoffs and no separate speech-to-text step. The model evaluates 10 parallel yes/no checks looking for red cars in a video, scoring 2,330 decisions in 9.7 seconds and counting 10/10 passing red cars. A fourth demo runs four multimodal scenarios (yes/no, 4-option choices and rubric checks) in parallel to trigger downstream tool calls.

## How teams at Google use it

YouTube uses the Decisions API to evaluate content quality signals at scale for its recommendation system; calibrated probabilities give YouTube faster, more accurate quality signals than generative calls, the post says. The Google Shopping retrieval team uses the API to prefer reliable, competitively priced offers over listings with high shipping fees or higher total prices, turning a long instruction with more than 10 quality preferences into one decision: is this offer good for buyers?

Early Access Program teams, per the post, run parallel policy and triage checks across chat threads, emails, smartphone photos, and multi-page PDFs; score customer calls directly from audio recordings for quality checks, compliance flags and call routing without a separate speech-to-text system; and inspect images and video to grade issue severity and cut false alarms.

## Price, access and migration

Gemini Decision 2 costs $0.10 per 1M input tokens and $0 for output tokens, with a no-cost tier in Google AI Studio for prototyping. Your shared input is billed once per request regardless of how many questions you evaluate, with no output-token charges or variable thinking-token bills, the post says. Existing Gemini Decision users switch by updating the model code to gemini-decision-2 and following Google's calibration migration guide. Enterprise teams can try it in public preview in Gemini for business via the Decisions API on Google Cloud.

Third-party frameworks supported at launch, per the post, include OpenRouter, LangChain, Vercel, LiteLLM, Pydantic AI, Pipecat, LiveKit, and OpenCode, alongside the google-genai SDKs.

## Caveats

The Artificial Analysis Decision Index score of 79 and the "ties for the top spot" claim come from Google's own post; Artificial Analysis's own listing shows the model at 79. The 150-250 ms latency figure for Gemini Decision 1 comes from Google's November 2026 Gemini Decisions API announcement, which the search index carries; Gemini Decision 1 itself is covered here only as context. The release is a model upgrade within the Decisions API line launched in November 2026, not a new product line.

## Sources

- [Google: Gemini Decision 2: A frontier decision model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/): fetched in full; primary source, dated December 15, 2026, by Felix Yu (Principal Scientist, Google DeepMind) and Sarah McCarthy (Product Manager, Google DeepMind), including the benchmark claims, the five practical-gain areas, the four demos, the Google-internal use cases, the pricing and migration details, and the supported third-party frameworks
- [Google: Gemini Decisions API announcement (November 2026)](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/): via search index; the Decision 1 launch post referenced for the earlier latency figure
- [Artificial Analysis: Gemini Decision 2](https://artificialanalysis.ai/decision-models/gemini-decision-2): via search index; the independent Decision Index listing at 79
- [Prompt Hackers: Gemini Decision 2: Google's Yes/No Model Gets Faster, Same Price](https://www.prompthackers.co/ai-news/gemini-decision-2): December 16, 2026, via search results; independent summary of the release
- [AIbase: Google Releases Next-Generation Professional Decision Model Gemini Decision 2](https://www.aibase.com/news/32925): December 16, 2026, via search results; corroborates the pricing, latency, 30-billion-decision and integration details

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).