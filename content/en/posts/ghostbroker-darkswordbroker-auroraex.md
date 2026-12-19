---
title: "ESET finds GhostBroker Android malware bundling 133 root exploits and DarkSwordBroker iOS malware in a fake investment platform"
date: 2026-12-17T17:00:00+07:00
lastmod: 2026-12-17T17:00:00+07:00
categories: ["Technology"]
tags: ["ESET", "GhostBroker", "DarkSwordBroker", "AuroraEx", "pig butchering", "Android malware", "iOS malware", "CVE-2026-43499", "CVE-2026-43284", "cryptocurrency theft"]
description: "ESET researchers have discovered two previously undocumented mobile malware families, GhostBroker for Android and DarkSwordBroker for iOS, distributed through AuroraEx, a fraudulent online investment platform that ESET believes is part of a pig-butchering scam. GhostBroker bundles 133 exploit profiles targeting device models, firmware builds and kernel versions, including recent flagships from Samsung, Google, vivo/iQOO, OPPO, Xiaomi, Redmi and OnePlus, and exploits two local privilege escalation flaws, CVE-2026-43499 (GhostLock) and CVE-2026-43284 (Dirty Frag), to root devices, live-stream their screens and let operators control them remotely. DarkSwordBroker masquerades as a free VPN app and targets the iOS keychain and the data of more than 150 cryptocurrency wallet apps."
summary: "ESET says GhostBroker is, to the best of its knowledge, the first publicly documented Android malware observed in the wild to incorporate an exploit targeting GhostLock; after rooting, it silently enables accessibility services, device administrator privileges and screen capture, then misuses the legitimate tool scrcpy for screen mirroring and a modified vitRemote for taps, swipes and text entry, re-running its exploits every 15 minutes and after reboots. DarkSwordBroker, disguised as a VPN named AuraTunnel, combines a kernel exploit associated with DarkSword with a modified keychain-decryption component from the P7 DarkSword variant, and on newer devices falls back to a public sandbox-escape proof of concept. The campaign appears targeted: registration on AuroraEx requires a promotion code, victims are approached through romance-baiting social engineering, and deposits are taken only in Tether via the TRON blockchain. ESET found few compromises in its telemetry and attributes that to the platform's invitation-only nature."
images: ["images/ghostbroker-darkswordbroker-auroraex-480.webp", "images/ghostbroker-darkswordbroker-auroraex-800.webp", "images/ghostbroker-darkswordbroker-auroraex-900.webp"]
image_credit:
  description: "News illustration from www.eset.com: original image from the source article page"
  credit: "Original image: www.eset.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.eset.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.eset.com/blog/en/research/trading-trouble-ghostbroker-roots-android-devices-darkswordbroker-targets-ios/"
---

ESET researchers have discovered two previously undocumented mobile malware families distributed through AuroraEx, a fraudulent online investment platform they believe is part of a pig-butchering scam: GhostBroker, an Android malware that bundles 133 exploits to root devices and remotely control them, and DarkSwordBroker, an iOS malware that targets the keychain and more than 150 cryptocurrency wallet apps, according to ESET's research report of December 17, 2026.

## GhostBroker roots Android devices

The GhostBroker Android app, detected as Android/GhostBroker, masquerades as an AuroraEx investment app and was never available on Google Play; victims were tricked into sideloading it from the platform's website. It bundles 133 exploit profiles targeting various device models, firmware builds and kernel versions, including recent flagships from Samsung, Google, vivo/iQOO, OPPO, Xiaomi, Redmi and OnePlus. The exploits target two local privilege escalation vulnerabilities in the Linux kernel: CVE-2026-43499, commonly called GhostLock, and CVE-2026-43284, known as Dirty Frag. Both are addressed by the November 5, 2026 Android security patch level, and the exploits appear to come from community rooting projects on GitHub rather than from the threat actors themselves.

"To the best of our knowledge, GhostBroker is the first publicly documented Android malware observed in the wild to incorporate an exploit targeting GhostLock," ESET says. Root privileges last only until the device reboots, so the malware re-runs its exploit chain on a 15-minute alarm and after every reboot through a boot receiver. Once rooted, GhostBroker silently enables its accessibility service, device administrator privileges and screen-capture functionality without the victim's approval, then misuses two legitimate tools: scrcpy to live-stream the screen, a technique ESET first observed in the TZRat Android malware, and a modified version of the open-source vitRemote project for taps, swipes, key presses and text entry. ESET believes the operators' goal is to spy on victims, obtain their credentials and ultimately steal funds, potentially beyond the fraudulent platform itself.

