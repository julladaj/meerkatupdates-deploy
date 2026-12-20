---
title: "Microsoft says attackers suspected of belonging to Russia's Turla espionage group use a Windows backdoor called ShadowWraith that compiles and runs C# source code sent by its operators in memory, so the malware's behavior is set after infection rather than fixed in the file"
date: 2026-12-12T16:44:00+07:00
lastmod: 2026-12-12T16:44:00+07:00
categories: ["Technology"]
tags: ["Microsoft", "Turla", "Secret Blizzard", "Storm-2453", "ShadowWraith", "Kazuar", "FrostyStash", "backdoor", "C#", "espionage"]
description: "Microsoft's threat intelligence team published an analysis on December 11, 2026 of ShadowWraith, a 64-bit .NET Windows backdoor used by Storm-2453, a cluster it assesses with moderate confidence as a sub-cluster of Secret Blizzard, the group other researchers call Turla; operators can send a block of C# code to run once or compile it into a module that stays in memory for reuse."
summary: "Each outgoing message is encrypted with a fresh 32-byte AES key wrapped with an RSA public key and signed, then passed through a configurable XOR obfuscation layer before going to the command server in a POST request; Storm-2453 mainly targets networks in Asia and the Middle East, with a second Secret Blizzard sub-cluster active in Ukraine; the report names no vulnerability, so the response is detection and hunting, with Defender signatures and a published deobfuscator for the FrostyMorph library."
images: ["images/microsoft-shadowwraith-csharp-backdoor-480.webp", "images/microsoft-shadowwraith-csharp-backdoor-800.webp", "images/microsoft-shadowwraith-csharp-backdoor-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/microsoft-details-shadowwraith-windows.html"
---

Attackers suspected of belonging to Russia's Turla espionage group are using a Windows backdoor called ShadowWraith that compiles and runs C# source code sent by its operators in memory on an infected machine, Microsoft said in an analysis reported on December 11, 2026. Because the code arrives from the operators, the backdoor's behavior is set after infection rather than being fixed in the file.

## How the backdoor works

Microsoft's threat intelligence team tracks the operators as Storm-2453, a cluster it "assesses with moderate confidence is a sub-cluster of Secret Blizzard," its name for the group other researchers call Turla. The operators can send a block of code to run once, or have the backdoor compile it into a module that stays in memory for reuse. Other commands change a module's polling interval, add or remove command-server settings, stop execution, or remove the implant and its traces from the machine.

The analysis focuses on a single sample, a 64-bit .NET executable. When it runs, the backdoor reads an XML configuration from a set file path or uses an encrypted copy built into the program; the team had seen only the built-in copy in use when it wrote the analysis. A configuration can hold several command servers. Each outgoing message is encrypted with a fresh 32-byte AES key, wrapped with an RSA public key from the configuration, and the hash of the encrypted message is signed so the server can verify it came from the implant. The result then passes through a second, configurable obfuscation layer, an XOR scheme in the samples analyzed, and goes to the server in a POST request.

## Targets and companion tools

Storm-2453 mainly targets networks in Asia and the Middle East, and both it and a second Secret Blizzard sub-cluster actively target networks in Ukraine, where much of the group's current activity is concentrated, according to the company. Microsoft says its main targets are foreign ministries, embassies, government offices, defense departments and defense companies, and that it collects documents, PDFs and email.

The second sub-cluster is what Microsoft calls its Kazuar sub-cluster, named after the backdoor it detailed in a May 14 analysis as the basis for rebuilding into a modular botnet; it mainly targets networks in Europe, Asia and South America. The same report covers two tools already in public view: FrostyStash, used by the Kazuar sub-cluster and known to Google Threat Intelligence Group as STOCKSTAY, made public June 25, which splits its work across a network component holding a WebSocket connection to the command server, a system component that runs tasks such as file collection, screenshot capture and command execution, and a bridge passing work between them via a local SQLite database; and FrostyMorph, the obfuscation library protecting both FrostyStash and Kazuar that Google researchers call K1MORPHER. Microsoft published a deobfuscator for FrostyMorph on December 11 in its deobfuscator repository on GitHub; the tool requires the .NET 10 SDK and a configuration file specifying the sample's decryption functions, and its README says to run it only in a sandbox.

## Detection and hardening

The report names no vulnerability, so the response is detection and hunting rather than patching. Microsoft Defender Antivirus names the samples Backdoor:Win64/ShadowWraith.A!dha and Backdoor:MSIL/ShadowWraith.B!dha, and Defender for Endpoint raises an alert called "Secret Blizzard actor activity detected". The rest of the report's hardening advice consists of Defender product settings and a firewall rule to block or restrict outbound RDP connections to public networks.

Secret Blizzard is the group whose Snake malware operations the U.S. CISA attributed to a unit within Russia's FSB's Center 16 on May 9, 2023, at the time of the Snake disruption.

## Caveats

The analysis does not say when the backdoor was first observed, how it reaches a machine, or how many organizations were affected. The Turla link is a suspicion carried by Microsoft's moderate-confidence Storm-2453 assessment, not a confirmed attribution. This newsroom fetched the THN report in full on December 20; the Microsoft security blog analysis, the GitHub deobfuscator repository and the Google STOCKSTAY disclosure are cited via that report and were not fetched individually.

## Sources

- [The Hacker News: Microsoft Details ShadowWraith Windows Backdoor That Compiles and Runs C# in Memory](https://thehackernews.com/2026/12/microsoft-details-shadowwraith-windows.html): fetched in full; Swati Khandelwal, December 12, 2026, 15:14 IST, the timestamp used for the front matter; the backdoor's design, targets, companion tools, detections and hardening advice
- Microsoft Security blog: ShadowWraith / Storm-2453 analysis: cited via the THN article, not fetched individually
- Google Threat Intelligence Group: STOCKSTAY / FrostyStash disclosure (June 25, 2026): cited via the THN article, not fetched individually
- CISA: Snake disruption attribution material (May 9, 2023), background on Secret Blizzard and FSB Center 16: cited via the THN article, not fetched individually
- Microsoft deobfuscator repository on GitHub (FrostyMorph deobfuscator, published December 11, 2026): cited via the THN article, not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 12, 2026 · Last updated: December 12, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).