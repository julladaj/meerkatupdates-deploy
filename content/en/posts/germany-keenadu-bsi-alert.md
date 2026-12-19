---
title: "Germany's security agency is now warning Keenadu-infected tablets on their own screens, using the backdoor itself"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/germany-keenadu-bsi-alert-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Germany's security agency is now warning Keenadu-infected tablets on their own screens, using the backdoor itself\" (source file germany-malware.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html"
categories: ["Technology"]
tags: ["BSI", "Keenadu", "Android", "backdoor", "sinkholing", "firmware", "supply chain", "tablet"]
description: "Germany's Federal Office for Information Security (BSI) has begun displaying a warning on the screens of Android tablets infected with Keenadu, a backdoor that ships from the factory in the firmware of low-cost tablets. The agency sends commands to the malware itself over connections it has rerouted to its own servers, and the malware draws the warning on the screen. The notice removes nothing: an infected device still needs a clean firmware update."
summary: "The BSI began showing the warning on December 16, the first time the agency has warned users directly on their devices. Since May, under Section 16 of the BSI Act, German internet providers have rerouted traffic between infected devices and the attackers' control servers to BSI-operated servers, cutting the operators off from the malware. The warning cannot be closed for 15 seconds and a reminder stays in the status bar, but it asks for nothing and removes nothing. Keenadu sits in the firmware, beyond the reach of antivirus scans and factory resets, so the only fix is a clean firmware update from the manufacturer."
---

Germany's Federal Office for Information Security (BSI) has begun displaying a warning on the screens of Android tablets infected with Keenadu, a backdoor shipped from the factory in the firmware of low-cost tablets. The agency says it sends commands to the malware itself, over connections it has rerouted to its own servers, and the malware draws the warning on the screen. The notices began appearing December 16, the first time the agency has warned users directly on their devices; it has not said how many have been reached.

## How the agency talks to the malware

The operation began in May. Under Section 16 of the BSI Act, German internet providers were obliged to reroute traffic between infected devices and the attackers' control servers to agency-run servers, a technique called sinkholing. The attackers have lost access to those devices and cannot push new malware; contact attempts that land in the sinkhole are routed to the device's provider, which notifies its customers. Through the sinkholed connections, the BSI sent commands to the existing infections and made the malware deliver the message itself.

In English, the banner opens: "Potential malware has been detected on this device!", per the published code. It cannot be closed for 15 seconds, and once closed a reminder stays in the status bar. The BSI's Keenadu profile says the warning returns while the infection lasts, at the earliest 8 hours after the last one. The genuine notice asks for nothing: no tap on a link, no password, no banking details; a pop-up asking for any of those is not the agency's.

Displaying the notice involves no access to data stored on the device. The federal data protection commissioner (BfDI) approved the measure, stating that the malware can steal data and secretly enable cameras and microphones.

## What Keenadu is, and what to do

Keenadu came to light in a February disclosure by Kaspersky, which believes the code was planted during the firmware build process as part of a supply-chain attack; some infected firmware carried valid signatures and reached devices via over-the-air updates. The BSI's profile says Keenadu sits in central Android system libraries or preinstalled apps such as launchers, and acts as a loader that downloads further modules from a control server, so far mainly for advertising fraud and search redirection, and can be extended to full remote control. Kaspersky's analysis says the code injects itself into Zygote, the process that starts every Android app, so a copy runs inside every app.

Kaspersky's November telemetry report found Keenadu on more than 220,000 devices in the first ten months of 2026, from its own detections; Sophos counted more than 500 compromised devices across nearly 50 low-cost models in 40 countries as of March 4. Neither figure counts devices reached by the German operation. The backdoor sits in the firmware, where antivirus scans and factory resets do not reach it.

The agency's advice is to turn off Wi-Fi and mobile data, enter no passwords, banking details, or sensitive information on the device, ask the manufacturer whether a clean firmware update exists for the exact model, change passwords for email, Google, and banking from a different, trusted device, and install clean firmware or replace the device. After clean firmware is installed, the device counts as clean if 2 days pass without a new warning. A tablet that shows no warning is not proven clean either: the notice reaches only devices whose malware actually contacts the rerouted servers. Alldocube, named in the February research, has issued new firmware versions; Kaspersky says the ones it received are not infected.

## Sources

- [The Hacker News: Germany Sends Security Alerts to Keenadu-Infected Android Devices Using the Backdoor Itself (Swati Khandelwal, December 16, 2026)](https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html): fetched and verified in full; the reporting source, including the Kaspersky and Sophos figures, the BADBOX comparison, and the user advice
- [BSI press release: BSI informiert Betroffene über Schadsoftware-Infektionen (December 16, 2026)](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260316_BSI_informiert_Betroffene_Keenadu.html): fetched and verified in full (in German); the primary source, including the sinkholing description, the Plattner quote, and the legal basis
- [BSI botnet profile: Keenadu](https://www.bsi.bund.de/DE/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Botnetze/Steckbriefe-aktueller-Botnetze/Steckbriefe/Keenadu/keenadu_node.html): fetched and verified in full (in German); the warning behavior, the 8-hour and 2-day rules, the data-protection details, and the user advice
- [BSI-Bund/keenadu-notification (GitHub)](https://github.com/BSI-Bund/keenadu-notification): fetched and verified in full; the source code of the warning banner plugin, loaded through the malware's own plugin mechanism, and what it does not do
- [BfDI approval notice](https://www.bfdi.bund.de/SharedDocs/Kurzmeldungen/DE/2026/27_BSI_Keenadu.html), [Kaspersky's February technical analysis](https://securelist.com/keenadu-android-backdoor/118913/), [Kaspersky's November telemetry report](https://securelist.com/how-to-protect-against-preinstalled-android-malware/122093/), and [Sophos's analysis](https://www.sophos.com/en-us/blog/android-devices-ship-with-firmware-level-malware): linked from the sources; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).