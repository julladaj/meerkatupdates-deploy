---
title: "Thinking Machines opens a limited preview of Inkling Interaction, its real-time voice, video and screen-sharing model"
date: 2026-12-18T08:32:25+07:00
lastmod: 2026-12-18T08:32:25+07:00
categories: ["AI"]
tags: ["Thinking Machines Lab", "Mira Murati", "Inkling Interaction", "real-time AI", "full-duplex", "voice model", "interaction model", "playground"]
description: "Thinking Machines Lab, the AI startup founded by former OpenAI CTO Mira Murati, has opened a limited public preview of Inkling Interaction, a real-time model that listens, speaks and watches video and shared screens at the same time and decides from context whether to jump in or stay quiet. People in the United States who are 18 or older can try it for free in a web playground, with up to 15 sessions a day of up to six minutes each. Developers can join a waitlist for the Interaction API."
summary: "The company says Inkling Interaction comes from the Inkling 2 family, with about 410 billion total parameters and about 11.6 billion active, and that a fork-based decoding mechanism lets it run background agent tasks in parallel with the live conversation. On Artificial Analysis's speech-to-speech index the company reports 86.9 standalone, rising to 87.4 with an in-house Inkling 2 backend, against 86.6 for Google's Gemini 4 Live. The company is explicit about limits: it often waits for the user to finish speaking, the playground checks video only once per second, and it can hallucinate text that is only roughly legible."
images: ["images/thinking-machines-inkling-interaction-preview-480.webp", "images/thinking-machines-inkling-interaction-preview-800.webp", "images/thinking-machines-inkling-interaction-preview-900.webp"]
image_credit:
  description: "News illustration from thinkingmachines.ai: original image from the source article page"
  credit: "Original image: thinkingmachines.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with thinkingmachines.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://thinkingmachines.ai/news/inkling-interaction/"
---

Thinking Machines Lab, the AI startup led by former OpenAI CTO Mira Murati, has released a limited public preview of Inkling Interaction, the real-time interaction model it promised back in May, according to the company's announcement of December 17, 2026. The model listens and responds at the same time, runs continuously, and decides based on context whether to jump into a conversation or keep quiet.

## What it does

Inkling Interaction handles voice, video and screen sharing in one continuous stream. The company describes two design goals: intelligence in the interaction itself, meaning the model is always on and follows what the user is seeing, saying and doing, and parallel output, meaning the model forks off separate streams for agent tasks and merges each result back into the main conversation. It can search, show and build while staying fully present and engaged.

Demo scenarios published with the announcement include a tutor built by the learning platform Brilliant that interrupts and redirects a student working through a math equation, an assistant for clinician Abridge that briefs before a visit and then stays quiet while notes are taken, turning a spoken idea into a chart, a 3D model and a web page at once, controlling a small robot through real-time MCP tool calls, walking a user through a Mac setting one step at a time from a shared screen, and co-writing a song with live suggestions.

## How it is built

The company says Inkling Interaction is a model from the Inkling 2 family with about 410 billion total and about 11.6 billion active parameters, up from the 276 billion-parameter preview shown in May. It uses a Perception Encoder for visual tokenization and encoder-free audio tokenization with dMel, and halved the audio token rate from 20Hz to 10Hz to make inference cheaper and train on more audio. Full-duplex training data grew fourfold to 400 billion tokens, followed by 500 billion tokens of long-context mid-training spanning video conversation, STEM corpora, agents and multilingual conversation.

A new fork-based mechanism lets the model carry out agentic tasks asynchronously: it spends one token to write a tool call, a fork of the same model writes the call, the branch runs while the main stream keeps listening and speaking, and results merge back when they arrive. The company also added asynchronous context compaction for long sessions and contributed forking and decoding extensions to SGLang. The playground runs the model with Inkling 2 Small (594 billion total parameters, low reasoning effort) as its backend.

## Benchmarks

By the company's own figures, Inkling Interaction scores 86.9 on Artificial Analysis's speech-to-speech index standalone, and 87.4 with an in-house Inkling 2 backend at medium reasoning, against 86.6 for Google's Gemini 4 Live, 83.6 for GPT-Live-1 plus Astra at medium thinking and 85.5 for Grok Voice 3. It reports 78.9 standalone and 88.4 with the backend on the tau-Voice 2.0 voice-agent benchmark, 97.7 and 99.1 on Big Bench Audio, and top marks on several live video and interaction benchmarks including QIVD at 80.9 and ProactiveQA at 52.3, though Gemini 4 Live edges it on Omni-Interactive at 62.0 to 61.2. On live translation the company says the model has the shortest delay of any model it tested. TechCrunch, citing Artificial Analysis measurements, notes the model is a little slower to start speaking, about 0.55 seconds versus 0.41 for Gemini 4 Live.

## Access, safety and limits

The free playground is available in the United States to anyone 18 or older with a verified payment method (a hold may appear but no charge), with up to 15 sessions a day of up to six minutes, voice, camera and tools included, and the camera off by default. Sessions are recorded and stored for trust and safety purposes and may be reviewed, but the company says it does not use playground sessions to train its models. Artifacts created in the preview last only for the session. Developers can join an Interaction API waitlist; the API is in preview for a small group of design partners and the company plans to open it to everyone in the coming months.

The company says the model was trained with safeguards, uses a fixed set of reference voices and is not designed to impersonate a real person's voice, and underwent red teaming focused on audio and video risks. It also lists honest limitations: the model often waits until the user stops talking before starting tasks, it can struggle with long chains of dependent tool calls in standalone mode, the playground checks video only once per second and can miss fast movement, and it may hallucinate text that is only roughly legible.

## Company context

TechCrunch reports, citing a Wired interview with Murati published the same week, that the company is raising money at a valuation of about 40 billion dollars, below the 50 billion it was reportedly targeting earlier, and that several co-founders have left this year, departures Murati described as very painful. The article also notes that Murati is portrayed by actress Monica Barbaro in the film Artificial, about the 2023 OpenAI turmoil. The May 2026 promise the company is now fulfilling covered a limited preview within months and larger models by the end of the year.

## Caveats

- All benchmark figures are the company's own, drawn from its announcement; some competitor scores were measured by Thinking Machines itself through public APIs, as marked in the company's tables.
- The announcement carries no publish time; the date used here is December 18, 2026 at 08:32 Bangkok time, the TechCrunch report time (01:32 UTC, December 18).
- The 40 billion dollar valuation is Wired's reporting via TechCrunch, not a company confirmation.

## Sources

- [Thinking Machines: Introducing Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/): fetched in full; primary, December 17, 2026; the full model description, architecture and parameter counts, training data scales, fork-based parallel decoding, benchmarks with competitor table, limitations, safety and staged-release details, playground and API access terms, demo descriptions
- [TechCrunch: Thinking Machines launches its real-time AI model in limited preview](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/): fetched in full; December 17, 2026, 5:32 PM PST, by Connie Loizos; the preview release, the 410B versus 276B comparison, the 0.55s versus 0.41s latency note, the Wired valuation and co-founder context, the Artificial film
- [Wired: Mira Murati talks OpenAI, intelligent machines and Artificial movie](https://www.wired.com/story/mira-murati-talks-openai-intelligent-machines-and-artificial-movie/): linked from the TechCrunch report; not fetched directly this run
- [Inkling Interaction playground](https://playground.thinkingmachines.ai/) and [Interaction API waitlist](https://playground.thinkingmachines.ai/api-access): linked from the announcement; access pages, not fetched
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).