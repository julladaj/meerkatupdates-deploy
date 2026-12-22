---
title: "OpenRouter has launched Verified ZDR, a new zero-data-retention tier that routes AI requests only to providers passing independent quarterly audits or a stringent vendor security assessment, across 127 models on the first day and free on every plan, as part of a wider push to canary-test and audit the inference supply chain and offer hardware-enclave TEE endpoints"
date: 2026-12-21T07:00:00+07:00
lastmod: 2026-12-21T07:00:00+07:00
draft: false
images: ["images/openrouter-verified-zdr-zero-data-retention-480.webp", "images/openrouter-verified-zdr-zero-data-retention-800.webp", "images/openrouter-verified-zdr-zero-data-retention-900.webp"]
image_credit:
  description: "News illustration from openrouter.ai: original image from the source article page"
  credit: "Original image: openrouter.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with openrouter.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://openrouter.ai/blog/announcements/verified-zdr/"
categories: ["AI"]
tags: ["OpenRouter", "Verified ZDR", "Zero Data Retention", "AI infrastructure", "data privacy", "AI inference", "OpenAI", "Amazon Bedrock", "trusted execution environment"]
description: "OpenRouter has launched Verified ZDR, a zero-data-retention tier that sends AI requests only to providers passing independent quarterly audits or a stringent vendor security assessment, across 127 models on day one and free on every plan, alongside canary testing, fingerprinting, four provider tiers and hardware-enclave TEE endpoints."
summary: "The AI model router OpenRouter has introduced Verified ZDR, a higher zero-data-retention bar that sends requests only to providers passing a quarterly independent audit, with Modal first, or a stringent vendor security assessment, with Google Vertex, Amazon Bedrock and OpenAI. The launch, part of OpenRouter's December 21 inference-security push, also brings canary probes and fingerprinting across 1,436 endpoints, four provider tiers effective December 24, and TEE endpoints for 16 models, all free on every plan."
---

OpenRouter, the API router that forwards AI requests to a network of model providers, has launched Verified ZDR, a new tier of zero data retention that sends a request only to providers meeting a higher bar than its standard zero-data-retention requirement. The setting is available across 127 models on the first day and is free on every plan. It is the headline of a wider December 21 push by OpenRouter to test and audit the inference supply chain, alongside canary probes, model fingerprinting, four provider tiers and hardware-enclave trusted execution environment endpoints.

## What Verified ZDR adds

A standard zero-data-retention agreement is a contractual promise that a provider will not keep your data. OpenRouter says agreements matter, but they only tell you what a provider promised, not what its systems actually do. A prompt sent through OpenRouter passes through a provider's load balancers, gateways, proxies, inference engines and monitoring stack before a response comes back, and any one of those can keep a copy: an access log left on, a debug mode, a crash dump, a cache that never expires, or a mirroring feature. A provider can attest to zero data retention in good faith and still retain data by accident. Verified ZDR adds requirements on top of the zero-data-retention agreement, and every endpoint shows exactly which requirements it meets.

Providers qualify in one of two ways. A provider can pass a quarterly independent audit against OpenRouter's zero-data-retention definition; Modal is the first provider to do so. Major cloud platforms and first-party labs, which generally do not open their serving code to outside audits, can instead qualify by passing a stringent vendor security assessment; OpenRouter points to Stripe's assessment for that route and lists Google Vertex, Amazon Bedrock and OpenAI as qualifying through it.

## The audit program

The audits are run by a short list of approved security firms that partner with OpenRouter, and new firms are added only with OpenRouter security approval. Every provider must be re-audited every three months to keep the flag, because an audit is a snapshot of a system at a point in time and systems change. Every engagement tests against the same OpenRouter definition, so an audit means the same thing no matter which auditor did the work. Providers pay the auditor directly; OpenRouter collects no audit or listing fee, and you cannot buy Verified status from it. The auditor sends the full report to OpenRouter at the same time it goes to the provider, so findings reach OpenRouter unedited. Auditors must disclose any other paid relationship with the provider, such as consulting or penetration testing, in the previous 24 months. Verified ZDR is optional and sits on top of zero-data-retention agreements; providers keep their Standard ZDR label without an audit.

## What zero data retention means

For traffic routed by OpenRouter, a provider meets the definition when prompts, completions, images, files and tool inputs and outputs are not written to persistent storage, including disk, object storage, databases, data warehouses and backups. Content is not written to logs, traces, metrics, error reports, crash dumps or observability tools, including third-party ones. Content held in memory or caches, including prompt and key-value caches, lives only as long as needed to serve the request. Content is not used for training, evaluation, fine-tuning or human review. Content is not sent to any party that has not been disclosed to OpenRouter. Any allowed exception, such as legally required abuse retention, is listed explicitly with its retention period and shown on the endpoint.

## What auditors check

An audit is an evidence-based review of the provider's full inference request path, primarily through source code review, backed by a review of infrastructure and live cloud configuration. It starts with scoping and policy review, then maps each request end to end from the edge through load balancers, gateways, proxies and internal services to the inference engine and back, inventorying every component that sees user data. At the component level, auditors identify every path by which user data or anything derived from it could leave process memory: application, access and debug logging; error and crash reporting; databases, caches, queues and object storage; metrics, traces and telemetry; copies to other services such as mirroring, replay, analytics, evaluation or training pipelines; derived data such as hashes, fingerprints, embeddings and token counts; and runtime features that can persist memory or disk state. Configuration and infrastructure manifests are reviewed with read-only cloud access to confirm the deployed state matches the code, and no customer data is accessed. Where code alone cannot settle a question, auditors request targeted evidence and can send unique, non-sensitive canary values through the system. Every component is rated Compliant, Non-Compliant or Not Determined, with the evidence and any recommended fix. Auditors deliver a full report to OpenRouter and the provider, a public summary, and a signed attestation of pass or fail.

