---
title: "Alibaba released the Qwen-Audio-4 family on 30 December 2026, three API-only voice models: Qwen-Audio-4-Live, a natively full-duplex model that listens and speaks at the same time and hands harder tasks to a background reasoning model; Qwen-Audio-4-TTS, which Alibaba says ranks first in English on both Artificial Analysis speech leaderboards and synthesizes speech in 138 languages with separate control of voice identity and speaking style; and Qwen-Audio-4-ASR, which transcribes speech in 153 languages with real-time speaker diarization - with part of the family's post-training run on Alibaba's own T-Head Zhenwu 810 accelerators"
date: 2026-12-31T07:00:00+07:00
lastmod: 2026-12-31T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["Qwen", "Alibaba", "Qwen-Audio-4", "speech synthesis", "TTS", "ASR", "full-duplex", "voice AI", "AI models", "T-Head", "Zhenwu"]
description: "Alibaba released the Qwen-Audio-4 family on 30 December 2026: Qwen-Audio-4-Live for native full-duplex real-time voice conversation, Qwen-Audio-4-TTS for speech synthesis and voice cloning in 138 languages, and Qwen-Audio-4-ASR for speech recognition in 153 languages with speaker diarization. All three are hosted API services on Qwen Cloud and Alibaba Cloud Model Studio with no open weights; Alibaba says Qwen-Audio-4-TTS ranks first in English on both Artificial Analysis speech leaderboards, and part of the post-training ran on the company's own T-Head Zhenwu 810 chips."
summary: "Alibaba released three voice models as the Qwen-Audio-4 family on 30 December 2026, sold as hosted APIs through Qwen Cloud and Alibaba Cloud Model Studio. Qwen-Audio-4-Live is a natively full-duplex speech-interaction model that listens while it speaks, decides when to listen, answer or interject from context, tone and pauses, and pairs a foreground speech model with a background reasoning model that takes delegated tasks via tool calls while the conversation continues. Qwen-Audio-4-TTS generates speech in 138 languages and 24 dialects with separate control of voice identity and speaking style, voice-cloning modes, duration control and word emphasis, priced at $0.2 per 10,000 characters; Alibaba says it ranks first in English on both Artificial Analysis speech leaderboards, where its predecessor already sat second. Qwen-Audio-4-ASR transcribes audio in 153 languages with speaker-attributed transcripts, timestamps and real-time diarization, and a streaming variant adds live transcription. Part of the family's post-training ran on T-Head Zhenwu 810 accelerators from Alibaba's semiconductor unit, per the company. No open weights and no technical report accompanied the launch."
images: ["images/qwen-audio-4-live-tts-asr-family-480.webp", "images/qwen-audio-4-live-tts-asr-family-800.webp", "images/qwen-audio-4-live-tts-asr-family-900.webp"]
image_credit:
  description: "News illustration from operatorinsider.com: original image from the source article page"
  credit: "Original image: operatorinsider.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with operatorinsider.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://operatorinsider.com/story/alibaba-qwen-audio-4-voice-models-top-english-speech-boards"
---

Alibaba released the Qwen-Audio-4 family on 30 December 2026: three voice models - a full-duplex conversation model, a speech-synthesis model and a speech-recognition model - sold as hosted APIs through Qwen Cloud and Alibaba Cloud Model Studio, with no open weights and no technical report. The launch also carries a hardware angle: according to the company, part of the family's post-training ran on Zhenwu 810 accelerators designed by T-Head, Alibaba's semiconductor unit.

## The three models

Qwen-Audio-4-Live is described by Qwen Cloud as a "natively full-duplex speech interaction model service" that lets users "converse and accomplish tasks simultaneously." The architecture pairs a foreground speech model that carries the conversation with a background reasoning model that handles complex tasks: simple requests are answered directly in the voice layer, harder ones are delegated with tool calls, and users can add, change or cancel tasks while a session runs. The model listens while it speaks and decides when to listen, answer or interject based on context, tone and pauses. Alibaba says Live beat OpenAI's GPT-Live-1.2 and ByteDance's SeedDuplex on five of the six metrics of its FDB full-duplex evaluation - a vendor-run test whose underlying scores were not published in the launch coverage.

Qwen-Audio-4-TTS generates speech in 138 languages and 24 dialects, with seven new Chinese and English accents. According to the Qwen Cloud model page, the model separates voice identity from speaking style so the two can be combined flexibly, offers multiple voice-cloning modes for different fidelity needs, and supports duration control, word emphasis and fine-grained tagging; its context window is 1M tokens with a limit of 180 requests per minute. The model is priced at $0.2 per 10,000 characters on QwenCloud's international region.

Qwen-Audio-4-ASR is an audio-language model for speech recognition and speaker-diarized transcription: it converts recordings into speaker-attributed text with precise timestamps and is aimed at multilingual settings and complex acoustic environments. Alibaba says the model covers 153 languages, separates speakers in real time, and can use visual context such as shared slides or documents to pick up specialist terms and product names; the company also says its average error rate across 16 key languages is 42.2% lower than the previous generation. A fourth API identifier, qwen-audio-4-asr-streaming, covers live transcription, with live speaker labels listed as invitation-only in the regions Alibaba documents.

## Leaderboard position

