---
title: "Google announces Gemini Live 1 and Gemini Live Duplex 1, real-time voice models that see, listen and talk at the same time"
date: 2026-12-18T09:00:00+07:00
lastmod: 2026-12-18T09:00:00+07:00
images: ["images/gemini-live-duplex-1-realtime-voice-480.webp", "images/gemini-live-duplex-1-realtime-voice-800.webp", "images/gemini-live-duplex-1-realtime-voice-900.webp"]
image_credit:
  description: "News illustration from blog.google: original image from the source article page"
  credit: "Original image: blog.google (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with blog.google"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/"
categories: ["AI"]
tags: ["Google", "Google DeepMind", "Gemini", "voice AI", "full-duplex", "SynthID"]
description: "Google announced Gemini Live 1 and Gemini Live Duplex 1 on December 16, 2026, two models for real-time audio and video conversation. Duplex 1 is Google's first full-duplex model, able to see, listen and talk at once, while Live 1 is the production voice model for agents across 70+ languages. Both are available in Google AI Studio and the Live Interactions API, and Live 1 is rolling out in the Gemini app."
summary: "The announcement, written by Slav Petrov, VP of Research at Google DeepMind, and Tara Sainath, Distinguished Research Scientist, says Duplex 1 shares the conversational floor: it listens with short cues like 'mm-hmm', interjects to catch mistakes, and keeps watching the camera or screen even while it speaks. Live 1 raises task completion on Sierra Tau-Bench 3.0 Voice to 88.0% from 79.2% and powers an update to Gemini Live in the mobile app. Google says Duplex 1 debuts at #1 on the Artificial Analysis Speech-to-Speech Index, both models lead Hume's Real World VoiceEQ leaderboard, and every generated audio stream carries an imperceptible SynthID watermark."
---

Google has announced Gemini Live 1 and Gemini Live Duplex 1, two models for natural, real-time audio and video conversation, in a blog post published December 16, 2026 by Google DeepMind. The post is written by Slav Petrov, Vice President of Research at Google DeepMind, and Tara Sainath, Distinguished Research Scientist, on behalf of the Gemini audio and vision areas.

## The two models

Both models share an upgraded foundation from Google's Gemini 4 Live model, with warmer, more natural and expressive voices and real-time video and screen understanding. Both also adopt the naming system Google introduced with Gemini Transcribe 1.

Gemini Live 1 is the production-grade model, built to power voice agents at global scale across 70+ languages and 2000+ voices. Google says it completes multilingual tasks better and narrates more smoothly while thinking and executing multi-step tool calls, avoiding repetitive filler phrases. On Sierra Tau-Bench 3.0 Voice, a test of voice-agent task completion, Google reports 88.0%, up from 79.2% for the previous model. Live 1 also powers a major update to Gemini Live in the Gemini mobile app, where conversations are more fluid and tasks can continue in the background, including finishing a job after the user hangs up.

Gemini Live Duplex 1 is Google's first full-duplex model: it can see, listen and talk at the same time. Instead of rigid turn-taking, it shares the conversational floor. It offers brief listening cues like "mm-hmm" or "right" while you speak, lets you pause mid-sentence or think aloud without cutting it off, and can interject mid-thought to catch a mistake or push back in a live debate. It is primarily optimized for English and supports 2000+ voices. Under the hood, Duplex 1 weaves incoming audio, live video and its own speech into a single continuous stream, so it keeps watching the camera or screen even while it speaks.

## Benchmarks and availability

On the Artificial Analysis Speech-to-Speech Index, which measures audio dialogue models across task completion, reasoning and human preference, Google says Gemini Live Duplex 1 debuts at #1 overall and Gemini Live 1 climbs to #3. Duplex 1 also leads Full-Duplex-Bench v1.5, which measures interruptions, listening cues and background chatter, with an 88.4% average, and both models lead Hume's Real World VoiceEQ leaderboard. Google is also introducing LiveAV-Bench, a new benchmark for real-time audio-visual conversation, with a research paper.

Both models are available today in Google AI Studio and through the Live Interactions API over WebRTC and WebSocket, with async tool calling and Google Search grounding. Gemini Live 1 is available in the Gemini API and rolling out in the Gemini app on mobile. Google says developer platforms including Agora, Fishjam, LiveKit, Pipecat, Stream Agents and Vercel integrate the API. Both models support implicit context caching with a 95% discount on cached input tokens.

TSN, citing the Duplex 1 model card, reports the model is primarily based on Gemini 3 Pro with extended capabilities from Gemini 4 Hydrogen, and accepts continuous streaming audio and video with a context window of up to 64,000 tokens.

## Safety

Google says it adapted its safety evaluations and guardrails for continuous audio-visual interaction, and every audio stream from both models carries an imperceptible SynthID watermark so AI-generated speech stays detectable. Model cards for both models were published the same day.

## Caveats

The benchmark figures are Google's own claims, repeated by outlets citing the announcement. Duplex 1 is developer-only for now; Google has not said when or whether it will reach the consumer app. Availability varies, and some features require setup or subscription, per the announcement's footnote.

## Sources

- [Google blog: Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1 (December 16, 2026, Slav Petrov and Tara Sainath)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/): the primary source, fetched and verified in full, including all quotes, benchmark claims and availability details
- [Gemini Live Duplex 1 model card](https://deepmind.google/models/model-cards/gemini-live-duplex-1) and [Gemini Live 1 model card](https://deepmind.google/models/model-cards/gemini-live-1): linked from the announcement
- [9to5Google: Google launches 'Gemini Live 1' just 14 days after last audio model (December 16, 2026)](https://9to5google.com/2026/12/16/gemini-live-duplex-1/): verified via the search index; corroborating coverage
- [120Hertz: Google launches Gemini Live 1 and a full duplex voice model (December 17, 2026)](https://120hertz.com/gemini-live-1-gemini-live-duplex-1-full-duplex-voice-model-ai-studio-app-rollout-pricing/): verified via the search index; notes Duplex 1 is developer-only for now
- [TSN: Gemini Live Duplex 1 and Gemini Live 1 From Google (December 17, 2026)](https://tsnmedia.org/gemini-live-duplex-1/): verified via the search index; reports the model card details

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).