## DarkSwordBroker targets iOS wallets

The same website distributes DarkSwordBroker, disguised as a free VPN application named AuraTunnel. It incorporates a kernel exploit associated with DarkSword and a modified keychain-decryption component from the P7 DarkSword variant documented in October 2026. After kernel exploitation it collects the system keychain database and the device keybag, decrypts keychain entries on the device itself through a payload running in the securityd process, and targets the data containers of more than 150 cryptocurrency wallet apps, including Trust Wallet, MetaMask, Coinbase, Phantom, Rabby, Cake Wallet and imToken, plus Apple Notes; the collected data could include wallet recovery phrases and private keys. On newer devices with A19 or M5 chips, where Apple's Memory Integrity Enforcement may block the kernel exploit, DarkSwordBroker falls back to a public sandbox-escape proof of concept called bad_query, which impersonates an Apple service and abuses container-management interfaces; its developer says bad_query was patched in iOS 26.7 RC. ESET's main assessment is cryptocurrency theft.

## A targeted pig-butchering operation

AuroraEx presents itself as a trading platform for cryptocurrencies, forex, commodities and precious metals; the domain was registered in April 2025, the platform was operating by May 2025, and the broker-information site BrokersView concluded in October 2025 that AuroraEx appears to be a scam. Registration requires a promotion code, suggesting an invitation-only operation in which victims are approached individually through romance-baiting social engineering. Deposits are taken only in Tether (USDT) via the TRON blockchain, transactions that generally cannot be reversed. In October 2026 the operators announced a mobile app, then claimed a hacker attack had caused losses and suspended withdrawals, using those events as pretexts to push users to install the apps directly from the website instead of the official stores; they also announced a fictitious "AuroraEX 2027 Global User Summit" in Bangkok. ESET found the malicious APK on VirusTotal on November 2, 2026, after it was first submitted on October 30; the signing certificate was created October 20, 2026 and the app files were last modified October 29, 2026, around the time the operators announced availability.

The campaign appears relatively targeted: ESET detected few compromises in its telemetry and attributes this to AuroraEx's invitation-only nature. Chinese-language elements, including the iOS app's interface, suggest Chinese-speaking users may be among the primary targets, with operators subsequently expanding to Western victims; ESET could not establish the number or geographic distribution of victims.

## What users should do

Google Play Protect, enabled by default on Android devices with Google Play services, automatically protects against known versions of GhostBroker; ESET shared its findings with Google as an App Defense Alliance partner. On Android, users who installed the app should first deactivate the "AURORAEX" device administrator and the "vitRemote remote control" accessibility service, then uninstall the app and restart the device, and install the November 5, 2026 or later security patch. On iOS, users should remove the AuraTunnel app, delete any developer profile it installed under Settings, General, VPN & Device Management, and update iOS. ESET recommends that potentially affected users change passwords from a trusted device, use two-factor authentication, review financial transactions, and, where applicable, move cryptocurrency to a newly created, uncompromised wallet. Indicators of compromise are published in ESET's malware-ioc GitHub repository.

## Caveats

- The number of victims and the campaign's geographic distribution are unknown; ESET's targeted-campaign and Chinese-speaking-targets assessments are inferences from limited telemetry.
- "First Android malware with a GhostLock exploit" is ESET's assessment, qualified "to the best of our knowledge".
- ESET was unable to verify whether Memory Integrity Enforcement prevents the kernel exploit on newer iPhones; the bad_query fallback exists regardless.
- The AuroraEx platform remains offline in part: the distribution website was offline at the time of BleepingComputer's report.

## Sources

- [ESET Research: Trading in trouble: GhostBroker roots Android devices while DarkSwordBroker targets iOS](https://www.eset.com/blog/en/research/trading-trouble-ghostbroker-roots-android-devices-darkswordbroker-targets-ios/): fetched in full; primary; December 17, 2026, by Lukáš Štefanko and Lukáš Kolaja; all technical detail, the campaign timeline, victimology, mitigations and IoCs
- [BleepingComputer: New GhostBroker Android malware uses 133 exploits to root devices](https://www.bleepingcomputer.com/news/security/new-ghostbroker-android-malware-uses-133-exploits-to-root-devices/): fetched in full; December 17, 2026, 5:00 AM, by Bill Toulas; the sideloading distribution, the ESET quotes and the user advice
- [ESET malware-ioc repository: darkswordbroker_ghostbroker](https://github.com/eset/malware-ioc/tree/master/darkswordbroker_ghostbroker): linked from the ESET report; the published indicators of compromise and samples
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).