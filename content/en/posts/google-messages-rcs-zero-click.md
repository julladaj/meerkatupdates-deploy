---
title: "A path-traversal flaw in how Google Messages saves incoming RCS attachments can be chained into zero-click native code execution inside the app on an Android phone, security researcher Gabriele Digregorio has shown in a technical analysis, and Google has since fixed the entry point and removed the TinyScheme interpreter the chain used while leaving two underlying bugs in current versions"
date: 2026-12-22T01:09:44+07:00
lastmod: 2026-12-22T01:09:44+07:00
draft: false
categories: ["Technology"]
tags: ["Google Messages", "RCS", "zero-click", "Android", "path traversal", "TinyScheme", "Gabriele Digregorio", "Google", "mobile security", "vulnerability", "memory corruption", "spam filter", "The Hacker News", "Play Store"]
description: "Security researcher Gabriele Digregorio has shown that a chain of flaws in Google Messages, beginning with a path-traversal bug in how the app saves incoming RCS attachments, can run native code inside the app on an Android phone without the owner tapping or opening anything; Google has fixed the entry point and removed the TinyScheme interpreter the chain relied on, but two underlying bugs remain in current versions, and no CVE identifiers have been assigned."
summary: "A flaw in Google Messages could let an attacker run code inside the app on an Android phone through RCS messages, without the phone's owner tapping or opening anything, security researcher Gabriele Digregorio has shown. The attack begins with a path-traversal bug in how the app saves incoming attachments: the app saved an attachment under the name the sender supplied without removing path characters, so a name starting with ../ wrote the file outside the attachment folder. From there the attacker plants files elsewhere in the app's private storage, including forged copies of two internal settings files that Google Messages reads to pick the on-device components that screen messages for spam, so that the next time the app restarts the spam check points at the attacker's planted files. One ordinary text message from a number the phone has not saved as a contact then starts that check, which loads the planted code; the chain runs through the app's built-in TinyScheme interpreter and a heap memory-corruption bug to load and run an attacker-supplied native program, the result being what the researcher calls zero-click native code execution inside the Google Messages process. Digregorio built and tested the chain on a Pixel 9 Pro XL and says it is not fully reliable, and a failed attempt can be repeated by sending another message while the planted files survive an app crash, functioning as a backdoor until the owner clears the app's data. The work is a research demonstration and the post reports no real-world attacks. Digregorio reported the chain to Google's Mobile Vulnerability Reward Program on September 2, the program accepted it on September 23, considered the technique novel and awarded a $5,000 novelty bonus on November 19. Google has changed Google Messages in more recent versions to break the chain: incoming filenames are now cut to their last component (first behind a server flag, then for everyone), the TinyScheme component type is rejected before any embedded code runs, and the old TensorFlow Lite component format is no longer accepted; but the SharedPreferences .bak recovery, the forged settings state, a second path traversal, the spam-classifier trigger path, the STRING_PROJECTION memory corruption and the vtable hijack are all still present, with the attack having reached them only through the entry-point bug the fix closes. Because the fixes ship in the app through the Play Store rather than in an Android security update, the only way to get them is to keep the app current; no CVE identifiers have been assigned."
images: ["images/google-messages-rcs-zero-click-480.webp", "images/google-messages-rcs-zero-click-800.webp", "images/google-messages-rcs-zero-click-900.webp"]
image_credit:
  description: "News illustration from The Hacker News: original image from the source article page"
  credit: "Original image: The Hacker News (thehackernews.com article-page image); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with The Hacker News"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html"
---

A flaw in Google Messages could let an attacker run code inside the app on an Android phone through RCS messages, without the phone's owner tapping or opening anything, security researcher Gabriele Digregorio has shown. The attack begins with a bug in how the app saves incoming attachments, chains several other weaknesses, and Google has changed Google Messages in more recent versions to break it. Digregorio detailed the chain in a technical analysis published on December 21, 2026, and The Hacker News reported it the same day.

RCS is the messaging standard Google Messages uses in place of SMS, and the app downloads incoming RCS attachments in the background by default, before the user opens the chat. That default is what makes a zero-click chain possible: the malicious attachment is fetched and written to storage before anyone looks at the message.

## How the chain works

