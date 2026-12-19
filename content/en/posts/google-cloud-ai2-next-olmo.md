---
title: "Google Cloud and Ai2 say they co-designed and trained the next fully open Olmo on Cloud TPUs: a 72.6-billion-parameter hybrid mixture-of-experts using about 70% less pretraining compute than Olmo 3 32B, in research preview ahead of an early-2027 full open release"
date: 2026-12-19T01:28:00+07:00
lastmod: 2026-12-19T01:28:00+07:00
categories: ["AI"]
tags: ["Google Cloud", "Ai2", "Olmo", "open model", "TPU", "mixture-of-experts", "NeurIPS", "pretraining", "MaxText", "Ironwood"]
description: "Google Cloud and the Allen Institute for AI (Ai2) say they co-designed and trained the next version of Olmo end to end on Cloud TPUs: a U.S.-based 72.6-billion-parameter (4.1-billion-active) hybrid mixture-of-experts model that uses roughly 70% less pretraining compute than dense Olmo 3 32B while scoring 7.7 points higher on OlmoBaseEval before mid-training (69.1 vs 61.4). The model was pretrained on 14 trillion tokens in 17.8 days on a single slice of 3,072 Cloud TPU v4 chips with 96.3% goodput, and is now available as a no-cost non-commercial research preview, with a full open release of weights, training data, code and recipes targeted for early 2027. The work was presented jointly at NeurIPS 2026; Ai2's companion post previewed the collaboration on December 10, 2026."
summary: "Google Cloud and Ai2 (the Allen Institute for AI) have co-designed and trained the next fully open Olmo from scratch on Cloud TPUs, in what Google calls the start of end-to-end model co-design on its open-source TPU stack. Ai2 owned the architecture, the Dolma training data, the training recipe and the evaluations; Google Cloud provided TPU v4 capacity and tuned JAX, MaxText, custom Pallas kernels, Cloud Pathways and Google Kubernetes Engine. The model is a 72.6B-parameter (4.1B-active) hybrid Mixture-of-Experts built on LatentMoE, Kimi Delta Attention and emergent modularity (EMO), with four TPU-targeted architecture changes: 256 routed experts with 8 active (instead of 512/16), a doubled-width shared expert, attention heads aligned with Ironwood's 256x256 matrix units, and a 7:1 ratio of linear to full attention that cuts 32K key-value memory by 34.7% with no quality loss. Together with custom kernels and tuned sharding, the changes lifted measured Model FLOPs Utilization 3.0x, from 10.6% to 31.8% on 3,072 chips. The production run finished 14 trillion pretraining tokens in 17.8 days (422 active hours through Nov 18, 2026) plus a 200B-token decay branch, keeping 96.3% of active hours on productive training steps including 7+ straight days without a restart; in degraded-link resilient mode the slice sustained a 28.6% median MFU. Before mid-training the model scored 69.1 on Ai2's own 35-task OlmoBaseEval versus 61.4 for dense Olmo 3 32B, using roughly 70% less pretraining compute. Keeping just 32 of 256 routed experts hosts a 10.8B-parameter deployment that cuts BF16 weights from 145 GB to 22 GB while retaining 97% of cloze MMLU; early serving on Ironwood (Cloud TPU v7x) reached 26.6K output tokens per second on a 4-chip deployment in synthetic tests. Post-training extended context 32x to 256K tokens, added vision-language understanding and ran full-parameter supervised fine-tuning; reinforcement learning is now underway. Teams can apply for the no-cost non-commercial research preview; the full open release is targeted for early 2027. All figures are the partners' own about their own model and evaluations, and no one outside the project has independently checked the results yet."
images: ["images/google-cloud-ai2-next-olmo-480.webp", "images/google-cloud-ai2-next-olmo-800.webp", "images/google-cloud-ai2-next-olmo-900.webp"]
image_credit:
  description: "News illustration from cloud.google.com: original image from the source article page"
  credit: "Original image: cloud.google.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with cloud.google.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://cloud.google.com/blog/products/ai-machine-learning/co-designing-the-next-olmo-model-on-google-cloud-tpus"
---

Google Cloud and the Seattle-based Allen Institute for AI (Ai2) say they co-designed and trained the next version of Olmo from scratch on Cloud TPUs, in what Google calls the start of end-to-end model co-design and training on its open-source TPU stack. The model is a U.S.-based 72.6-billion-parameter (4.1-billion-active) hybrid Mixture-of-Experts that, the partners say, uses roughly 70% less pretraining compute than dense Olmo 3 32B while scoring 7.7 points higher on OlmoBaseEval before mid-training (69.1 vs 61.4). It is now in a no-cost non-commercial research preview, with a full open release of weights, training data, code and recipes targeted for early 2027.