## The testing layer: canaries and fingerprinting

Because a canary test cannot prove that prompts were actually deleted, and only an auditor with access to a provider's systems can check that, OpenRouter also runs continuous testing. It sends scheduled canary probes across every endpoint it routes to, zero data retention or not: 1,436 endpoints across 88 providers, including all of them on the public zero-data-retention list. Each probe is pinned to a single endpoint and embeds freshly minted, single-use traps, such as zero-privilege credentials or unique links, inside ordinary traffic. If a provider honors zero data retention, the prompt is gone and the traps stay quiet. Delivered traps stay active after the request ends, so a prompt pulled from a log, cache or backup days later still triggers them, and every hit maps back to the exact endpoint that received the prompt. Separately, OpenRouter runs fingerprinting probes, which never touch customer traffic, to check that each endpoint serves the model and checkpoint it advertises and is not quietly swapping models, forwarding requests to another company or replaying cached completions.

## Four provider tiers

Every provider now sits in one of four tiers, and the tiers take effect on December 24. Provisional is a new or unverified provider whose retention and training policies show as Unknown; it is never zero data retention, is excluded from the default router and is off unless you opt in. Safety Retention is a provider that may keep prompts and responses, but only to detect, investigate and prevent abuse, and never to train; you choose whether your zero-data-retention requests can use it. Standard ZDR is self-attested, where the provider has attested to not retain or train on your prompts and outputs, and is tested continuously with canaries and fingerprinting. Verified ZDR is everything required for Standard ZDR plus a quarterly independent audit or a passed vendor security assessment. The providers page also lists each provider's subprocessor regions, data center regions, the date of its last penetration test and its SOC 2 and ISO 27001 status.

## TEE endpoints

For prompts that cannot be exposed to anyone, such as source code, customer records or unreleased plans, OpenRouter also offers trusted execution environment endpoints. The model runs inside a sealed area of the provider's hardware that the provider's own staff and software cannot read, so the prompt is never available to keep. Sixteen models have a TEE endpoint today, from NEAR AI, Cohere, Tinfoil and Chutes, with Confidential AI coming soon. You add :tee to a model slug or set the provider.tee option. OpenRouter encrypts each request to a key held inside the enclave and does not store its content; before using the key it checks the enclave's attestation, a report signed by the hardware itself, and re-checks every enclave every few minutes, stopping any key not re-verified within the hour. A TEE request never falls back to a regular endpoint; if no TEE endpoint is available, the request fails with a 404. Sacha Servan-Schreiber, co-founder of Tinfoil, said people should be able to use AI models without giving up their privacy, and that confidential computing on secure hardware has made that technically possible.

## Turning it on

Every customer can turn on Verified ZDR. You turn it on with the "Verified ZDR only" control in your privacy settings, and enterprise admins can enforce it across their organization. You can also enforce zero data retention for a whole account, for a set of API keys with a guardrail, or on a single request. Existing zero-data-retention users do not need to change anything: they stay on Standard ZDR, routing to both Standard and Verified ZDR providers, and moving to Verified ZDR only is an opt-in toggle because it reduces the number of endpoints available.

## Caveats

The primary sources are OpenRouter's own blog posts of December 21, 2026: Introducing Verified ZDR by Abhinav Pola, Provider canary testing by Charles Rockhead and Alan Carroll, and Securing the inference supply chain by Sasha Blumenfeld. These are vendor announcements describing OpenRouter's own program, so the claims about audit rigor, provider behavior and the effectiveness of the tests are OpenRouter's own. The qualification path for major clouds and first-party labs is worded slightly differently across the posts: the Verified ZDR and umbrella posts describe it as Stripe's vendor security assessment, while the canary-testing post's overview calls the same path a third-party risk management review. OpenRouter's posts also give slightly different counts for the public zero-data-retention list, 1,162 in the umbrella post and 1,165 in the canary-testing post, although the 1,436-endpoint and 88-provider figures are consistent. The program is new, and as of the launch coverage no providers had been named as failing. The primary sources carry the date December 21, 2026 with no time, so the front-matter date uses midnight UTC by the date-only convention. An audit is a point-in-time snapshot, which is why the quarterly re-audit requirement exists.

## Sources

- [OpenRouter: Introducing Verified ZDR (December 21, 2026)](https://openrouter.ai/blog/announcements/verified-zdr/): the primary source for the Verified ZDR tier, fetched and verified in full, including the two qualification paths, the zero-data-retention definition, the audit program, the auditor checklist and deliverables, the tier table and the user and provider instructions
- [OpenRouter: Provider canary testing (December 21, 2026)](https://openrouter.ai/blog/announcements/provider-canary-testing/): the primary source for the canary-probe and fingerprinting layer, fetched and verified in full, including the 1,436-endpoint and 88-provider coverage and the single-use trap design
- [OpenRouter: Securing the inference supply chain (December 21, 2026)](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/): the primary umbrella source, fetched and verified in full, including the four provider tiers and their December 24 effective date, the 16 TEE endpoints and their providers, the attestation and re-verification process and the per-account, per-key and per-request enforcement options

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 21, 2026 · Last updated: December 21, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).