---
title: "Hackers breached the U.S. Justice Department's emergency alert system using AI-assisted attack tools, researchers say"
date: 2026-12-18T04:00:00+07:00
lastmod: 2026-12-18T04:00:00+07:00
images: ["images/doj-emergency-alert-ai-breach-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Hackers breached the U.S. Justice Department's emergency alert system using AI-assisted attack tools, researchers say\" (source file usdept.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html"
categories: ["AI"]
tags: ["cybersecurity", "government", "AI attack tools", "ARTEX", "NemesIIS", "CVE-2026-142748", "data breach", "Gambit Security"]
description: "Hackers broke into a U.S. Justice Department system used to send emergency alerts to federal personnel, copying files believed to include employees' phone numbers and text communications. The intrusion was found by Gambit Security after the attackers left logs on a server running ARTEX, a tool that uses multiple AI models to carry out cyberattacks. It is part of a wave of attacks exploiting the NemesIIS flaw that hit roughly 80 U.S. government agencies."
summary: "The U.S. Justice Department's emergency alert system was breached in a wave of AI-assisted attacks on government servers. Attackers used ARTEX, an AI attack tool, to copy files including phone numbers and text messages of federal personnel, before the legacy system was taken offline on December 13. The same wave, built on the NemesIIS flaw (CVE-2026-142748), left web shells on 81 U.S. government servers in under 13 hours, according to operator records found by Infrawatch."
---

Hackers broke into a U.S. Justice Department system used to send emergency alerts to federal personnel, according to security researchers and people familiar with the incident. Files copied from the system's databases are believed to include employees' phone numbers and text communications. The department has taken the system offline and says it was already being retired.

"The incident that occurred impacted a legacy system that was being decommissioned," a department spokesperson said in an emailed statement. "It has been taken offline. The matter is under investigation, and there are no significant service disruptions to report at this time."

## How the breach was found

The intrusion was found by Eyal Sela, research lead at Gambit Security, an Israeli cybersecurity firm, after the hackers left their own logs on a server running ARTEX, a tool that uses multiple AI models to carry out cyberattacks. The firm declined to name the victim, but a source with knowledge of the attacks told Forbes that the target was the department's alert system, run by its Office of the Chief Information Officer, and that the logs indicated stolen data on federal law enforcement personnel.

The attackers copied files, including from the system's databases, on December 10 and used AI to study the system's weaknesses and identify other possible targets, according to a report reviewed by Politico. "We believe the data includes phone numbers as well as textual communication," the firm said in the report. The researchers alerted the department late last week, and the system's server, hosted on Amazon's GovCloud, was offline as of December 13.

The department has not yet said whether any files have been confirmed to have been taken, how many people are affected, or whether any alerts were missed while the system was offline. Another group of hackers put the same alert system on a target list but did not attack it, security company SOCRadar told Forbes, and SOCRadar has seen no successful breach of any departmental system in the activity it tracks.

## AI tools in the age of agentic attacks

The intrusion occurred during a wave of attacks on servers running Microsoft's Internet Information Services (IIS) web software and classic ASP.NET, exploiting a critical flaw called NemesIIS (CVE-2026-142748). The flaw allows an attacker to run code on such a server with a single web request and no login; patches were released with its disclosure on December 8. CISA added the flaw to the U.S. exploited-flaws catalog on December 9 with an entry noting known ransomware use, and mass exploitation followed within days.

"It's very bad," Sela said of the flaw. "It's the first serious vulnerability in an extremely popular system in the age of agentic attacks."

Microsoft said its analysts directly observed ARTEX in many of the NemesIIS attacks, and in earlier ARTEX attacks the tool's agents searched compromised servers for ASP.NET machine keys and database credentials. "The techniques are not new, but agentic offensive tools accelerate discovery, exploitation and post-compromise activity, increasing the need for layered, automated defenses alongside timely patching," Microsoft spokesperson Ben Hope said.

## The wider wave

Attackers left working web shells, scripts that keep remote access, on 81 U.S. government servers between December 9 and 10, in under 13 hours, according to exposed operator records that security company Infrawatch found on the attacker's own staging server. The firm believes a Chinese-speaking actor used ARTEX to run the intrusions; the counts are the operator's own records, and the report does not name the Justice Department. Reuters reported earlier this week that around 80 government agencies, including NASA, the Department of Energy and the U.S. Patent Office, were hit in the same wave, a count of organizations rather than servers.

Governments elsewhere have confirmed break-ins of their own. In Luxembourg, an attacker used NemesIIS on the evening of December 9 to break into an internet-facing server at the social security inspectorate, then reached other government servers and one on the state IT network; the affected servers were isolated and reinstalled. Austria's Interior Ministry said an AI-generated attack affected part of the network of its state protection and intelligence service, though the separate networks for classified material were unaffected. San Diego Superior Court said the flaw temporarily disrupted some public services, while court calendars kept running. Trend Micro said data leaked from one of its IIS servers exposed partner portal names, email addresses, usernames, and passwords; it reset the affected passwords.

## What defenders should do

Microsoft's guidance for the attacks is to install the December 8 .NET Framework update and the December 10 Windows and IIS update, which fixes a second exploited flaw, then reboot the server once. Restarting IIS or recycling application pools is not enough, and patching alone does not remove access gained with stolen machine keys, which should be replaced where compromise is suspected. Temporary controls such as firewall rules do not replace the updates.

## Sources

- [The Hacker News: Hackers Breach U.S. Justice Department Emergency Alert System Using AI-Assisted Attack Tools (Swati Khandelwal, December 17, 2026)](https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html): fetched and verified in full; the reporting base for this article, including all quotes, dates, and linked statements
- [Forbes first report](https://www.forbes.com/sites/thomasbrewster/2026/12/16/justice-department-hit-in-massive-ai-powered-cyberattack-wave/) and [Politico report](https://www.politico.com/news/2026/12/16/doj-cyberattack-legacy-system-ai-microsoft-01216051): linked from the report; not fetched individually
- [Reuters on the Justice Department statement](https://www.reuters.com/world/us-justice-department-targeted-ai-powered-cyberattacks-forbes-reports-2026-12-16/), [Infrawatch on the operator records](https://infrawatch.com/blog/artex-us-government-servers-nemesiis), the [Luxembourg crisis-unit statement](https://infocrise.public.lu/en/actualites/2026/la-cerc-salue-la-reactivite-face-aux-vulnerabilites-php1.html), the [Austrian ministry statement](https://www.bmi.gv.at/news50cc.html?id=6a53575a534b494d372f553d), the [San Diego court notice](https://sdcourt.ca.gov/news/san-diego-superior-court-computer-systems-affected-global-cybersecurity-incident), the [Trend Micro notice](https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html), and [Microsoft's technical guidance](https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/): linked from the report; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).