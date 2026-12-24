---
title: "PaperCut warns that AI-generated multi-step attack chains are being used against its internet-facing NG and MF print servers, with Anthropic's security research lab among the parties that reported the flaws, and ships an emergency-style advance notice for a December 28 fix because automated bots are said to weaponize patches within 24 to 48 hours"
date: 2026-12-24T20:02:50+07:00
lastmod: 2026-12-24T20:02:50+07:00
draft: false
categories: ["Technology"]
tags: ["PaperCut", "PaperCut NG", "PaperCut MF", "zero-day", "AI-assisted attacks", "Anthropic", "Claude", "security advisory", "patch", "print server", "exploit chain"]
description: "PaperCut's December 24, 2026 advance notice says confidential briefings from security intelligence groups and Anthropic's security research lab told the company that complex AI-generated multi-step attacks are being developed and used against internet-facing PaperCut NG and MF servers, that fixes for the exploit chains found by Anthropic and external experts are ready for versions 26.0.8 and 25.0.15 released December 28 at 23:00 UTC, and that because attackers across the industry use AI to reverse engineer patches, with automated bots weaponizing fixes within 24 to 48 hours, customers must update promptly; the notice urges taking internet-reachable servers off the internet until the release and lists indicators of compromise"
summary: "Print and IT management software vendor PaperCut has issued an advance notice, published December 24, 2026, saying it received confidential briefings from security intelligence groups and from Anthropic's security research lab that complex AI-generated multi-step attacks are currently being developed and used against internet-facing PaperCut NG and MF servers, and that it is aware of targeted exploitation of those servers. The notice schedules versions 26.0.8 and 25.0.15 for release on Tuesday, December 29, 2026 at 10:00 AM AEDT (23:00 UTC on December 28), says the fixes address complex exploit chains found by Anthropic's security research lab and external security experts, and explains the unusual pre-announcement: PaperCut says attackers across the industry use advanced AI techniques to reverse engineer patches and that the industry finds automated bots reverse engineering and weaponizing fixes within 24 to 48 hours, so customers need to be prepared to update immediately. The notice calls this the second significant AI-assisted attack targeting PaperCut in the past few months, says the timing may be deliberate to exploit low holiday staffing, notes that Anthropic's researchers identified and reproduced potential exploits with the assistance of Claude and shared them under a coordinated vulnerability disclosure policy, and urges administrators to block internet access to reachable servers, check a published list of indicators of compromise, and take servers offline even over the holidays; versions 26.0.7 and 25.0.14 are affected, fixes cannot be backported to version 24 or earlier, and no CVE identifiers have been published yet."
images: ["images/papercut-ng-mf-ai-assisted-attacks-advisory-480.webp", "images/papercut-ng-mf-ai-assisted-attacks-advisory-800.webp", "images/papercut-ng-mf-ai-assisted-attacks-advisory-900.webp"]
image_credit:
  description: "News illustration from bleepingcomputer.com: original image from the source article page"
  credit: "Original image: bleepingcomputer.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with bleepingcomputer.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/"
---

PaperCut has warned administrators of its NG and MF print servers that attackers are using AI tools to exploit complex chains of vulnerabilities in internet-facing servers, and has pre-announced an emergency-style security release for December 28 because, the company says, automated bots now reverse engineer and weaponize patches within 24 to 48 hours of release. The advance notice, published December 24, 2026, says the company received confidential briefings from security intelligence groups and from Anthropic's security research lab that complex AI-generated multi-step attacks are currently being developed and used against PaperCut NG/MF, and that it is aware of targeted exploitation of servers reachable from the internet.

## What PaperCut says is happening

The notice says the company received confidential briefings from security intelligence groups and Anthropic's security research lab "that complex AI generated multi-step attacks are currently being developed and used against PaperCut NG/MF", alongside being "aware of targeted exploitation of servers that can be reached from the internet". The company says it has developed fixes for the complex exploit chains found by both Anthropic's security research lab and external security experts, and that it continues to harden its systems "working in conjunction with external security experts using AI assisted exploration."

The notice also says the attack appears deliberately timed: "It is likely that this attack is deliberately timed at this time of year to take advantage of low staffing." PaperCut adds that this is "the second significant AI-assisted attack targeting PaperCut in the past few months," and that its own security team uses AI to continuously simulate attacks and identify weaknesses before threat actors do.

## Why the notice came before the fix

The unusual pre-announcement is, the company says, about the patch race. "We are aware that attackers across the industry are using advanced AI techniques to reverse engineer patches, so it is important that customers stay up to date with releases in a timely manner," the notice states, adding that "the industry is finding that within 24 to 48 hours automated bots are reverse engineering and weaponizing fixes." PaperCut says it is not deliberately delaying the release: it is continuing to research and harden it, and gives the update to every customer at the same time because giving it to some first "would put everyone else at risk."

