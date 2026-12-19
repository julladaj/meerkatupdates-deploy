---
title: "New Pendlock backdoor written in Rust runs only on attacker-approved computers"
date: 2026-12-16T22:16:11+07:00
lastmod: 2026-12-16T22:16:11+07:00
images: ["images/pendlock-rust-backdoor-480.webp", "images/pendlock-rust-backdoor-800.webp", "images/pendlock-rust-backdoor-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/new-pendlock-rust-backdoor-runs-only-on.html"
categories: ["Technology"]
tags: ["Pendlock", "Rust", "backdoor", "Bitdefender", "environmental keying", "OpsAgent", "AuditTeam", "AhsayCBS"]
description: "Bitdefender researchers have disclosed Pendlock, a Rust backdoor found in intrusions at a United Kingdom and an Italian organization that delivers its main implant only to computers the operator has approved. The design defeats sandboxes and hash-based detection, and Pendlock is a rewrite of OpsAgent, a toolkit Kaspersky has linked to the AuditTeam extortion group."
summary: "Pendlock was first detected in October 2026, according to Bitdefender. A small stager fingerprints the host and waits while the server holds it in pending state; only on approval does the machine receive the main implant, re-encrypted with a fresh key and locked to the computer name the stager reported, so a copy taken to any other machine exits immediately. In the United Kingdom, endpoint protection blocked every attempt and the operator rebuilt its loader three times in nine days. In Italy, an earlier implant ran, leading researchers to an older C++ version of the toolkit and to Orion, a Go-based Linux remote access trojan that shares the same back end."
---

A new Rust backdoor called Pendlock executes only on machines its operator has approved, a design that keeps sandboxes and hash-based detection from ever seeing the payload, according to research published by Bitdefender. The team detected it in two intrusions, at an organization in the United Kingdom and one in Italy, and first found the malware in October 2026.

## An approval gate before the payload

Pendlock arrives in two parts. The stager, a small Rust program, collects host details such as the computer name and the Active Directory domain name, encrypts them, and sends them to a command-and-control server disguised as a cloud SDK initialization request. The server holds the machine in "pending" until an operator approves it; if the reply is "denied," the stager exits and no payload is released. Bitdefender retrieved the implant from the live server under controlled conditions and said the delay of several minutes before release is consistent with a person approving each request, though an automated delay cannot be ruled out.

Once approved, the implant arrives re-encrypted with a fresh random key, so no two downloads share a file hash, and locked to the computer name the stager reported: the implant checks that name at startup and exits on any other machine. The loader is separately keyed to the victim's Active Directory DNS domain name, a technique called environmental keying that uses values present only on the target machine to constrain execution. MITRE notes in its ATT&CK framework that environmental keying can make sandbox detection, reverse engineering, and crowd-sourced analysis harder.

## Where it ran, and where it did not

In the United Kingdom, endpoint security blocked every attempt. The operator came back with a second build of the loader within half an hour and a third nine days later, three builds in nine days, and the implant never ran there. The commands that launched the chain came from another internal system running AhsayCBS, a backup product. The vendor patched two vulnerabilities in that product around the same time, and Bitdefender suspects but could not confirm they were used as the entry point, finding no evidence that the vendor or its product was otherwise involved.

In Italy, an earlier implant did run, from inside the Windows Remote Management plugin host. The same code and infrastructure led researchers to an older C++ version of the toolkit and to Orion, a Go-based Linux remote access trojan, all run from the same back end. Kaspersky has reported the C++ toolkit, OpsAgent, in attacks by AuditTeam, an extortion group whose ransom notes demand an "Audit & Consulting fee" in exchange for vulnerability reports. Kaspersky says the campaign, assessed to have begun in January 2026, infected dozens of organizations in Russia, Italy, the Philippines, Hong Kong, Senegal, Finland, and China.

## What the implant can do

Pendlock supports 40 commands covering interactive shells, file management, screenshot capture, keylogging, clipboard theft, code injection, credential theft, and in-memory execution of .NET programs and Windows executables, plus peer-to-peer links so a machine without internet access can be controlled through another host. It blinds Event Tracing for Windows, makes Windows kernel calls through instructions inside ntdll, and installs no persistence mechanism of its own; the stager loads the implant reflectively, leaving no file on disk. Bitdefender found no ransomware or ransom note on either victim and did not attribute the attacks to any known group.

## Sources

- [The Hacker News: New Pendlock Rust Backdoor Runs Only on Attacker-Approved Computers to Evade Detection (Ravie Lakshmanan, December 16, 2026)](https://thehackernews.com/2026/12/new-pendlock-rust-backdoor-runs-only-on.html): fetched and verified in full; the reporting source, including the Kaspersky and MITRE material
- [Bitdefender Business Insights: Pendlock: A Rust Implant That Only Unlocks for Its Victim (Victor Vrabie, December 15, 2026)](https://businessinsights.bitdefender.com/pendlock-rust-implant-malware-research): fetched and verified in full; the primary source, including the approval gate, the two locks, the UK and Italian timelines, and the attribution limits
- [Securelist: The forced audit: how AuditTeam's OpsAgent framework masks ransomware as consulting (Vladimir Nestor, November 18, 2026)](https://securelist.com/auditteam-opsagent-forced-audit/122031/): fetched and verified in full; the OpsAgent and AuditTeam attribution, campaign timeline, and module details
- [MITRE ATT&CK: Environmental Keying (T1480.001)](https://attack.mitre.org/techniques/T1480/001/): linked from the article; not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 16, 2026 · Last updated: December 16, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).