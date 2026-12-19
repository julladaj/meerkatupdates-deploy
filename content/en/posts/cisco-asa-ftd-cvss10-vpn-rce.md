---
title: "Cisco says a maximum-severity flaw in its ASA and FTD firewall VPN is being actively exploited"
date: 2026-12-17T01:49:03+07:00
lastmod: 2026-12-17T01:49:03+07:00
images: ["images/cisco-asa-ftd-cvss10-vpn-rce-480.webp", "images/cisco-asa-ftd-cvss10-vpn-rce-800.webp", "images/cisco-asa-ftd-cvss10-vpn-rce-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html"
categories: ["Technology"]
tags: ["Cisco", "ASA", "FTD", "CVE-2026-131524", "VPN", "remote code execution", "CISA", "KEV", "firewall"]
description: "Cisco disclosed CVE-2026-131524, a CVSS 10.0 remote code execution flaw in the VPN web server of its Secure Firewall ASA and FTD software, and said its security team became aware of active exploitation in November 2026. The flaw lets an unauthenticated remote attacker run code as root or crash the device. The fix has existed since a September hardening release, but the flaw only received its own CVE and public advisory on December 16."
summary: "Cisco published an advisory for CVE-2026-131524, a maximum-severity flaw in the VPN web server of Secure Firewall ASA and FTD software that an unauthenticated remote attacker could use to execute code as root or crash the device. The fix has been available since a September hardening release under Cisco's grouped-CVE disclosure model, and the flaw received its own CVE only when the exploitation became known. Cisco's PSIRT became aware of active exploitation in November 2026, and CISA has added the flaw to its Known Exploited Vulnerabilities catalog with a December 19 deadline for federal agencies. Four further VPN flaws disclosed alongside it are not covered by the September releases, so firewalls patched in September can still need the newer updates."
---

Cisco has disclosed that a maximum-severity flaw in the VPN software of its Secure Firewall ASA and FTD firewalls is being actively exploited. Tracked as CVE-2026-131524 with a CVSS score of 10.0, the flaw sits in the VPN web server, which runs when remote-access VPN is turned on, and could allow an unauthenticated remote attacker to execute arbitrary code as root or crash the device. Cisco's Product Security Incident Response Team (PSIRT) became aware of active exploitation in November 2026, according to the advisory, which was first published December 16.

## A patch that waited three months

The fix has existed since September 16, when it shipped in a scheduled hardening release. Under the disclosure model Cisco moved to in June, hardening releases go out on the first and third Wednesday of each month, and the bugs they fix share grouped CVEs by weakness class instead of getting individual ones. CVE-2026-131524 received its own CVE and a public advisory only on December 16. Cisco says the flaw was found during the resolution of a technical assistance center support case, and the advisory offers no workarounds. It does not say who is attacking, how many organizations were hit, when the attacks began, or what they achieved.

A device is vulnerable if it runs an affected release and has SSL VPN enabled, or IKEv2 remote-access VPN with client services enabled. The CVE record lists 133 affected ASA releases and 60 FTD releases, the oldest being ASA 9.16.1 and FTD 7.0.0. Secure FMC Software, the management product, is not affected. This is at least the third VPN flaw in ASA and FTD software reported as exploited this year, after flaws in August and October that could only be used to crash or reload devices.

## What to install, and four more flaws

The fixed releases include ASA 9.20.4.54, 9.22.3.50, and 9.24.10.3, plus hot fixes for FTD 7.4 and 7.6; full fixed builds for the remaining trains are planned for January 2027, and release trains marked migrate have no fixed build and must move to one that does. Cisco Secure Access, the company's cloud service, was also affected but has been fixed in the cloud, with no user action needed.

Four more VPN flaws were disclosed alongside CVE-2026-131524, in a separate SSL VPN advisory. The most serious, CVE-2026-131525 rated 7.4, is an authentication bypass: a rejected login can leave a leftover authentication handle, and an attacker who reuses it could connect without authentication. The others could let an attacker hijack another user's in-progress login (CVE-2026-131527, rated 6.8), block another user's password or multi-factor challenge from completing (CVE-2026-131526, 5.3), or take over another user's pending VPN session (CVE-2026-131529, 5.3). They apply only where SSL VPN is enabled and the tunnel group authenticates users interactively, such as by LDAP, RADIUS, or a local user database, and the September releases do not cover them. A firewall patched in September can therefore still need the newer updates.

CISA added CVE-2026-131524 to its Known Exploited Vulnerabilities catalog, giving U.S. federal civilian agencies until Saturday, December 19, to apply the fixes, and flagged it for forensic triage. Updating removes the flaw, not an intruder who already used it, so a firewall that sat exposed and unpatched needs a review as well as an update.

## Sources

- [The Hacker News: Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (Swati Khandelwal, December 16, 2026)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html): fetched and verified in full; the reporting source, including the CISA deadline, the affected-release counts from the CVE record, and the fixed-release tables
- [Cisco Security Advisory cisco-sa-asaftd-vpn-rce-r4rHZ4QV: Cisco Secure Firewall ASA and FTD Software VPN Web Server Remote Code Execution Vulnerability](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV): fetched and verified in full; the primary source, including the CVSS score, the vulnerable configurations, the November exploitation note, and the lack of workarounds
- [Cisco SSL VPN advisory cisco-sa-asaftd-authbypass-h79qD82x](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x), [September 2026 hardening advisory cisco-sa-hardening-asaftdfmc-uvpPROhN](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-asaftdfmc-uvpPROhN), and [CVE-2026-131524 record](https://www.cve.org/CVERecord?id=CVE-2026-131524): linked from the sources; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).