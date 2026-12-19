---
title: "Google launches Gemini Helium, a fast and efficient model aimed at high-volume coding and agent work"
date: 2026-12-18T23:40:00+07:00
lastmod: 2026-12-18T23:40:00+07:00
categories: ["AI"]
tags: ["Gemini", "Google DeepMind", "Helium", "Hydrogen", "coding models", "AI agents", "model pricing", "Google Workspace"]
description: "Google introduced Gemini Helium on December 18, 2026, a model it positions for high-volume workloads, parallel subagents and complex everyday tasks, replacing Gemini Hydrogen as the low-end option in the Gemini app. Google says Helium matches Hydrogen's top intelligence score at its default thinking setting while using over 40 percent fewer output tokens, and that internal live coding tests show estimated costs 20 to 30 percent lower at medium thinking. It is priced at $1.50 per million input tokens and $7.50 per million output tokens with a 1 million token context window, and it rolled out the same day across the Gemini API, Google AI Studio, Google Antigravity, the Gemini app and AI Mode in Google Search for AI Pro and Ultra subscribers."
summary: "The announcement, written by Koray Kavukcuoglu, SVP of Google DeepMind and chief AI architect at Google, reports a 52.0 percent score on Zapier's AutomationBench v1.5, a 55 on the Artificial Analysis Intelligence Index v5.1 at xhigh thinking (up from 50 for Hydrogen), and 74.3 percent on Agents' Last Exam. Helium is the default model for the new Gemini agent that launched earlier in the week, and it is rolling out in Google Workspace features in Docs, Sheets, Slides and Apps Script. Google also reports safety results: on Gray Swan's updated indirect prompt injection benchmark, 1.3 percent of attacks succeeded versus 3.7 percent for Hydrogen."
images: ["images/gemini-helium-fast-efficient-model-480.webp", "images/gemini-helium-fast-efficient-model-800.webp", "images/gemini-helium-fast-efficient-model-900.webp"]
image_credit:
  description: "News illustration from blog.google: original image from the source article page"
  credit: "Original image: blog.google (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with blog.google"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
---

Google has launched Gemini Helium, a new AI model it describes as bringing best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents and complex everyday tasks. The announcement, published December 18, 2026 on the Google blog by Koray Kavukcuoglu, SVP of Google DeepMind and chief AI architect at Google, positions Helium as the successor to Gemini Hydrogen in Google's fast, low-cost tier and rolls it out the same day across developer, enterprise and consumer surfaces.

## What Google claims versus Hydrogen

Compared with Gemini Hydrogen, Google says Helium delivers stronger performance with lower latency and cost. At its default thinking setting, Helium matches Hydrogen's top intelligence score while using over 40 percent fewer output tokens. In internal live coding tests, the company says estimated costs run 20 to 30 percent lower at medium thinking, and coding turns complete up to two times faster at the xhigh thinking level.

On benchmarks quoted in the announcement, Helium scores 52.0 percent on Zapier's refreshed AutomationBench v1.5, which the company says puts it ahead of some larger frontier models on multi-step business workflows. It reaches 55 on the updated Artificial Analysis Intelligence Index v5.1 at xhigh thinking, up from 50 for Hydrogen and behind only larger frontier models. On Agents' Last Exam it scores 74.3 percent, up from 67.3 percent for Hydrogen, and on GraphWalks, a long-context evaluation across 256k to 1M tokens, it scores 86.8 percent versus 58.5 percent.

## Coding, agents and discipline

Helium is built for high-frequency workflows: scoped edits, bug fixes, backend pull requests, UI iteration and codebase investigations. On Arena's Code Arena: WebDev leaderboard it climbs 56 points over Hydrogen, to 1,755 versus 1,699, and becomes the fastest model in the top 10. Google says Helium also works as a parallel subagent, running research, file lookups and implementation tasks while a larger model such as Gemini Neon plans and coordinates harder work.

