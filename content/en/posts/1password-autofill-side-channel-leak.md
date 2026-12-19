---
title: "Terra researchers show 1Password's autofill menu leaked names, emails and card digits to any website, and email addresses still leak on default settings"
date: 2026-12-19T02:54:51+07:00
lastmod: 2026-12-19T02:54:51+07:00
categories: ["Technology"]
tags: ["1Password", "browser extension", "side-channel attack", "autofill", "shadow DOM", "Terra", "Oren Yomtov", "HackerOne", "credential security"]
description: "Oren Yomtov, a researcher at the offensive security platform Terra, found that 1Password's browser extension, in its default configuration, leaked users' names, email addresses and the first and last four digits of saved payment cards to any website they visited while the vault was unlocked, by measuring the height of the extension's autofill menu as it filtered suggestions. 1Password fixed the card-digit leak in version 8.12.48.25 and the name leak in version 8.12.50.20, but email addresses still leak on default settings, according to Terra's report of December 17, 2026 and a BleepingComputer report of December 18."
summary: "The attack works one character at a time: a malicious page writes a guess into its own form field and checks whether the autofill menu is still rendered, because the menu shrinks as entries that do not match drop out; each try takes a single rendering frame, and Terra says it extracted the first and last four digits of three cards in about 15 seconds and a full email address in under 30. Yomtov reported the issue through 1Password's HackerOne bug bounty in October 2026; 1Password confirmed the inference path, kept field matching for names and emails with what it called accepted residual exposure, then removed name matching and added an optional setting in 8.12.50.20. BleepingComputer tested Terra's demo page in Chrome and Edge and could not reproduce the leak, while observing the demo report that 1Password had stopped responding before activity resumed."
images: ["images/1password-autofill-side-channel-leak-480.webp", "images/1password-autofill-side-channel-leak-800.webp", "images/1password-autofill-side-channel-leak-900.webp"]
image_credit:
  description: "News illustration from www.terra.security: original image from the source article page"
  credit: "Original image: www.terra.security (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.terra.security"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.terra.security/blog/1leak-1password-autofill-leak"
---

The 1Password browser extension leaked users' names, email addresses and the first and last four digits of saved payment cards to any website visited while the vault was unlocked, in its default configuration, according to researchers at the offensive security platform Terra, who reported the issue through 1Password's bug bounty program in October 2026 and published their findings on December 17, 2026.

## How the leak works

The page cannot read the extension's autofill menu: 1Password draws it inside a closed shadow root, a part of the page that the page's own JavaScript cannot look into, and that protection holds, Terra's report says. But the menu's height leaks information, because 1Password filters the menu as the user types: entries that do not contain the text in the field drop out and the menu gets shorter. A malicious page can focus one of its own inputs to open the menu, write a guess into it, and then ask the browser which element sits at points below the field to measure where the menu ends.

"If the menu is gone, nothing you saved contains that guess, and the page drops it. If the menu is still there, something you saved does, and the page adds one more character and tries again," Terra researcher Oren Yomtov explains. Each try takes a single frame of rendering, and the whole brute force can run with the page's field and the 1Password menu completely hidden, using a technique Yomtov took from Marek Tóth's DOM-based extension clickjacking research presented at DEF CON 33. On Terra's vault, the report says, it took about 15 seconds to extract the first and last four digits of three saved cards and less than 30 seconds to additionally extract a full email address; names came out the same way.

## What leaked and what is fixed

Terra's report gives a status table: the user's full name, or however saved identities are labeled, is fixed in version 8.12.50.20; the first and last four digits of each saved card are fixed in version 8.12.48.25; email addresses still leak on default settings. The timeline: Yomtov reported the issue in October 2026 against extension version 8.12.41.1 on default settings, and 1Password later confirmed that a page can use inline suggestions to infer saved information without autofilling an item. On December 1, 2026, version 8.12.48.25 fixed the card leak by making card suggestions match on the item's title instead of the card number. For names and email addresses, 1Password told Terra it had "decided to retain field matching and accept the residual exposure for those fields". On December 8, 1Password said it would remove first and last name matching from identity suggestions and add a setting for email and username suggestions; version 8.12.50.20 shipped with both changes on December 15, and Terra tested it: names no longer leak, email addresses still do.

The new setting, "Show emails and usernames in autofill suggestions", sits under Settings, Autofill & save, Suggestions, is on by default, and has to be turned off manually. Terra also notes that 1Password's own advisory on clickjacking says "no webpage can directly access your information without interaction with the browser extension's autofill element", while Terra's demo page read data with no interaction at all.

## Independent testing found no leak

BleepingComputer tested Terra's demo page, which runs entirely in the browser and sends nothing to a third party, with the 1Password extension on Google Chrome and Microsoft Edge, and no data leaked while the vault was open with all suggestion options active and a vault storing up to 10 logins. BleepingComputer could not explain why its tests failed, but observed the demo page reporting that 1Password had stopped responding, followed by a 25-second pause before brute-force activity resumed; at the end of testing the demo showed 26 data recovery attempts on Edge and 12 on Chrome. BleepingComputer reached out to 1Password for comment and had not received a response at the time of its report.

## What users can do

Terra's recommendation: update the extension to the latest version, turn off "Show emails and usernames in autofill suggestions" under Settings, Autofill & save, Suggestions, and then use its demo page with the vault unlocked to see what still leaks. The demo page is at 1leak.orentest.workers.dev.

## Caveats

- The residual email-address exposure on version 8.12.50.20 is Terra's finding; 1Password has not publicly commented on the report, and BleepingComputer's independent test could not reproduce any leak.
- No CVE identifier is associated with the issue in either report; it was handled through the bug bounty program.
- The 15- and 30-second figures are Terra's measurements on its own vault.

## Sources

- [Terra: 1Password's Autofill Menu Leaked Your Name, Email and Card Digits to Any Web Page](https://www.terra.security/blog/1leak-1password-autofill-leak): fetched in full; primary; December 17, 2026, by Oren Yomtov; the attack mechanism, the fix timeline and version numbers, 1Password's stated position, the setting location and the demo page
- [BleepingComputer: Side-channel attack could leak 1Password vault data to any site](https://www.bleepingcomputer.com/news/security/side-channel-attack-could-leak-1password-vault-data-to-any-site/): fetched in full; December 18, 2026, 2:54 PM, by Bill Toulas; the independent Chrome/Edge test results, the stopped-responding observation and the attempt counts
- [1Password advisory on clickjacking](https://support.1password.com/kb/202508): linked from the Terra report; the quoted wording verified via the report
- [Marek Tóth: DOM-based extension clickjacking](https://marektoth.com/blog/dom-based-extension-clickjacking/): linked from the Terra report; the hiding technique's origin, presented at DEF CON 33
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).