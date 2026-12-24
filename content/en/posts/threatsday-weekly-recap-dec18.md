---
title: "Weekly security roundup: an 18-second account hijack, AI-driven bank hacks, and more than 100 critical flaws found in 48 hours"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/threatsday-weekly-recap-dec18-480.webp", "images/threatsday-weekly-recap-dec18-800.webp", "images/threatsday-weekly-recap-dec18-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Weekly security roundup: an 18-second account hijack, AI-driven bank hacks, and more than 100 critical flaws found in 48 hours\" (source file recap-2026.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html"
categories: ["Technology"]
tags: ["ThreatsDay", "phishing", "account takeover", "ransomware", "AI security", "vulnerability management", "weekly roundup"]
description: "The Hacker News' weekly ThreatsDay digest gathers 20 stories from the security world, headlined by a phishing kit that completes account takeovers in about 18 seconds, AI agents driving bank intrusions, and a Google model that found more than 100 previously unknown critical flaws in 48 hours of testing. The roundup also covers a patched Plesk flaw, a campaign pulling patient records from exposed hospital systems, and four US states suing AI companies."
summary: "ThreatsDay is The Hacker News' weekly recap, and this edition argues that much of the week's criminal activity depends on old weaknesses rather than new technology: fake downloads, unpatched bugs, and records left reachable by strangers. Among the stories are Huntress' finding that the Hostile Harbor phishing kit enrolls its own authenticator within about 18 seconds of a sign-in, a Lupovis report on a campaign cataloguing exposed clinical systems and pulling patient data, and Google's announcement of Gemini Titanium, whose early testers reported more than 100 zero-days. The digest closes with the observation that the most advanced technology in the room is often being used against the most basic mistakes."
---

This is a weekly roundup of security stories drawn from The Hacker News' ThreatsDay digest, published December 17. Its theme is how little much of this week's criminal activity depends on new technology: old bugs are still paying off, fake downloads still work, and medical records are still sitting where strangers can reach them, even as researchers find weaknesses in the very AI tools that are supposed to help with security.

## Takeovers in seconds, old flaws still paying off

Huntress, a managed security firm, tied the Hostile Harbor phishing kit to more than 2,890 successful logins across 286 identities in 265 of its partner organizations. The kit does not just steal a session token. Within about 18 seconds of a successful sign-in it opens Microsoft's My Sign-Ins app and registers an authenticator the attacker controls, giving the attacker a path to business email compromise that survives a password reset. The lure usually arrives by email from an already-compromised trusted contact, and the link starts on a trusted site such as SendGrid, Google, or OneDrive before redirecting to a page that spoofs Microsoft's sign-in.

Old weaknesses feature too. Plesk patched CVE-2026-138268, a flaw rated 8.7 that could let a Plesk user with access to a database subscription read sensitive files on the server and potentially take it over fully. And security firm Lupovis detailed a "methodical campaign" that catalogues clinical systems exposed to the internet, breaks into the ones running software it has exploits for, and pulls out patient data, with targets spanning clinical integration engines, DICOM imaging servers, and patient-record APIs across hundreds of organisations.

## AI on both sides

The digest's AI stories run in both directions. An Android campaign using the IndianOil brand delivers the RatHat remote-access trojan to users in India through a fake fuel gift card site, and uses Google's Gemini 2.5 Flash-Lite model to find Settings buttons on unfamiliar phones. At the other end, Google announced Gemini Titanium, a frontier cybersecurity model offered to approved partners; in a 48-hour test, five outside security researchers reported more than 100 previously unknown critical vulnerabilities in open-source software and web frameworks. Four US states, Rhode Island, Kentucky, New Mexico, and New Hampshire, sued a range of AI companies, including OpenAI, Anthropic, Google, and Meta, seeking independent safety oversight.

## The rest of the week

Also in the roundup: Storm-3358, a Cambodia-based financially motivated cluster, using an AI agent nicknamed LOLA to drive bank intrusions against lenders in India, Nigeria, Indonesia, and the Philippines; a fake copy of the forensic tool FTK Imager that hides the VZLoader backdoor; a new DDoS botnet called MidBot whose targets were 65% in mainland China over one month; and CERT-EU urging organizations to switch off systems they do not need over the year-end break. The digest's closing thought: attackers often do not need a breakthrough, just something we forgot to fix, forgot to check, or forgot was even running.

## Sources

- [The Hacker News: ThreatsDay: 18-Second Account Hijack, AI-Powered Bank Hacks, 100+ Critical Flaws and 17 More Stories (Ravie Lakshmanan, December 17, 2026)](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html): fetched and verified in full; this article is a roundup of The Hacker News' own weekly ThreatsDay digest, which is the origin of every story summarized here
- [Huntress: Hostile Harbor Phishing Kit Launches a Scripted Account Takeover in Seconds (Andrea Hatcher and Grant Wilsey, December 14, 2026)](https://www.huntress.com/blog/hostile-harbor-phishing-kit): fetched and verified in full; the underlying research behind the lead story
- [Google: Advancing frontier cyber defense with Gemini Titanium (Raluca Ada Popa, December 16, 2026)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/): fetched and verified in full; the underlying announcement behind the Gemini Titanium story
- The remaining underlying reports named by the digest, including CERT-EU's year-end guidance, Plesk's advisory for CVE-2026-138268, the Lupovis patient-data and IIS2Bleed analyses, the CyberXTron RatHat report, the Expel VZLoader writeup, Nokia Deepfield's MidBot research, Unit 42's Open VSX findings, Group-IB's Operation Fake Badge, and Flare's Storm-3358 analysis: linked from the digest; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).