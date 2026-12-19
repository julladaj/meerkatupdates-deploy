---
title: "Meta has opened Muse Realtime Voice, the speech-to-speech model that powers voice in its Muse assistant, to developers through the Meta Model API at two cents a minute"
date: 2026-12-18T17:00:00+07:00
lastmod: 2026-12-18T17:00:00+07:00
images: ["images/meta-muse-realtime-voice-developers-480.webp", "images/meta-muse-realtime-voice-developers-800.webp", "images/meta-muse-realtime-voice-developers-900.webp"]
image_credit:
  description: "News illustration from research.meta.ai: original image from the source article page"
  credit: "Original image: research.meta.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with research.meta.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://research.meta.ai/blog/muse-realtime-voice"
categories: ["AI"]
tags: ["Meta", "Muse Realtime Voice", "speech-to-speech", "voice model", "Meta Model API", "Muse", "LiveKit", "Pipecat"]
description: "Meta says Muse Realtime Voice, the model behind voice conversations in its Muse assistant, is now available to developers via the Meta Model API and partners LiveKit and Pipecat, priced at $0.02 per minute of session time, with more than 200 voices and a delegation design that keeps a conversation going while another model does the work."
summary: "Meta reports the model scored 87 on the Artificial Analysis Speech-to-Speech Index at $1.41 per hour of input audio, which Meta frames as top-tier performance at a lower cost than rivals; the benchmark figures are Meta's own and the competitor comparisons come from a public leaderboard snapshot."
---

Meta has opened Muse Realtime Voice to outside developers. The model, which Meta says already powers voice conversations in its Muse assistant, is now available through the Meta Model API and through the partners LiveKit and Pipecat, according to Meta's AI research blog post of December 17, 2026.

Muse Realtime Voice is a speech-to-speech model. That means it takes spoken input and produces spoken output directly, rather than converting speech to text, generating a text reply, and then converting that back to speech. Meta says it starts replying in a few hundred milliseconds and is built for what the company calls agentic voice tasks, where the model also has to decide when to hand work off to another system.

## What the model does

The central design choice is delegation. When a request needs a lookup, deeper reasoning or an action, such as checking fare rules or planning a multi-step task, Muse Realtime Voice passes that work to a text backend while it keeps talking to the user. Meta describes two modes. In client-side delegation, the developer's own agent does the work inside the app. In server-side delegation, a Muse text model runs the tools through the Responses API. Either way, the conversation continues while the task runs in the background, and results come back between turns so the model does not talk over the user.

Meta says the model also performs simple reasoning before it speaks, which the company says improved reasoning, long-context instruction following and multilingual reasoning in research experiments. Developers can choose from more than 200 preset voices, set a personality and speaking style through instructions, carry earlier conversation history into a new session, and set how long the model waits after a user stops talking, with options from 200 to 1,000 milliseconds, trading faster answers against room for mid-thought pauses.

## Languages, pricing and availability

Meta says the model was trained on more than 70 languages, of which 11 are extensively verified and recommended for the initial release: English, Spanish, French, German, Italian, Portuguese, Mandarin, Japanese, Korean, Hindi and Malay.

The model is listed as muse-realtime-voice-1.0 and is billed at $0.02 per minute of connected session time, metered per second from the moment a session connects, with sessions running up to 60 minutes. Reasoning tokens are billed separately when the model delegates work to another model. Meta's pricing terms state that Standard mode is the only option and that customer content is not used to train Meta models.

## The benchmark claim

Meta points to the Artificial Analysis Speech-to-Speech Index, which averages four evaluations including Big Bench Audio and tau-Voice 2.0. Using the Muse Ember 1.0 Max backend, Meta says Muse Realtime Voice scored 87 at a cost of $1.41 per hour of input audio, broken down as $1.20 for voice plus $0.21 for Ember 1.0 tokens.

On that index, Meta's figures place Muse Realtime Voice level with Google's Gemini 4 Live (High) at 87, and behind Gemini Live Duplex 1 at 91, Phonic 1.1 at 90 and Gemini Live 1 at 90, while ahead of Grok Voice 3.0 at 86 and OpenAI's GPT-Live-1 (Astra, medium) at 84. Meta notes the score came from a private Artificial Analysis evaluation, and that the competitor baselines come from the public Artificial Analysis leaderboard as of December 16, 2026. Meta also reports the model on EVA-Bench and tau-Voice 2.0.

## Caveats

The performance and cost figures are Meta's own, drawn from a private Artificial Analysis evaluation, and the comparison against rivals uses a public leaderboard snapshot rather than a side-by-side test. Meta's framing of "top-tier performance at a lower cost" is the company's characterization. The model is a new entry in a crowded voice-model market that already includes Google's Gemini Live models and OpenAI's GPT-Live and GPT-Realtime models. Meta says Muse Realtime Voice already handles millions of conversations in the Muse app, but that is a Meta-reported figure.

## Sources

- [Meta AI research blog: Introducing Muse Realtime Voice](https://research.meta.ai/blog/muse-realtime-voice): fetched in full; primary source, including the delegation design, fast-thinking section, customization options, languages, the Artificial Analysis index and cost table, and the benchmark notes
- [Meta for Developers blog: Muse Realtime Voice: Give a voice to your agent](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice): the developer-facing announcement, including client-side and server-side delegation and the $0.02 per minute price; verified via the search index
- [TechCrunch: Meta's Muse wants to be the voice of your app](https://techcrunch.com/2026/12/17/metas-muse-wants-to-be-the-voice-of-your-app/): independent coverage; verified via the search index
- [SiliconANGLE: Meta launches Muse Realtime Voice speech model](https://siliconangle.com/2026/12/17/meta-launches-muse-realtime-voice-speech-model/): independent coverage; verified via the search index
- [9to5Mac: Meta opens Muse Realtime Voice to developers](https://9to5mac.com/2026/12/17/meta-muse-realtime-voice-developers/): independent coverage, including the CarPlay and Apple Watch context and the pricing; verified via the search index
- [AI Chat Daily: Meta opens Muse Realtime Voice to developers at 2 cents a minute](https://www.aichatdaily.com/ai-models/meta-opens-muse-realtime-voice-developers-2-cents): details on the WebSocket session, per-second billing, the 60-minute limit and the Cosmos inference platform; verified via the search index
- [Unite.AI: Meta Opens Muse Realtime Voice to Developers Through Model API](https://www.unite.ai/meta-opens-muse-realtime-voice-to-developers-through-model-api/): details on delegation being off by default and the browser/mobile relay requirement; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).