The release is scheduled for Tuesday, December 29, 2026 at 10:00 AM AEDT, which is 23:00 UTC on Monday, December 28, and will arrive as versions 26.0.8 and 25.0.15 through the product's check-for-upgrades feature. The notice confirms the recently released versions 26.0.7 and 25.0.14 are affected, says fixes cannot be backported to version 24 or earlier, and says the CVE identifiers and technical details will be published with the release's security bulletin, describing the attack chain as "sophisticated and complex, chaining multiple CVEs" and promising to disclose additional CVEs found during the internal security uplift and perimeter review. PaperCut Hive, PaperCut Pocket, Mobility Print and Print Deploy are not impacted.

## How Anthropic was involved

According to the notice's FAQ, Anthropic's security researchers "became aware of problematic activity" through their own detection mechanisms and investigated; "with the assistance of Claude, they were able to identify potential exploits and reproduce them in their own lab environment," and provided the information to PaperCut under Anthropic's Coordinated Vulnerability Disclosure (CVD) policy to accelerate the response. PaperCut says it also received assistance from other external security researchers, and that it does not know the identity of the attackers, including whether they are the same attackers who targeted PaperCut in August 2026.

## What administrators are told to do

Until the release, PaperCut urges customers to check whether their servers can be reached from the internet (including through reverse proxies, load balancers and published services), block that access, check for signs of compromise, keep security infrastructure monitored, and plan a maintenance window for Tuesday. The notice's indicator-of-compromise list includes unrecognized administrator or user accounts, log entries showing accounts created and later deleted or unexpected administrator-rights changes, scan actions or configuration changes nobody made, plugin files in the server lib-ext directory that nobody installed, a server.log that is missing, cut short or edited, unexplained service restarts, outbound connections from the application server to unfamiliar addresses, and endpoint or network monitoring alerts involving the PaperCut Application Server.

If compromise is suspected, PaperCut recommends securing current backups, completely wiping and rebuilding the application server, restoring a clean backup taken before any suspicious behavior, and activating the organization's security response procedures. The company acknowledges the disruption this causes over the holiday season but still recommends taking PaperCut NG/MF servers off the internet, and suggests a VPN rather than remote exposure for management needs.

## What this newsroom checked

This newsroom fetched in full on December 24, 2026 (Thailand time) PaperCut's advance-notice page ("Advance notice: PaperCut NG/MF security update scheduled for Tuesday, 29 December 2026", last updated December 24, 2026, with an update log entry of 4:00 PM AEDT on December 24), which is the primary source and the source of every fact, figure and quotation above except where attributed to BleepingComputer. BleepingComputer's article "PaperCut NG, MF servers targeted in AI-assisted zero-day attacks" (Bill Toulas, published December 24, 2026, 13:02 UTC) was fetched in full; the front-matter date follows this newsroom's carrier-time convention and takes the carrier item's feed timestamp.

## Caveats

PaperCut has not published CVE identifiers, affected version ranges beyond the confirmation that 26.0.7 and 25.0.14 are affected, attacker identities, infrastructure indicators or a timeline for when exploitation began, and it says observed attack details and flaw details will be shared after the updates; the "AI-assisted" and "AI-generated attack" characterizations are PaperCut's own, from confidential briefings this newsroom cannot read. BleepingComputer's headline frames the flaws as zero-days, while the primary notice frames itself as a notification of an upcoming vulnerability disclosure with fixes already developed; this article follows the primary's framing and notes the carrier's. The release timing is stated in two zones in the notice (10:00 AM AEDT on December 29 = 23:00 UTC on December 28). The front-matter date follows the carrier-time convention (BleepingComputer item's timestamp, December 24, 2026 13:02:50 UTC = 20:02:50 ICT); the primary notice is date-dated (December 24, 2026) with its update log at 4:00 PM AEDT, and its own update page is expected to change as details publish.

## Sources

- [PaperCut advance notice: "PaperCut NG/MF security update scheduled for Tuesday, 29 December 2026" (December 24, 2026)](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/): the primary source; fetched in full on December 24, 2026; the source of every fact, figure and quotation above except where attributed to BleepingComputer
- [BleepingComputer: "PaperCut NG, MF servers targeted in AI-assisted zero-day attacks"](https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/): Bill Toulas; published December 24, 2026, 13:02 UTC; fetched in full; the carrier for this story and the source of the front-matter timestamp

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 24, 2026 · Last updated: December 24, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).