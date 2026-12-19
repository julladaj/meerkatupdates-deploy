---
title: "New Rust backdoor SUOMIRAT spreads through ClickFix lures on hacked WordPress sites, with a worm module"
date: 2026-12-19T00:45:31+07:00
lastmod: 2026-12-19T00:45:31+07:00
categories: ["Technology"]
tags: ["SUOMIRAT", "ClickFix", "KongTuke", "Rust malware", "worm", "WordPress", "Elastic Security Labs", "REF1732"]
description: "Elastic Security Labs has documented SUOMIRAT, a new Rust-based backdoor delivered through ClickFix social-engineering lures served by the KongTuke traffic distribution system from compromised WordPress sites. The malware arrives as a loader DLL that decrypts, decompresses and manually maps an embedded Rust agent into memory, abusing a legitimately signed Embarcadero binary as its host. Elastic tracks the activity as REF1732 and says the family has evolved since Palo Alto Networks Unit 42 first documented an earlier version in August 2026, gaining a worming module, a persistence management framework and a Node.js monitoring component tied to the NodeSnake and Interlock RAT families."
summary: "After Elastic sinkholed three DGA-generated domains on December 1, 2026, it detected beacon traffic from 170 unique IP addresses across 10 countries, with the United States and Canada accounting for 79 and 14 percent of victims. The worm module, which Elastic says is operator-driven rather than automatic, performs network reconnaissance, enumerates SMB-reachable hosts, stages payloads on writable shares and rewrites matching scripts to spread. Elastic's researchers noted that KongTuke delivery domains and SUOMIRAT C2 domains share the same generation scheme, suggesting one operator controls both layers, and that sinkholing disrupted new deliveries and existing sessions at once."
images: ["images/suomirat-clickfix-rust-backdoor-480.webp", "images/suomirat-clickfix-rust-backdoor-800.webp", "images/suomirat-clickfix-rust-backdoor-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html"
---

A new Rust-based backdoor called SUOMIRAT is being distributed through ClickFix social-engineering lures served on compromised WordPress sites, according to a technical report by Elastic Security Labs researchers Daniel Stepanic and Jia Yu Chan shared with The Hacker News on December 18, 2026. Elastic tracks the campaign under the moniker REF1732 and describes SUOMIRAT as an evolution of malware first documented by Palo Alto Networks Unit 42 in August 2026.

## How the infection chain works

The delivery vehicle is KongTuke, a traffic distribution system that fingerprints each visitor of an infected site before showing a ClickFix element, a fake verification or error page that instructs the visitor to paste and run a command. According to research by K.K. Bourdakos cited in the report, the WordPress sites are compromised through a supply-chain attack that alters JavaScript served by a trusted widget provider. If the visitor is logged in as a WordPress administrator, the injected code abuses that access to install a malicious plugin named "wmedia-optimizer" that persists and hides from the site owner.

The paste-and-run commands fetch a bootstrap script, which downloads two files with curl: a benign, legitimately signed executable that acts as the host, and the SUOMIRAT payload. Observed samples abuse a signed Embarcadero binary as the host, and the malware deletes the Mark-of-the-Web download flag to slip past detections such as SmartScreen. SUOMIRAT itself is a loader DLL that decrypts, decompresses and manually maps an embedded Rust agent into memory.

## What SUOMIRAT can do

Once running, the agent fingerprints the host and communicates with its command-and-control server using WinHTTP, fetching tasks such as running commands, PowerShell, file operations, screenshots and Beacon Object Files. Two capabilities stand out. The first is a worm module that performs network reconnaissance, enumerates SMB-reachable hosts, carries out Active Directory discovery, stages the payload on a writable share and modifies existing scripts with extensions such as .bat, .cmd, .ps1, .vbs, .js and .jse to invoke the malware. The second is a persistence framework with scan, install and remove commands covering registry run keys, scheduled tasks, startup folders, Group Policy scripts and network logon scripts.

Elastic says the worm is operator-driven through a dedicated task rather than automatic on infection, and calls it a capability "not often seen in commodity malware." The backdoor also monitors running processes for implants related to NodeSnake and Interlock RAT, two families associated with the extortion actor that IBM X-Force tracks as Hive0163, and sandbox evidence links the chain onward to MINTSLOADER, a loader that has delivered GhostWeaver and StealC.

## Sinkholing the domains

SUOMIRAT uses a deterministic domain generation algorithm that produces two candidate C2 domains per two-day window. Elastic registered three of those domains as sinkholes starting December 1, 2026, and over the following two weeks observed beacon traffic from 170 unique IP addresses across 10 countries: Canada, China, Colombia, France, Germany, Indonesia, Sweden, Switzerland, the United Kingdom and the United States. The United States and Canada accounted for 79 and 14 percent of victims, spanning education, government, residential broadband, telecommunications and cloud services.

One notable finding: KongTuke's payload delivery domains and SUOMIRAT's DGA-generated C2 domains share the same generation scheme. Stepanic said this overlap "suggests a single operator controls both the delivery layer and the backdoor, rather than a traditional initial access broker model," and that sinkholing the domains affected new payload delivery and existing C2 sessions at the same time, and the ClickFix prompts disappeared from the monitored sites during the same windows.

## Caveats

- Elastic found no indication in its telemetry that the worm functionality has been used in the wild so far; its presence shows intent to expand infections.
- The August 2026 Unit 42 documentation covered an earlier variant delivered through a signed Mozilla Firefox binary; Elastic tracks that delivery layer as KongTuke and the backdoor as SUOMIRAT, noting shared environment variables, mutex prefixes and endpoints.
- Victim counts come from Elastic's sinkhole observations and cover only the domains it registered, not the whole campaign.

## Sources

- [Elastic Security Labs: SUOMIRAT: Meet the Rust backdoor distributed via KongTuke with worm capabilities](https://www.elastic.co/security-labs/threat-command/suomirat-rust-backdoor-clickfix-kongtuke): fetched in full; December 18, 2026, by Daniel Stepanic and Jia Yu Chan; primary source for the architecture, delivery chain, task types, worm and persistence modules, DGA scheme, sinkhole results and IOCs
- [The Hacker News: New Rust-Based SUOMIRAT Backdoor With Worming Capabilities Deployed via ClickFix Attacks](https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html): fetched in full; December 18, 2026, by Ravie Lakshmanan; the THN report of the Elastic findings, including the Stepanic quote and the 170-IP sinkhole figures
- [Palo Alto Networks Unit 42 timely threat intel: ClickFix Campaign Abuses Mozilla Firefox Binary](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-08-12-ClickFix-Campaign-Abuses-Mozilla-Firefox-Binary.txt): August 12, 2026; the earlier variant documentation linked from both reports
- [K.K. Bourdakos: Supply Chain ClickFix: Rotating C2 WordPress Backdoor](https://kbourdakos.gr/articles/supply-chain-clickfix-rotating-c2-wordpress-backdoor.html): October 2026; the WordPress supply-chain research cited in the Elastic report; via index this run
- [Ohey: KongTuke Canada dry ClickFix](https://ohey.ca/research/kongtuke-canada-dry-clickfix/): the KongTuke delivery research cited in the Elastic report; via index this run

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).