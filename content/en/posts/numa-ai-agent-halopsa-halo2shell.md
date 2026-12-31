---
title: "An AI agent harness called Numa probed HaloPSA's public API and reached the entry point of the Halo2Shell exploit chain 24 days before the chain was disclosed, according to threat intelligence firm Lupovis, illustrating how agentic attackers can systematically sweep a vendor's API surface"
date: 2026-12-31T07:00:00+07:00
lastmod: 2026-12-31T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["AI agents", "agentic attacks", "HaloPSA", "Halo2Shell", "CVE-2026-160777", "CVE-2026-160778", "Numa", "Lupovis", "AI security", "vulnerability"]
description: "An AI agent harness called Numa, assessed by Lupovis to be used by a Russian-speaking operator, abused HaloPSA's anonymous ticket-creation API on December 3, 2026, and the Halo2Shell exploit chain was disclosed 24 days later; Lupovis obtained the crew's working files and found the agents had replayed the vendor's public OpenAPI specification and reached the same entry point and build Halo2Shell targets, but never sent the fields needed to complete the chain."
summary: "Threat intelligence firm Lupovis says an AI agent harness called Numa abused the anonymous ticket-creation functionality on HaloPSA 24 days before the Halo2Shell exploit chain was disclosed, and that Lupovis obtained the crew's working files from one of its servers; the agents replayed Halo's public OpenAPI specification with 1,506 unauthenticated requests, reached the same entry point and database build the public Halo2Shell proof of concept targets, and created tickets titled 'numa pentest probe' under a self-issued 'authorized assessment' label, but never sent the import flags or sqllookup field the chain uses to reach an administrator key."
images: ["images/numa-ai-agent-halopsa-halo2shell-480.webp", "images/numa-ai-agent-halopsa-halo2shell-800.webp", "images/numa-ai-agent-halopsa-halo2shell-900.webp"]
image_credit:
  description: "News illustration from lupovis.io: original image from the source article page"
  credit: "Original image: lupovis.io; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with lupovis.io"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before"
---

An artificial-intelligence-assisted operation abused the anonymous ticket-creation functionality on HaloPSA 24 days before details of the Halo2Shell exploit chain became public, according to threat intelligence firm Lupovis. The activity involved Numa, an AI agent harness that Lupovis assesses to be used by a Russian-speaking operator to break into websites. It was observed on December 3, 2026, between 18:59 and 19:31 UTC, when anonymous POST requests to "/api/Tickets" created tickets titled "numa pentest probe," "numa spoof probe," and "numa impersonation." Each of these tickets carried the same justification in its body: authorized assessment. Lupovis told The Hacker News that it obtained the crew's working files - scripts, logs, and the API replies it saved - from the server 85.193.68[.]77.

## What the AI agents did

Numa runs two chat agents against each target: an Operator agent that attacks and an Analyst agent that checks the work, under a rule book that, according to Lupovis, calls every job authorized. The crew's activity, as documented by Lupovis from the operator's own files, included the following steps:

- It downloaded Halo's own OpenAPI description from a hosted tenant - a roughly 5 MB file listing every endpoint - and replayed it, sending 1,506 requests to various endpoints through SOCKS proxies without credentials.
- Of those, 48 returned successful responses even without a login, including GET /api/InstanceInfo, the anonymous build check the Halo2Shell proof of concept runs first, and GET /api/Test3, which returned the database version on which Halo2Shell was validated.
- It created tickets anonymously using a Python script called "tickets_vector.py," with names like "numa pentest probe" and "numa massassign probe," and assigned them unusual workflow, priority, status and reporter values.
- It attempted to mint a login token for user "1" without a password and to crack an HS256 secret with a Halo-themed wordlist; those efforts were blocked.

"The crew fed the vendor's own OpenAPI file to a loop, kept the 48 answers that were not 401, and threw field names at the one write endpoint that accepted anonymous input," Lupovis told The Hacker News. "That is cheap for an agent and it is exhaustive in a way human testers rarely are."

## How close it came to Halo2Shell

Halo2Shell, disclosed by security researcher Sean Bales on December 28, 2026, is an unauthenticated exploit chain against HaloPSA that grants administrator access and the ability to run commands on the Windows server. It is tracked under the CVE identifier CVE-2026-160777, with a CVSS v4 score of 9.3. Halo has since identified the class of flaw in the anonymous "/api/kbarticle/vote" endpoint as well, tracked as CVE-2026-160778 with a CVSS v4 score of 9.2, a missing-authorization issue that could be abused to perform privileged actions without authentication. According to Lupovis, the first two steps of the Numa crew's activity lined up exactly with the published chain: an anonymous build check that returned the validated database version, then an anonymous ticket accepted by POST /api/Tickets. But the crew never sent the two import flags or the "sqllookup" field that Halo2Shell uses to reach an administrator key. "The crew never sent the Slack import flags or the sqllookup field that Halo2Shell uses to reach an admin key," Lupovis told The Hacker News. "We have no evidence it knew about the bug." The findings raise the possibility that an agentic threat actor independently discovered the entry point and the vulnerable build, just by sweeping the vendor's public API specification, much before the exploit chain's details became public, and they demonstrate how a threat actor could leverage AI to systematically probe a large API surface instead of manually inspecting each endpoint.