On Artificial Analysis's blind-listener Provider Voice Arena - where listeners compare vendors' native voices without seeing model names - Alibaba places Qwen-Audio-4-TTS first in English with an Elo of 1,370 (±18), five points above its own predecessor Qwen-Audio-3.1-TTS-Plus at 1,365; on the controlled-voice board the predecessor's voices remain in play, so the improvement over the previous generation is marginal there. In Mandarin the model is third, behind ByteDance's Seed TTS 3.0 and a MOSS model. On Alibaba's reported DRAMA-Eval results the model posts a 2.16% Chinese character error rate and a 3.69% English word error rate, the lowest among the models it compared - figures the company reported itself. The Artificial Analysis firsts apply to English; the launch coverage did not provide independent Elo scores for Live or ASR.

## The chip angle and access

According to reporting citing the company, part of Qwen-Audio-4's post-training was completed on T-Head's Zhenwu 810 accelerators, pitched as comparable in overall performance to Nvidia's H20; Alibaba says a single card processed 4.65 million tokens and 60 hours of speech per hour, but did not disclose what share of the family's total compute ran on the chips.

All three models are API-only. Qwen Cloud lists them in its Singapore and Beijing regions - and, for the recorded-audio ASR model, in Frankfurt under the European Union deployment scope - with regional pricing: Live is listed at $0.039 per active minute and half that in standby, TTS at $0.2 per 10,000 characters, and ASR at about $1.08 per transcribed hour. Availability was still moving at publication time: some launch-day coverage noted the TTS model was absent from Alibaba Cloud's international model list and tagged as not yet available in the United States, while Qwen described the family as globally available; no open-weight release or technical report had appeared as of 31 December 2026.

## Caveats

The family was announced through the Qwen team's post on X (reported as timestamped 31 December 2026, 03:00 UTC) and the Qwen Cloud and Alibaba Cloud Model Studio product pages; the Qwen Cloud model pages were fetched directly on 31 December 2026, while the X announcement itself was not fetched and its contents are quoted via the corroborating technology press listed in Sources. Release dating differs slightly between sources: Alibaba Cloud's release notes and most reports date the addition of the models to 30 December 2026, while the X post carries a 31 December UTC timestamp. The FDB comparison, the DRAMA-Eval figures, the 42.2% error-rate reduction and the Zhenwu training-compute details are vendor claims reported as such; the Artificial Analysis rankings are the one independently operated scoreboard cited, and its top English placement succeeds the company's own previous model. Regional pricing and availability were verified only for the international (QwenCloud) region on 31 December 2026 and may differ by region or change.

## Sources

- [Qwen Cloud: Qwen-Audio-4-TTS model page](https://www.qwencloud.com/models/qwen-audio-4-tts): fetched 31 December 2026 - the model description (voice identity/style separation, cloning modes, duration and emphasis control) and the $0.2-per-10,000-characters pricing, 1M context and 180 RPM limits
- [Qwen Cloud: Qwen-Audio-4-Live model page](https://www.qwencloud.com/models/qwen-audio-4-live): fetched 31 December 2026 - the "natively full-duplex" description, low-latency interaction and agentic task-execution claims
- [Qwen Cloud: Qwen-Audio-4-ASR model page](https://www.qwencloud.com/models/qwen-audio-4-asr): fetched 31 December 2026 - the speaker-diarized transcription description, timestamps and multilingual positioning
- [Alibaba Qwen on X: Qwen-Audio-4 series announcement (reported 31 December 2026, 03:00 UTC)]: the primary announcement - not fetched directly; contents quoted via the coverage below, linking to the three Qwen Cloud model pages
- [Alibaba Cloud Model Studio release notes (30 December 2026)]: the date the models were added to the platform, as quoted via The Neural Feed's summary of the changelog
- [MLQ: "Alibaba's Qwen-Audio-4 tops speech leaderboard, trained partly on own chips" (30 December 2026)](https://mlq.ai/news/alibabas-qwen-audio-4-tops-speech-leaderboard-trained-partly-on-own-chips): the T-Head Zhenwu 810 post-training detail, the Artificial Analysis Elo table and the IT Home/TechNode-sourced launch facts
- [TechNode and IT Home launch coverage (30 December 2026)]: the full-duplex Live architecture and the chip detail, as cited by the corroborating coverage above; not fetched directly
- [NeuralBrew: "Qwen-Audio-4: Alibaba tops Artificial Analysis rankings for speech synthesis and transcription, API only" (31 December 2026)](https://neuralbrew.ai/en/articles/2026/12/qwen-audio-4-alibaba-tts-asr-live-artificial-analysis-pricing): the Provider Voice and Controlled Voice board details, the Mandarin placement and the international-availability timeline
- [Operator Insider: "Alibaba's Qwen-Audio-4 tops English voice boards, with a Beijing asterisk" (30 December 2026)](https://operatorinsider.com/story/alibaba-qwen-audio-4-voice-models-top-english-speech-boards): the availability caveat (international listing absent on launch day, US availability unconfirmed) and the pricing detail
- [AccessAllGPT: "Alibaba releases four Qwen-Audio-4 speech APIs" (31 December 2026)](https://accessallgpt.com/research/alibaba-qwen-audio-4-speech-api-pricing): the four API identifiers, regional listings (Singapore, Beijing, Frankfurt) and the standby-rate and invitation-only speaker-label details

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).