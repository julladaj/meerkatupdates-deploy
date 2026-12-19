---
title: "Suspected Iranian campaign used fake Atlantic Council and CBS News pages to deliver macOS and Windows backdoors, Iru says"
date: 2026-12-18T18:37:38+07:00
lastmod: 2026-12-18T18:37:38+07:00
draft: false
images: ["images/iran-randapp-fake-council-cbs-backdoors-480.webp", "images/iran-randapp-fake-council-cbs-backdoors-800.webp", "images/iran-randapp-fake-council-cbs-backdoors-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html"
categories: ["Technology"]
tags: ["Iru", "DotNetAgent", "RandApp", "ClickFix", ".NET NativeAOT", "cyber espionage", "Iran", "Atlantic Council", "CBS News", "macOS", "Windows"]
description: "A suspected Iranian cyber espionage campaign used lookalike Atlantic Council and CBS News pages to deliver macOS and Windows backdoors to people in the US foreign-policy community, according to new findings from the security firm Iru, reported by The Hacker News on December 18. Iru tracks the activity as the RandApp campaign and has identified no recipients or victims as of December 14. The Iran state nexus is assessed at moderate confidence; the targeting of think-tank fellows, former officials and outside experts at high confidence."
summary: "The lookalike Atlantic Council portal serves a fake Cloudflare check in the ClickFix pattern that tells Mac visitors to paste a command into Terminal, which downloads RandApp and installs DotNetAgent, a backdoor built with .NET NativeAOT, as a LaunchAgent masquerading as an update checker. The same lure sites serve Windows visitors a separate C++ backdoor, umpdc.dll, that shares no code with DotNetAgent but takes the same four command-and-control roles. Iru's machine-learning classifier flagged the December build on December 8, and 0 of 59 antivirus engines on VirusTotal detected it as of December 10."
---

A suspected Iranian cyber espionage campaign used lookalike Atlantic Council and CBS News pages to deliver macOS and Windows backdoors to people in the US foreign-policy community, according to new findings from the security firm Iru, reported by The Hacker News on December 18. Iru tracks the activity as the RandApp campaign, after the name of the macOS download those sites serve, and has identified no recipients or victims as of December 14.

## The lures: a fake Cloudflare check and a guest-invitation form

The campaign ran two invitation themes on lookalike sites. A meeting portal on a subdomain of atlanticcouncil[.]co, a domain the operator registered, carries the Atlantic Council's name, and a page on cbsnews[.]date imitates the guest-invitation form of the kind news programs send to outside experts. The operator registered the domains, and Iru found no evidence that systems belonging to the Atlantic Council, CBS News or the RAND Corporation were involved.

The lookalike Atlantic Council portal serves a copy of a Cloudflare challenge page titled "Just a moment...". The page follows the ClickFix pattern, in which a fake verification step tells the visitor to paste and run a command that the page has copied to the clipboard. On a Mac, the clipboard holds a curl command that saves the RandApp download as ~/app, runs chmod +x on it and executes it, then requests a verification path on port 7443. On Windows, the page stages four payload files in the browser's private file storage before the visitor pastes anything, and the copied command runs one of them in PowerShell.

Iru assesses with high confidence that the campaign targets the US foreign-policy community and the outside experts around it, because the lure and command-and-control domains of both builds name a policy institution, a news outlet or politics, and the lures copy the meeting and guest-booking routine of invited experts. "The July and December infrastructure point to the same audience," Iru security researcher Cristian Molina said. "Both lures mimic the meeting and guest-booking routines these experts follow in their work, routines that documented espionage campaigns have exploited since 2021."

## The macOS backdoor: DotNetAgent

The RandApp download installs DotNetAgent, a backdoor written in C# and compiled with .NET NativeAOT, which compiles the program into a native executable that holds no .NET intermediate language, so standard .NET decompilers such as ILSpy cannot open it and analysts have to reverse it as native code. Check Point Research documented the same format in Windows modules from separate activity in July 2026.

On launch, DotNetAgent checks whether it is already installed, copies itself into an update-checker folder under Application Support, makes the copy executable and writes a LaunchAgent plist that runs it every 300 seconds. It installs itself as com.updatechecker.myrandapp, masquerading as an update checker. The backdoor waits a random 60 to 120 seconds before each poll of its command-and-control server, and the C2 can task it with three actions: a shell command run through /bin/bash, a file download to a path the operator names, and the upload of a file from the Mac.

DotNetAgent stores its C2 domain and its HTTP headers as arrays of 64-bit integers that a decoding routine rebuilds at run time, so a string scan of the file finds neither. The December build's C2 domain decodes from the politicsurvey[.]com entry in Iru's indicator table, and the July build's from politicrand[.]org. When a poll gets no reply, the backdoor moves to the next letter-prefixed fallback name, from a to d per build; all eight fallback names were unregistered on December 11. The polling client sends headers that claim Firefox 120 on Windows 10 while pairing Firefox/120.0 with rv:109.0, a combination stock Firefox does not send, and its certificate-validation callback accepted a self-signed certificate in Iru's lab.

## The Windows counterpart: umpdc.dll

The same lure sites serve Windows visitors a separate backdoor, umpdc.dll, written in native C++. It shares no code with DotNetAgent and uses a different wire format, but its four command-and-control paths take the same four roles as DotNetAgent's: fetch a task, return command output, download a file and upload a file. That match suggests the operator built both clients against one server design, Iru said.

Static analysis shows the Windows stager setting up a COM hijack whose helper registers a scheduled task named "Check System Updates", configured to start a copy of DataExchangeHost.exe, a legitimate Windows component, from the backdoor's folder every 5 minutes. The placement suggests DLL side-loading, which Iru could not confirm. The files it stages through the browser's private storage include file2.t, aa.b, comdll.b and wsmsvc.b, and Iru's size-based match indicates wsmsvc.b likely carries umpdc.dll too, though VirusTotal holds no copy of that file.

## Attribution and timeline

Iru assesses the campaign cluster at high confidence and its Iran state nexus at moderate confidence. The nexus rests on three published patterns that this campaign matches: Proofpoint and Mandiant have documented Iranian groups sending foreign-policy experts fake event and meeting invitations since at least 2021, Proofpoint documented an Iranian state-aligned group using clipboard-prompt delivery in late 2024, and Check Point Research documented NativeAOT builds from an Iran-linked actor in July 2026. Each report covers separate activity, and Iru names no group for this one.

The timeline opens with the July C2 domain's registration on February 17, 2026, days before the US-Israel attacks on Iran commenced; Iru notes the dates only mark when the domains appeared, not when the targets were approached. cbsnews[.]date followed on May 20, and VirusTotal first recorded a RandApp build downloaded from it on July 5. The lookalike Atlantic Council portal was stored by VirusTotal on August 13, a second lookalike Atlantic Council domain followed in September, and Iru's machine-learning malware classifier flagged the December DotNetAgent build on December 8, when 0 of 59 antivirus engines on VirusTotal detected it as of December 10.

## Caveats

No confirmed recipients or victims have been identified, so the targeting assessment describes whom the campaign was built to reach, not whom it hit. The Iran nexus is moderate confidence, and third-party threat intelligence enrichment that attributes the campaign to an Iranian state-sponsored cluster was not used to raise that confidence. The Windows-chain details come from static analysis and VirusTotal sandbox runs, not lab execution, and the wsmsvc.b to umpdc.dll match rests on file size alone. The backdoor architecture, which lacks a built-in data collection component, suggests standing access for arbitrary commands and payloads rather than a one-shot theft tool.

## Sources

- [Iru blog: Iranian espionage campaign uses fake Atlantic Council and CBS News pages to stage macOS and Windows backdoors](https://www.iru.com/blog/randapp-iranian-espionage-campaign): fetched in full; primary source by Cristian Molina, dated December 17, 2026, including the executive summary, key findings, threat actor profile, attribution and confidence, timeline, delivery and execution observations, command protocol, Windows counterpart, mitigations, sample details and the full indicator tables
- [The Hacker News: Suspected Iranian Hackers Use Fake Atlantic Council and CBS News Sites to Deliver Backdoors](https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html): fetched in full; December 18, 2026 report by Ravie Lakshmanan, including the Molina quotes and the ClickFix delivery summary

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).