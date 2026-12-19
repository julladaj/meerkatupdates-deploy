---
title: "Mistral previews Mistral 5 Nano and Flash, open-weight models built with Nvidia that challenge China's open frontier"
date: 2026-12-18T07:00:00+07:00
lastmod: 2026-12-18T07:00:00+07:00
images: ["images/mistral-5-nano-flash-open-weights-480.webp", "images/mistral-5-nano-flash-open-weights-800.webp", "images/mistral-5-nano-flash-open-weights-900.webp"]
image_credit:
  description: "News illustration from mistral.ai: original image from the source article page"
  credit: "Original image: mistral.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with mistral.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://mistral.ai/news/mistral-5/"
categories: ["AI"]
tags: ["Mistral", "open weights", "Nvidia", "Mistral 5", "Nano", "Flash", "Europe", "China"]
description: "French AI company Mistral has released previews of Mistral 5 Nano and Mistral 5 Flash, two open-weight models co-developed with Nvidia. Mistral calls them the best open models ever released pound for pound, and pitches them as a European answer to the Chinese open models that dominate open-weight usage."
summary: "Mistral 5 Nano (95B parameters, 7B active) runs on a single Nvidia Hopper GPU, and Mistral 5 Flash (422B, 24B active) scores 40.4 on the Artificial Analysis Intelligence Index, which per Artificial Analysis is the highest of any open-weights model developed outside China. Both are previews under a modified MIT license, priced from $0.105 per million input tokens, with weights on Hugging Face."
---

French AI company Mistral has released previews of two new open-weight models, Mistral 5 Nano and Mistral 5 Flash, co-developed with Nvidia and pitched as proof that smaller models from Europe and the United States can keep pace with the larger Chinese models at the top of the open rankings. The models, announced December 17, 2026, open Mistral's fifth model generation. The company gave the pair the family nickname "NemoChonks," a nod to Nvidia's Nemotron family, and says more improvement is coming.

## Two small models, one big claim

Open-weight models are the AI systems whose files anyone can download and run, and Chinese labs have dominated that tier: data cited by Business Bearings from OpenRouter puts Chinese models at 83% of open-weight usage. Mistral's answer is two mixture-of-experts models, a design that runs only a slice of the network for each token.

Mistral 5 Nano carries 95 billion parameters, of which 7 billion are active on any given request, which Mistral says is about a tenth the size of the average frontier model. It runs on a single Nvidia Hopper GPU, and Mistral calls it the model that delivers more intelligence per dollar than any open model today. Mistral 5 Flash is the larger of the pair at 422 billion parameters with 24 billion active, and Mistral says it matches the latest models from DeepSeek, GLM and Qwen at a significantly smaller size.

On the Artificial Analysis Intelligence Index, a composite of evaluations spanning knowledge work, coding and science, Mistral's own chart puts Flash at 40.4 against 40.6 for DeepSeek's V4.1 Flash 1214 and 46.5 for Moonshot's Kimi K3.1 Pro. Artificial Analysis, the index's publisher, ranks Flash as the highest-scoring open-weights model developed outside China and third among all open-weights models, ahead of Amazon's Ergo. Both models accept text and image input with a one-million-token context window, per their model cards.

## Built with Nvidia

Mistral says the models were created with Nvidia on the DSX AI Factory Platform as part of the Nemotron Coalition: pre-trained jointly by the Mistral and Nemotron teams, then post-trained by Mistral on its own infrastructure in Europe. Pierre Stock, Mistral's vice president of science, told TechCrunch the releases "significantly advance the frontier of open-weight models," and that the provenance pitch means there is "no reason for European companies to bother with Chinese open models anymore." Serving Flash, per the model cards and reporting compiled by Sulat, takes eight H100s, four H200s or two B200s or B300s; Nano fits on one H100 or H200. The release came days after Mistral announced 229 million euros (about $250 million) in debt financing to expand data centers in France, per Chip Dispatch.

## Price, license and availability

Both models are preview releases with weights on Hugging Face, and are available through OpenRouter, the Mistral platform and paid plans of Mistral Vibe. Mistral prices Flash at $0.21 per million input tokens and $0.60 per million output tokens, with Nano at half that. The Mistral Ecosystem Open-Weight 5 license is a modified MIT license: essentially free to use, except for model-hosting businesses and organizations with more than $1 billion in annual revenue, which need a separate agreement, per AI Chat Daily and The Diary of AI.

## What Mistral's own tests show

Mistral turned 200 merged pull requests from its own monorepo, all held out from training, into a coding evaluation. Its models went from solving 6% of those tasks (Devstral 2) to 60% (Mistral Large 4 in October) to 77% (Mistral 5 Flash), and Mistral says Nano outperforms Mistral Large 4 while running more than 15 times faster. On an internal benchmark of 301 multi-turn knowledge-work tasks, Flash scores 45 percentage points higher than Mistral Large 4. In blind evaluations by Surge AI, Flash won 68% of comparisons against Kimi K3.1 and 64% against DeepSeek V4.1 Flash 1214.

The company is also pitching the models for cyber defense. On the defensive tasks of the Artificial Analysis Cyber Index, Mistral says Nano ties for the highest score among open models with a model 28 times its size, and that both models refuse more malicious cyber requests than any open-weights model at the frontier, in internal testing and on CyberSecEval 4, StrongREJECT and JailbreakBench. Mistral says it will support legitimate offensive security work for vetted partners through a know-your-customer process.

Caveats: most launch benchmarks are company-supplied, as Business Bearings notes, and the models are previews whose final numbers may move. The Artificial Analysis scores are the main independent check.

## Sources

- [Mistral: Mistral 5. Nano and Flash (December 17, 2026)](https://mistral.ai/news/mistral-5/): the primary source, fetched and verified in full, including the model sizes, the NemoChonks naming, the Nvidia and Nemotron Coalition collaboration, all benchmark charts, the pricing, the license and the cyber-defense claims
- [Artificial Analysis: Mistral 5 Flash scores 40 on the Intelligence Index, the leading open weights model developed outside China (December 17, 2026)](https://artificialanalysis.ai/articles/mistral-5-flash-and-nano): verified via the search index; the independent ranking behind the open-weights position
- [Sulat AI & Tech News: Mistral 5 Nano and Flash open models explained (December 18, 2026)](https://news.sulat.com/2026/12/18/mistral-5/): verified via the search index; source of the Pierre Stock quotes, the model-card specs (context window, hardware requirements) and the release framing
- [Chip Dispatch: Mistral Ships Nano and Flash 5 to Challenge China's Open Models (December 17, 2026)](https://chipdispatch.com/articles/mistral-ships-nano-and-flash-5-to-challenge-china-s-open-models): verified via the search index; source of the 229 million euro debt-financing detail and the Stock quotes on Kimi K3.1 and DeepSeek comparisons
- [Business Bearings: Mistral's Two AI Models Put China's Open-Weight Lead Under Pressure (December 17, 2026)](https://businessbearings.com/articles/mistrals-two-ai-models-put-chinas-open-weight-lead-under-pressure): verified via the search index; source of the OpenRouter 83% figure and the vendor-benchmark caveat
- [AI Chat Daily: Mistral releases open-weight Mistral 5 Flash and Nano with 1M-token context (December 17, 2026)](https://www.aichatdaily.com/ai-models/mistral-releases-open-weight-mistral-5-flash-nano-1m-token) and [The Diary of AI: Mistral AI Releases Mistral 5 Nano and Flash (December 17, 2026)](https://thediaryofai.com/open-source/mistral-5-nano-flash-open-weight/): verified via the search index; source of the license revenue carve-out and the training-token figures

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).