The entry point is a path traversal, a bug that lets a filename escape its intended folder. The app saved an attachment under the name the sender supplied without removing path characters, so a name starting with ../ wrote the file outside the attachment folder. From there the attacker plants files elsewhere in the app's private storage, including forged copies of two internal settings files that Google Messages reads to pick the on-device components that screen messages for spam. The next time Android restarts the app, it loads the forged settings, so the spam check points at the attacker's planted files instead of the real ones.

One ordinary text message from a number the phone has not saved as a contact then starts that check, which loads the planted code. The chain runs through the app's built-in TinyScheme interpreter and a heap memory-corruption bug to load and run an attacker-supplied native program. The result is what the researcher calls zero-click native code execution inside the Google Messages process.

Digregorio built and tested the chain on a Pixel 9 Pro XL running a Google Messages build and says it is not fully reliable, because the memory-corruption step depends on heap conditions that do not always align and on addresses specific to that build. A failed attempt can be repeated by sending another message, and the planted files survive an app crash, functioning as a backdoor until the phone's owner clears the app's data.

The attack also needs a working RCS account. The app keeps only the last part of a filename when its own send feature is used, so the crafted attachment must be sent directly through the RCS service. The work is a research demonstration, and the post reports no real-world attacks using the technique.

## What Google changed, and what it did not

Google has changed Google Messages in more recent versions to break the chain, according to Digregorio's reading of later builds, which he calls a best-effort reconstruction made with help from an AI model across 47 public versions. The filename fix landed in build 328483063, first behind a server flag in build 323428063, and the rejection of the two abused component formats - the TinyScheme component type and the old TensorFlow Lite component format - landed in build 329290063. Google told him it removed TinyScheme, the interpreter the chain ran code in, in response to the report.

Not everything was fixed. Digregorio's build-by-build table shows that the SharedPreferences .bak recovery, the forged MDD settings state, a second path traversal in MDD, the spam-classifier trigger path, the STRING_PROJECTION memory corruption and the vtable hijack with native payload loading all remain in current versions. Two of the underlying bugs, he says, are not fixed: the second path traversal and the memory-corruption flaw both remain. But the attack reached them only through the entry-point bug the fix closes, so the chain as a whole is broken even though the individual flaws persist.

## The disclosure and the reward

Digregorio reported the chain to Google's Mobile Vulnerability Reward Program on September 2, and the program accepted it on September 23. It considered the technique novel and awarded a "$5,000.00 novelty bonus" on November 19. No CVE identifiers have been assigned. He asked which ones would cover the flaws but got no reply, and a search of the U.S. National Vulnerability Database on December 21 returned no record naming the chain.

## Getting the fixes

Because the fixes ship in the Google Messages app rather than in an Android security update, the only way to get them is to keep the app current through the Play Store, and phones with automatic updates enabled will already have them.

## Caveats

- The chain is a research demonstration by a single external researcher; the post reports no real-world attacks using the technique, and no CVE identifiers have been assigned. The capability should not be read as evidence of an in-the-wild exploit.
- Digregorio says the chain is not fully reliable: the memory-corruption step depends on heap conditions that do not always align and on addresses specific to the Pixel 9 Pro XL build he tested. The build-by-build account of which fixes landed is his own "best-effort reconstruction," made with help from an AI model across 47 public versions, not an official Google changelog.
- All technical details of the chain, the build numbers and the reward amounts come from the researcher's analysis as reported by The Hacker News; the researcher's own writeup was not fetched directly for this article, and Google has not published a public statement on the chain.
- The $5,000 "novelty bonus" is the wording of the reward as quoted in the report; Google's Mobile Vulnerability Reward Program has separate criteria for bug-bounty awards.
- The front-matter date follows The Hacker News report's publication timestamp (December 21, 2026, 18:09 UTC / December 22, 01:09 in Bangkok); the researcher's technical analysis carries the same December 21 date without a stated time.

## Sources

- [The Hacker News: "Researcher Chains RCS Attachment Flaw to Zero-Click Code Execution in Google Messages"](https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html): Swati Khandelwal, The Hacker News, December 21, 2026 (18:09 UTC per the feed); fetched in full; the carrier report of Gabriele Digregorio's technical analysis, including the chain description, the Pixel 9 Pro XL test, the build-by-build fix table, the Mobile VRP disclosure timeline and the $5,000 novelty bonus
- [Gabriele Digregorio's technical analysis of the chain](https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html): the primary source referenced by The Hacker News, published December 21, 2026; not fetched directly for this article, its contents are carried here as reported by The Hacker News

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).