The division of labor, per both posts: Ai2 owned the architecture, the Dolma training data, the training recipe and the evaluations; Google Cloud provided TPU v4 capacity and tuned JAX, MaxText, custom Pallas kernels, Cloud Pathways and Google Kubernetes Engine. The work was presented jointly at NeurIPS 2026, and Ai2's companion post previewed the collaboration on December 10, 2026.

## The model and the four co-design changes

The model keeps the core foundations intact: LatentMoE (projecting the 1,536-wide residual stream into a 768-wide latent space for 2x smaller dispatch), Kimi Delta Attention (KDA, a linear-attention form building on Olmo Hybrid), and emergent modularity (EMO, which lets groups of experts specialize by domain such as math and code without manual labeling). Guided by ablation studies, the teams made four targeted changes for TPU hardware:

- Routed experts: 256 total with 8 active (FFN width 3,072), instead of 512 with 16 (FFN width 1,536) - 2x wider experts, half the fan-out, same routed FLOPs.
- Shared expert: FFN width 3,072 instead of 1,536 - a 2x wider local FFN, worth +8.5 percentage points of MFU paired with the 256/8 routing.
- Attention heads: 8Q/4KV full attention at dimension 256 plus 8 KDA heads (256k/512v), aligned with Ironwood's 256x256 matrix units, with the same full-attention KV width as the baseline.
- Hybrid attention ratio: 7:1 KDA-to-full (35 KDA + 5 full-attention layers) instead of 4:1 - 34.7% less 32K key-value and state memory in BF16, with no quality loss.

Together with custom Pallas kernels, tuned expert and optimizer sharding and XLA optimizations, the changes lifted measured Model FLOPs Utilization (MFU) 3.0x, from 10.6% on the initial 64-chip port to 31.8% on 3,072 chips (against a 275 BF16 TFLOP/s TPU v4 peak at 8K context).

## The 14-trillion-token run

The production run trained on a single slice of 3,072 Cloud TPU v4 chips with Cloud Pathways (a single controller across 768 hosts), finishing 14 trillion pretraining tokens in 17.8 days - 422 active hours through Nov 18, 2026 - plus a 200B-token decay branch. Cloud Pathways kept 96.3% of active hours on productive training steps (7.0 hours to checkpointing and evaluation, 8.4 hours to unplanned restarts), including more than seven straight days without a restart. When optical interconnect links degraded during the run, resilient mode kept training running without interruption at a 28.6% median MFU, and the slice sustained 30.7% to 30.8% on healthy links.

Six days into pretraining, the teams changed the routing strategy: expert pools are now selected per token based only on the text seen up to that point (causal expert selection), fixing a training-inference mismatch that hurt early tokens in short-document collections.

## Results, modular serving and early Ironwood inference

Before mid-training, the model scored 69.1 on OlmoBaseEval - Ai2's own suite averaging 35 tasks across math, code, STEM, non-STEM and general language and QA (including MMLU, ARC, GSM8K, MATH, HumanEval, MBPP, HellaSwag and SQuAD) - versus 61.4 for Olmo 3 32B, on roughly 70% less pretraining compute.

With EMO, routed experts specialize by domain, letting teams serve domain workloads with a small fraction of the expert pool: keeping just 32 of 256 routed experts hosts a 10.8-billion-parameter deployment, cutting BF16 weights from 145 GB to 22 GB (an 85% reduction) while retaining 97% of cloze MMLU. Early serving on Ironwood (Cloud TPU v7x) using vLLM-TorchTPU reached 26.6K output tokens per second on a 4-chip deployment (W8A16 weights + FP8 KV cache, 1K-input/1K-output synthetic test at concurrency 512), 9,241 tokens per second on a standalone single-chip replica, and a 3.8 ms median time per output token (256 tokens/second) on 4 chips at concurrency 1.

## Post-training and what comes next

After pretraining finished, mid-training and supervised fine-tuning ran on the same TPU v4 slice in MaxText: long-context mid-training extended context 32x, from 8K to 256K tokens, using context parallelism; multimodal mid-training added vision-language understanding across three stages (8K bridge, 16K joint text-and-vision, unified 256K long context); and full-parameter instruction fine-tuning followed. Reinforcement learning is now underway across MaxText, Tunix and vLLM on TPU, alongside ongoing multimodal post-training.

Ahead of the early-2027 full open release, both teams are focused on safety red-teaming and TPU inference optimizations, including prefix caching and session-affinity routing for long-context hybrid attention. Partner KRAI has started inference optimization and is working on an MLPerf Endpoints submission for this model. Every Olmo release shares open weights, training data, code and recipes; research labs, universities, national labs, enterprises and public-sector teams can apply for no-cost non-commercial early checkpoint access through Ai2's research preview form. Google says the transparency story matters for scientific discovery, enterprise agents and coding, compact domain deployments (pruning unused domain experts to cut memory and serving cost) and sovereign or regulated environments.