The company lists behavioral gains from internal evaluations: unrequested actions cut by more than half, fabricated claims nearly halved, repeat file reads down 54 percent, and developers cancelling or reverting its edits 40 percent less often. On SWE-sweep, which measures repository-wide bug discovery and fixing, Helium scores 9.1 percent versus 5.3 percent for Hydrogen at xhigh with the mini-SWE harness, and 18.9 percent versus 13.5 percent with the Antigravity CLI harness using parallel subagents. On Arena's Agent Arena Index at xhigh, Helium scores 1,284 versus 1,265 for Hydrogen while finishing tasks in 43 percent less median time at a 17 percent lower median cost per task, which Google puts at $1.25 versus $2.42.

Helium is also the default model for the new Gemini agent that launched earlier this week in the Gemini app, handling multi-step to-dos in one continuous conversation.

## Price, context window and where it runs

Helium is priced at $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million token context window. Crypto Briefing, which reported the launch the same day, notes the pricing matches Hydrogen's and that batch processing costs 50 percent less. The model string in the Gemini API is gemini-helium, added to the API release notes on December 18, 2026.

Availability from December 18: the Gemini API, Google AI Studio, Google Antigravity, Gemini for business, and the Gemini app for all users, with free personal accounts reaching Helium through auto model selection when it fits the prompt. AI Pro and Ultra subscribers get it in AI Mode in Google Search. A separate Google Workspace updates post the same day says Helium is rolling out in the Gemini app and in select Gemini-powered features in Google Docs, Sheets, Slides and the Apps Script IDE, with an extended rollout for the Workspace features starting December 18, 2026.

## Safety results

Google says Helium builds on its Gemini model safety and security stack. On Gray Swan's biological red-teaming evaluation it cut successful attacks by about three times compared with Hydrogen while refusing benign graduate-level science queries less often, 3.9 percent versus 6.3 percent. In internal evaluations it tried to work around restrictions half as often, took coding shortcuts on 1.2 percent of tasks versus 3.2 percent, and took a misaligned action in fewer than 1 in 1,000 multi-step agent runs. On Gray Swan's updated Indirect Prompt Injection Benchmark 2.0, 1.3 percent of the 15 attack attempts succeeded, versus 3.7 percent for Hydrogen and 3.1 to 9.0 percent for competing models in its class.

## Caveats

- The Google blog post carries the date December 18, 2026 without a publish time; the timestamp used here, 23:40 +07:00, is the earliest report verified during this run (Crypto Briefing, 11:40 EST), not a confirmed announcement time.
- Benchmark figures are Google's own or from the cited third-party leaderboards as quoted in the announcement; several internal tests were not independently reproduced in this run.
- Crypto Briefing describes Helium as replacing Gemini 4 Hydrogen, which launched in November 2026; the Google blog does not give Hydrogen's launch date.

## Sources

- [Google blog: Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/): fetched in full; December 18, 2026, by Koray Kavukcuoglu; primary source for the positioning, all benchmark figures, pricing, context window, availability list, safety results and the Gemini agent default
- [Google Workspace Updates: Introducing Gemini Helium in Google Workspace](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html): fetched in full; December 18, 2026; the Workspace rollout, affected features (Docs co-editing, Sheets building, Slides generation, Apps Script IDE) and rollout pace
- [Crypto Briefing: Google prices Gemini Helium at $1.50 per million input tokens](https://cryptobriefing.com/google-gemini-helium-pricing-launch): fetched in full; December 18, 2026, 11:40 EST, by John Chen; same-price claim versus Hydrogen, 50 percent cheaper batch processing, parallel subagents, text/image/video/audio inputs and the gemini-helium model string context
- [Gemini API release notes](https://aistudio.google.com/docs/changelog): December 18, 2026 entry adds Gemini Helium (gemini-helium); via search index this run
- [CNBC: Google launches Gemini Helium AI model that can cut coding costs](https://cnbc.com/2026/12/18/google-gemini-helium-ai-model.html): December 18, 2026; the 20 to 30 percent coding-cost claim and the year-end launch context via search index this run

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).