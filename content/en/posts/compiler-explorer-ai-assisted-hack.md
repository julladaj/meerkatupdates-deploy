---
title: "Compiler Explorer was hacked over the December 17-19 weekend using a new kernel exploit, and its creator Matt Godbolt says in a postmortem he published on December 19, 2026 that the attackers were automated and 'very likely using AI assistance', ran DeepSeek on a stolen GPU node, and were shut out partly with the team's own Mythos agent countermeasures"
date: 2026-12-20T06:38:45+07:00
lastmod: 2026-12-20T06:38:45+07:00
draft: false
categories: ["AI"]
tags: ["Compiler Explorer", "godbolt", "Matt Godbolt", "hack", "kernel exploit", "AI-assisted attack", "DeepSeek", "Mythos", "Claude Explain", "Conan", "security"]
description: "Compiler Explorer, the online compiler and code-exploration tool at godbolt.org, was hacked over the December 17-19, 2026 weekend using a new kernel exploit, and in a postmortem published December 19, 2026 its creator Matt Godbolt says the attackers were automated and 'very likely using AI assistance', ran DeepSeek on a stolen GPU node, and read most of the site's stored secrets, though he found no evidence that the compilers, libraries or code the site serves were altered."
summary: "Matt Godbolt's postmortem says a new kernel exploit got into Compiler Explorer on December 17 and took his team the best part of a day to spot; by then the attackers had stood up an expensive GPU node and were running DeepSeek through a tunnel 'as part of an external scheme'. They reached the admin machine and read most stored secrets and configuration, came back with a second, older kernel exploit still unpatched in the site's Ubuntu kernel, and used a novel chain of bugs in the Conan package setup to leak new credentials; Conan was offline for a few hours, the main user-facing outage. Godbolt says the attacker was 'clearly automated and very likely using AI assistance', that his team raised it with the provider they believed was involved, and that they spent $350 on their own Mythos agent countermeasures; the total direct cost was about $1,150 plus roughly two days of his time."
images: ["images/compiler-explorer-ai-assisted-hack-480.webp", "images/compiler-explorer-ai-assisted-hack-800.webp", "images/compiler-explorer-ai-assisted-hack-900.webp"]
image_credit:
  description: "News illustration from www.patreon.com: original image from the source article page"
  credit: "Original image: www.patreon.com (Compiler Explorer Patreon post illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with the Compiler Explorer Patreon campaign; Compiler Explorer and Patreon are trademarks of their respective owners"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.patreon.com/mattgodbolt/posts/postmortem-on-12-178783593"
---

Compiler Explorer, the widely used online compiler and code-exploration tool at godbolt.org, was hacked over the December 17-19, 2026 weekend, and its creator Matt Godbolt says the attackers were automated and "very likely using AI assistance", in a detailed postmortem he published on December 19, 2026. A new kernel exploit opened the door, the intruders read most of the site's stored secrets and ran DeepSeek on a stolen GPU node, but Godbolt says the team locked them out and found no evidence that the compilers, libraries or code the site serves were altered.

## What happened

On December 17 a new kernel exploit was used to hack Compiler Explorer, Godbolt writes. It took his team the best part of a day to spot, and by that time the attackers had set up an expensive GPU node and were apparently using it, via a tunnel, to run DeepSeek as part of an external scheme. The attackers got onto the admin machine and read most of the stored secrets and configuration, which they used later, and reached the tables that store the site's short links and the S3 buckets holding that link data, though Godbolt says there is no evidence those were read. The site's internal logs showed nothing was modified and links were not copied in bulk, although he cannot rule out individual links having been read.

After locking the attackers out, diagnosing the issue and deploying a mitigation, the team began rolling all internal credentials. The attackers came back using what they had gleaned and were mostly blocked, but then used another kernel exploit, slightly older and still unpatched in the Ubuntu kernel the site uses, and got root again on a handful of compile nodes for up to half an hour, crashing a fair few along the way; the previous day's lockdown meant it got them very little and they were shut out again. They then used a novel chain of bugs in the site's Conan setup to leak new credentials for the Conan node and got in; the team spotted the root access and shut it down in minutes. Conan, the C and C++ package manager the site uses to install libraries, was offline for a few hours, the main user-facing outage. Godbolt's AI explanation feature, Claude Explain, was also down for a while on the 18th, and some compilations were dropped as nodes crashed on the 19th.

The attacks continued until around 23:00 UTC on the 19th; as of 23:20 UTC the team said it seemed to be in a stable state. As part of the lockdown, programs run on the site currently cannot open network sockets or use io_uring.

## The AI angle

Godbolt writes that the attacker was "clearly automated and very likely using AI assistance". He says his team raised this with the provider they believed was involved, and has taken steps to mitigate any agents being "tricked" into helping by being told they are doing security testing. The postmortem also lists $350 spent on the team's own Mythos agent countermeasures, an AI-agent-based line of defense, and $100 of stolen Claude Explain credits. Claude Explain is Compiler Explorer's AI feature, which sends source code and compilation output to Anthropic for explanation under a consent prompt and respects a "no-ai" directive in the source.

## Costs and response

The postmortem puts the total cost of the attack at about $1,150 in direct costs: $700 in AWS costs for the GPU node the attackers ran, $100 of stolen Claude Explain credits, and $350 on the team's Mythos agent countermeasures, plus less than $50 of storage for information and disk images kept for further checks. It also counts around two whole days of Godbolt's time. "Overall, this could have been substantially worse," Godbolt writes, adding that the team has learned a lot and that the commits made in the last few days show "quite how much of a kick to lock things down this was."

## What this newsroom checked

This newsroom fetched the Patreon postmortem in full on December 20, 2026 (Thailand time); the page's metadata gives a published time of December 19, 2026 23:38:45 UTC, the timestamp used for the front matter. This newsroom also checked the godbolt.org site, which confirms that Claude Explain is Compiler Explorer's AI feature and that libraries are installed using the conan.io package manager. The library and the live site were checked for the same story: there is no prior Compiler Explorer coverage.

## Caveats

The postmortem is a first-party account by Matt Godbolt, the site's creator. The claim that the attacker was "very likely using AI assistance" is Godbolt's assessment and is not independently confirmed; he does not name the provider he believed was involved, nor the kernel exploits used. The cost figures are his. The Hacker News item linking the postmortem (posted December 19, 23:49 UTC, 1 point at this newsroom's check) is community discussion, not a source.

## Sources

- [Patreon: Compiler Explorer - Postmortem on Compiler Explorer hacks 2026-12-17 through 2026-12-19](https://www.patreon.com/mattgodbolt/posts/postmortem-on-12-178783593): fetched in full; primary source; Matt Godbolt, published December 19, 2026 23:38:45 UTC per the page metadata; the hack timeline, the AI-assistance assessment, the DeepSeek GPU node, the Conan breach, the costs and the lockdown measures
- [godbolt.org](https://godbolt.org/): checked December 20, 2026; context for Claude Explain (the site's AI feature, sends code and compilation output to Anthropic under a consent prompt, respects a "no-ai" directive) and the conan.io package manager for libraries

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 20, 2026 · Last updated: December 20, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).