## Caveats

- All benchmark, efficiency and serving figures are Google Cloud's and Ai2's own measurements of their own model on their own evaluation suite (OlmoBaseEval is Ai2's 35-task suite); no one outside the project has independently checked the results, as TNW notes. The 69.1-vs-61.4 comparison is before mid-training and against a dense older model, not a leaderboard position.
- The model is a research preview, not a release: access is no-cost and non-commercial by application, and the early-2027 full open release is a target, not a confirmed date. Reinforcement learning and multimodal post-training are still underway, so final capability results do not exist yet.
- The Ironwood serving figures come from a synthetic 1K-in/1K-out test at the stated concurrencies; the 3.0x MFU lift is measured against the initial port's 10.6%, a pre-launch tuned benchmark against the 275 BF16 TFLOP/s TPU v4 peak at 8K context.
- Date discrepancy: the Google Cloud blog page displays December 19, 2026 without a time, while TNW (December 18, 6:28 PM GMT) and several aggregators (GIXtools, Unite.AI, hypeorslop, airadarhaber) reported the publication on December 18 and describe the blog's content; Ai2's companion post is dated December 10, 2026. The front-matter date uses TNW's pubDate, the earliest report time with a timestamp checked this run.
- The "roughly 70% less compute" and "+7.7 points" claims are the partners' framing of their own pre-mid-training measurements.

## Sources

- [Google Cloud blog: Co-designing fully open frontier AI on Cloud TPUs with Ai2 (Allen Institute for AI)](https://cloud.google.com/blog/products/ai-machine-learning/co-designing-the-next-olmo-model-on-google-cloud-tpus): fetched in full; page displays December 19, 2026; Max Sapo (Sr. Product Manager, TPU Co-Design & Performance) and Gagik Amirkhanyan (Software Engineer); primary (architecture table, MFU ramp, goodput breakdown, evaluation and serving figures, post-training stages, preview application)
- [Ai2 blog: Training the next Olmo with Google Cloud TPUs](https://allenai.org/blog/google-cloud-neurips): fetched in full; December 10, 2026; primary companion (NeurIPS preview, routing-strategy change, 422-hour breakdown, Beltagy and Sapo quotes, early-2027 target)
- [The Next Web: Google trained Ai2's next fully open Olmo model on its TPU chips](https://thenextweb.com/news/ai2-olmo-google-cloud-tpu-next-open-model-preview): full text via search results; December 18, 2026, 6:28 PM GMT; notes no one outside the project has checked the results, and the TPU-showcase angle
- [GIXtools: How we co-designed and trained the next fully open Olmo on Google Cloud TPUs](https://gixtools.net/2026/12/how-we-co-designed-and-trained-the-next-fully-open-olmo-on-google-cloud-tpus/): December 18, 2026; via index; republication of the blog's architecture table and run figures
- [Unite.AI: Google Cloud Reports Preliminary Olmo Evaluation Gain Over Olmo 3 32B](https://www.unite.ai/google-cloud-reports-preliminary-olmo-evaluation-gain-over-olmo-3-32b/): December 18, 2026; via index; dates the disclosure December 18 and the Ai2 preview December 10; preliminary-results framing
- [hype or slop: How we co-designed and trained the next fully open Olmo on Google Cloud TPUs](https://hypeorslop.com/story/how-co-designed-trained-1i14): December 18, 2026; via index; notes Google Cloud "published the details on Friday"
- [AI Radar: Google Cloud publishes TPU training results for the next fully open Olmo](https://airadarhaber.com/en/haber/google-cloud-yeni-olmo-tpu-on-egitim-sonuclari): December 18, 2026, 21:09; via index; provider-results caveat and the 32-of-256-experts serving option
- [The World Insiders: Google and Ai2 train next Olmo model on TPU chips](https://tech.theworldinsiders.com/news/google-and-ai2-train-next-olmo-model-on-tpu-chips/n5404): December 19, 2026, 7:33 AM SGT; via index; recap
- [OnDevice: Next Olmo model trained on Google Cloud TPUs in 17.8 days](https://news.ondevice-tools.com/articles/next-olmo-model-google-cloud-tpu): December 10, 2026, 17:33 UTC; via index; the December 10 Ai2 preview coverage
- [Tensor Journal: Hugging Face details next Olmo training on TPUs](https://tensorjournal.com/en/news/hugging-face-next-olmo-google-cloud-tpu-training): December 10, 2026; via index; the Hugging Face blog mirror of the Ai2 preview (huggingface.co/blog/allenai/google-cloud-neurips)
- [LavX: Ai2 trains next Olmo model on Google Cloud TPUs](https://news.lavx.hu/article/ai2-trains-next-olmo-model-on-google-cloud-tpus): December 10, 2026; via index; the December 10 preview coverage

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).