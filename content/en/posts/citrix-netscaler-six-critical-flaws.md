---
title: "Citrix has patched six critical flaws in NetScaler ADC, NetScaler Gateway and NetScaler Console, four of them in the appliance software with scores up to 9.4 including an authentication bypass, and the company says its new AI-assisted code analysis helped uncover them before the release"
date: 2026-12-11T14:06:00+07:00
lastmod: 2026-12-11T14:06:00+07:00
categories: ["Technology"]
tags: ["Citrix", "NetScaler ADC", "NetScaler Gateway", "NetScaler Console", "CVE-2026-141110", "CVE-2026-141111", "CVE-2026-141112", "CVE-2026-141113", "CVE-2026-141122", "CVE-2026-141123", "RCE"]
description: "Citrix published security updates for six critical vulnerabilities in customer-managed NetScaler products on December 11, 2026: CVE-2026-141110 (CVSS 9.4) is an unauthenticated authentication bypass on NetScaler ADC, Gateway and SVM, three 9.3-rated memory-handling flaws can lead to denial of service and potential remote code execution, and two 9.4-rated NetScaler Console flaws allow overflow and injection attacks including privilege escalation to root."
summary: "Fixed releases are 14.1-73.64 and 13.1-64.43 for the appliance products plus FIPS variants, and 14.1-74.36 for NetScaler Console; Citrix says it is not aware of any exploitation but stresses that its devices remain attractive targets; the company credits its expanded secure development lifecycle, which now integrates AI-assisted code analysis, for the deeper reviews that surfaced the flaws."
images: ["images/citrix-netscaler-six-critical-flaws-480.webp", "images/citrix-netscaler-six-critical-flaws-800.webp", "images/citrix-netscaler-six-critical-flaws-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/citrix-patches-six-critical-netscaler.html"
---

Citrix has published security updates addressing multiple critical flaws in customer-managed NetScaler ADC, NetScaler Gateway and NetScaler Console products, announced December 11, 2026. Four vulnerabilities affect the appliance software and two affect the management console, all rated critical.

## The appliance flaws

The critical-rated vulnerabilities affecting NetScaler ADC (formerly Citrix ADC), NetScaler Gateway and NetScaler SVM are:

- CVE-2026-141110 (CVSS score: 9.4) - an unauthenticated attacker can bypass authentication controls to access restricted resources on the appliance; requires access to the NetScaler SVM Management IP.
- CVE-2026-141111 (CVSS score: 9.3) - multiple memory-overflow vulnerabilities in NetScaler Gateway and AAA virtual-server handling can lead to unpredictable behavior, including denial-of-service and potential remote code execution; requires the device to be configured as a Gateway or an AAA virtual server.
- CVE-2026-141112 (CVSS score: 9.3) - multiple memory-overflow vulnerabilities in Load Balancing (LB) and Content Switching (CS) virtual-server traffic handling with the same potential outcomes; requires lb or cs vserver configuration, an authoritative DNS deployment with ADNS services, or a large-scale NATting deployment with sip or rtsp ALG enabled.
- CVE-2026-141113 (CVSS score: 9.3) - multiple memory-safety vulnerabilities in feature-specific datapaths (LSN/CGNAT, stateful NAT64, IP-in-IP/GRE/VXLAN/Geneve tunnels, DHCP client, LLDP, SASP, HA, cluster netprofile) that can lead to information disclosure, denial-of-service and potential remote code execution; requires the specific feature to be configured.

The issues are addressed in NetScaler ADC and Gateway 14.1-73.64 and later 14.1 releases, 13.1-64.43 and later 13.1 releases, the FIPS variants 14.1-73.64 FIPS and 13.1-37.296 (for 13.1-FIPS and 13.1-NDcPP), and NetScaler SVM 14.1-73.64 and 13.1-64.43 with later releases of each branch.

## The console flaws and the AI-assisted review

Two critical NetScaler Console flaws shipped with patches in the same release cycle: CVE-2026-141122 (CVSS score: 9.4), multiple memory-overflow vulnerabilities in NetScaler Console and its Agent that can lead to denial-of-service and potential remote code execution, and CVE-2026-141123 (CVSS score: 9.4), multiple injection vulnerabilities that could allow a low-privileged user or attacker to escalate privileges to root; both require access to the NetScaler Console IP and are addressed in NetScaler Console 14.1-74.36 and later releases.

Citrix said it is not aware of any exploitation of the announced vulnerabilities. Notably, the company attributes the depth of this release to a change in how it builds software: "Cloud Software Group has expanded its secure development lifecycle by integrating advanced, AI-assisted code analysis to proactively identify and remediate potential vulnerabilities," the company said, adding that the updates "reflect these deeper reviews across our codebase". Citrix strongly recommends upgrading because the released software contains additional security fixes designed to enhance the security posture of NetScaler.

## Caveats

The CVSS scores and the remote-code-execution potentials are the vendor's own ratings, and several flaws require specific configurations or access levels to be reachable. "Not aware of any exploitation" is Citrix's statement as of the announcement; Citrix devices have been attractive targets in the past. The technical descriptions come from the THN report of the Citrix advisory; this newsroom fetched the THN article in full on December 20 and did not fetch the Citrix knowledge-base article itself.

## Sources

- [The Hacker News: Citrix Patches Six Critical NetScaler Flaws That Could Allow RCE and Authentication Bypass](https://thehackernews.com/2026/12/citrix-patches-six-critical-netscaler.html): fetched in full; Ravie Lakshmanan, December 11, 2026, 12:36 IST, the timestamp used for the front matter; the six CVEs, the fixed versions, the preconditions and the AI-assisted analysis quote

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 11, 2026 · Last updated: December 11, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).