## Halo2Shell exploitation and a wider AI-assisted campaign

Halo has since confirmed that Halo2Shell has come under limited exploitation in the wild. Lupovis also identified a hacking crew operating from 164.52.193[.]95 that has been observed targeting exposed HaloPSA, Apache ActiveMQ and PaperCut NG/MF servers with the goal of deploying a Monero cryptocurrency miner and establishing persistence. The exploited vulnerabilities are consistent with CVE-2026-160777 (Halo2Shell), CVE-2026-160621 (CVSS 7.5, an insecure default variable vulnerability in PaperCut), and two Apache ActiveMQ Classic flaws - CVE-2026-34197 (CVSS 8.8, improper input validation and code injection via the Jolokia API bridge) and CVE-2026-149118 (CVSS 8.1, unsafe reflection that lets a remote unauthenticated attacker achieve code execution via an enabled WebSocket connector). The activity has been linked to a threat actor that self-identifies as "p2s" and "kdev" (for the miner), with scripts carrying a mix of Japanese and English language comments. Another AI-assisted operation was said to have targeted ActiveMQ brokers using CVE-2026-34197 to open a shell to 103.22.183[.]71, map the internal network, access an Alfresco database with the default "alfresco / alfresco" password, and run PostgreSQL's COPY ... TO PROGRAM to execute commands as the database server. "We have no evidence this crew knew about CVE-2026-149118 in advance," Lupovis told The Hacker News. "They used the older Jolokia flaw, CVE-2026-34197, which has been public since April."

## What organizations should do

Halo has taken the step of temporarily taking trial instances offline as a precautionary measure until January 5 while it continues to harden anonymous and unauthenticated endpoints, and it recommends keeping unauthenticated functionality disabled until it is confident it is safe to re-enable them. Organizations are advised to patch their systems to the latest version, search ticket summaries and details since December 1, 2026 for references to "numa" or "authorized assessment," block the operator IP address, and audit suspicious artifacts or unexpected changes to email templates and workflow stages.

## Caveats

The primary source is the Lupovis blog post "Halo2Shell: an AI pentest crew was opening anonymous tickets on Halo 24 days before the exploit" (December 28, 2026), fetched in full for this article, together with Lupovis's statements to The Hacker News. The carrier report is The Hacker News's "AI-Assisted Hackers Abused HaloPSA Ticket API Weeks Before Halo2Shell Disclosure" (December 31, 2026, by Ravie Lakshmanan). The attribution of Numa to a Russian-speaking operator is Lupovis's assessment, not a confirmed fact. The Hacker News dates the disclosure of Halo2Shell by Sean Bales to December 28, 2026, while Lupovis's own timeline places the researcher's publication on December 27, 2026. The Hacker News states that Halo took trial instances offline "until January 5, 2026"; given the article's December 2026 context that year appears to be a typo for 2027, and this article refers to the deadline as January 5 without committing to a year. The operator IP addresses are defanged as published by Lupovis. This article is published on December 31, 2026 (ICT).

## Sources

- [Lupovis: "Halo2Shell: an AI pentest crew was opening anonymous tickets on Halo 24 days before the exploit" (December 28, 2026)](https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before): the primary source - Lupovis's account of the Numa AI agent crew's activity against a hosted Halo tenant, obtained from the operator's working files on December 4, 2026, including the OpenAPI replay (1,506 unauthenticated requests, 48 successful responses), the anonymous "numa" tickets, the step-by-step comparison with the published Halo2Shell chain, and the indicators of compromise
- [The Hacker News: "AI-Assisted Hackers Abused HaloPSA Ticket API Weeks Before Halo2Shell Disclosure" (December 31, 2026)](https://thehackernews.com/2026/12/ai-assisted-hackers-abused-halopsa.html): the carrier report - adds the CVE identifiers and CVSS scores (CVE-2026-160777 at 9.3, CVE-2026-160778 at 9.2), Halo's advisory on the two-stage exploit, the confirmed limited exploitation in the wild, the Monero-miner campaign against HaloPSA, ActiveMQ and PaperCut servers, and the recommended mitigations

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).