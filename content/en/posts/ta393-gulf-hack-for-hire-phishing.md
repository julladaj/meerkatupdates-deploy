---
title: "A suspected hack-for-hire group spent months cultivating Gulf government and energy targets with patient credential phishing, Proofpoint says"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/ta393-gulf-hack-for-hire-phishing-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"A suspected hack-for-hire group spent months cultivating Gulf government and energy targets with patient credential phishing, Proofpoint says\" (source file phishing-hook.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html"
categories: ["Technology"]
tags: ["TA393", "Proofpoint", "phishing", "credential harvesting", "Espionage", "Gulf", "EvilGinx", "hack-for-hire"]
description: "Proofpoint has disclosed TA393, a suspected hack-for-hire group that from November 2025 to September 2026 ran low-volume, highly targeted credential phishing against government, investment, and energy organizations in the United Arab Emirates and Saudi Arabia. The operators cultivate trust with benign messages before sending links, and their work pattern is consistent with a Sunday-to-Thursday schedule at UTC+3. Proofpoint assesses the cluster as distinct from the India-aligned group Bitter despite overlapping activity, and does not attribute it to a specific country."
summary: "Proofpoint Threat Research tracked TA393 between November 2025 and September 2026 targeting government, energy, and finance organizations in the United Arab Emirates and Saudi Arabia, along with consultancies, law firms, and advisory institutions. More than a third of observed campaigns were benign conversation starters used as relationship maintenance, with phishing links delivered only after targets responded. The credential pages are built on the EvilGinx adversary-in-the-middle kit and harvest Microsoft credentials in real time, while SMS lures harvest Apple credentials and a Signal pairing QR code would have given attackers read access to chats. Evidence points to a division of labor consistent with a hacker-for-hire operation working for one or more unidentified clients."
---

A suspected hack-for-hire group has spent months cultivating Gulf government, investment, and energy targets with low-volume, highly targeted credential phishing, sending links only after targets respond, Proofpoint research says. The group, tracked as TA393, was observed between November 2025 and September 2026, mainly targeting government, investment, and energy organizations in the United Arab Emirates and Saudi Arabia, plus consultancies, law firms, and advisory institutions working with them.

## Cultivating trust before the link

Gulf government and sovereign investment institutions can be high-value targets, Proofpoint researcher Konstantin Klinger said, because they work on regional foreign policy, energy export strategy, and large investment decisions within a small sector. Mailbox access can satisfy most collection requirements against a diplomatic or investment target, Klinger said, without the overhead of maintaining malware on a managed device.

More than a third of observed campaigns were benign conversation starters functioning as relationship maintenance. In one December 2025 case, the operator referenced a prior WhatsApp conversation in a phishing email; when the target asked for more information, the actor sent a link displaying a legitimate foreign ministry URL that actually redirected to a domain under their control. In the clearest observed sequence, an April 2026 campaign targeting a Saudi organization opened with a message containing a tracking URL, followed by a phishing URL in the same thread five days later. The actor also manufactured the appearance of existing relationships, using "Re:" in subject lines and body text implying prior correspondence.

Lures covered geopolitical updates timed to real events, conference invitations, and lifestyle content. Sender domains mimicked institutions on Gulf policy topics, a defense conference organizer, a national tourism board, a U.K. news organization, and a national digital identity service.

## The toolkit, and the people behind it

Campaigns containing URLs culminate with a credential harvesting page built on the EvilGinx phishing kit, an adversary-in-the-middle framework that proxies the target's session to the legitimate Microsoft login in real time, including the multi-factor prompt. The pages use geofencing and server-side browser fingerprinting; in one instance the actor routed the phishing link through an open redirect on a national digital identity service. SMS-delivered authentication-themed lures harvest Apple account credentials, and one webpage hosted a Signal device-pairing QR code that, if scanned, would pair the target's messaging app to an attacker-controlled device, granting access to their chats.

Language evidence suggests the operators are likely not native English or Arabic speakers: the Arabic lures carry leftovers of Google Translate's own markup, and the operators' follow-up messages are informal and error-prone, though the opening lures are polished, likely copied from real templates. Their working pattern fits a Sunday-to-Thursday schedule at UTC+3. Activity fell to near zero from March through May 2026 and resumed on June 17, 2026, the day the U.S.-Iran memorandum of understanding was signed; Proofpoint cannot establish a causal link.

Two observations point to a division of labor: a PDF attached to a July 2026 message appears to be a browser print from a commercial account-enumeration platform, suggesting the operator works from research compiled elsewhere, and a mistyped recipient address in another campaign suggests the sender receives target packages rather than building them. Proofpoint does not attribute the activity to a specific country. The cluster overlaps with Bahamut, a hack-for-hire group first disclosed by Bellingcat in 2017, and with an April campaign by Access Now, Lookout, and SMEX that targeted journalists, activists, and government officials across the Middle East and North Africa. Lookout attributed that activity to the India-aligned group Bitter, but Proofpoint assesses it as distinct from Bitter and aligned with TA393 based on differing tactics and infrastructure.

## Sources

- [The Hacker News: Suspected Hack-for-Hire Group Targets Gulf Strategic Sectors With Targeted Credential Phishing (Ravie Lakshmanan, December 17, 2026)](https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html): fetched and verified in full; the reporting source, including the Bahamut and Bitter overlap context and the Proofpoint quotes
- [Proofpoint: Killing Me Softly: TA393 Hackers-for-Hire Cultivate Gulf Targets for Credential Phishing (Konstantin Klinger and the Proofpoint Threat Research Team, December 16, 2026)](https://www.proofpoint.com/us/blog/threat-insight/killing-me-softly-ta393-hackers-hire-cultivate-gulf-targets-credential-phishing): fetched and verified in full; the primary source, including the campaign timelines, the operator-profile and timezone analysis, and the indicators
- [Lookout's reporting on the hack-for-hire campaign](https://www.lookout.com/threat-intelligence/article/bitter-hack-for-hire), [Access Now's reporting](https://www.accessnow.org/mena-phishing-2026/), and [Bellingcat's 2017 disclosure of Bahamut](https://www.bellingcat.com/news/middle-east/2017/06/12/bahamut-pursuing-cyber-espionage-actor-middle-east/): linked from the sources; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).