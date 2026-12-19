---
title: "Attackers exploited a critical Barracuda flaw to hijack email security gateways, gain root access, and erase logs, the company says"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/barracuda-esg-hijack-log-erasure-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Attackers exploited a critical Barracuda flaw to hijack email security gateways, gain root access, and erase logs, the company says\" (source file Barracuda.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html"
categories: ["Technology"]
tags: ["Barracuda", "Email Security Gateway", "CVE-2026-151754", "command injection", "email security", "Mandiant", "log erasure", "patching"]
description: "Barracuda said attackers exploited a critical command injection flaw in its Email Security Gateway appliances to gain root access, install persistent malicious files, and remove log entries, with exploitation affecting a limited number of appliances. The flaw, CVE-2026-151754, is fixed by patch BNSF-40690 and firmware 9.4.0.033; appliances on 9.1.x or earlier must upgrade. The company has not said when the attacks began or how many organizations are affected."
summary: "The flaw, tracked as CVE-2026-151754 with a CVSS 4.0 score of 9.2, is a command injection bug in a web component that handles the appliance's own mail logs without verifying a login; Mandiant, the Google-owned firm that disclosed the flaw, said the commands it runs may permit escalation to root. All ESG firmware versions before 9.4.0.033 are affected, and Barracuda said it has identified exploitation activity affecting a limited number of appliances. The patch prevents new attacks but does not remove malicious files or undo configuration changes, and the company is contacting customers whose appliances show signs of compromise."
---

Attackers have exploited a critical flaw in Barracuda Email Security Gateway (ESG) appliances to gain root access, install persistent malicious files, and remove log entries, Barracuda said on December 16. The appliances filter an organization's email. The company has released a patch and said it has "identified exploitation activity affecting a limited number of ESG appliances."

## The flaw

The flaw, tracked as CVE-2026-151754 (CVSS 4.0 score: 9.2), is a command injection bug that lets a remote attacker run operating-system commands on an appliance without a login. Exploitation requires network access to the appliance's web interface. The company has not said when the attacks began, how many appliances or organizations are affected, or whether the intruders reached any email or credentials.

All ESG firmware versions before 9.4.0.033 are affected. Patch BNSF-40690 covers the 9.4.x, 9.3.x, and 9.2.x branches; no patch will be released for 9.1.x and earlier, which must upgrade to firmware version 9.4.0.033. Barracuda automatically pushed the patch to appliances with automatic patching enabled and asked customers who disabled that feature to apply it manually as soon as possible. Because the patch fixes the three supported branches, a version number below 9.4.0.033 does not on its own mean an appliance is unpatched; the check that matters is whether BNSF-40690 is installed.

The vulnerable code is a web component that handles the appliance's own mail logs and does not verify a login, according to a technical advisory from Mandiant, the Google-owned firm that disclosed the flaw and assigned it a CVE identifier and severity score. An attacker who can reach the web interface can insert crafted text into the mail log, and the appliance executes the attacker's commands when the component processes that entry. Those commands run with the privileges of the appliance's web service, and "installed privileges may permit escalation to root," the firm said. Barracuda confirmed the flaw late last week and patched it on December 16, according to the firm's timeline.

## Patching, and checking for compromise

Moving an older appliance to the 9.4 branch also changes mail handling, according to the gateway's release notes: Bayesian databases from earlier versions are not used and must be retrained after the upgrade, and messages signed with rsa-sha1 now fail DKIM verification. Administrators who cannot patch immediately can reduce exposure by restricting access to the web interface to trusted networks; appliances whose web interfaces are not reachable from the internet are less exposed to this attack path.

Installing the patch prevents new attacks through this flaw. It does not remove malicious files or undo configuration changes an attacker may already have made on an appliance. Barracuda is contacting customers whose appliances show signs of compromise. Warning signs include unexpected files, unexpected scheduled tasks, and unexplained gaps in appliance logs; customers who see them or otherwise suspect a breach should contact the company's support team.

CVE-2026-151754 is separate from the two ESG flaws Barracuda disclosed on November 2, and the patches for those do not fix it. As of publication, the flaw is not listed in the KEV catalog of exploited vulnerabilities kept by the U.S. Cybersecurity and Infrastructure Security Agency (CISA), and the agency's assessment attached to the CVE record lists exploitation as none; the absence of either record is not evidence that the attacks did not happen. ESG appliances were also hit by a zero-day campaign in 2023 that prompted the company to urge customers to replace compromised appliances outright; nothing in the disclosures links the new attacks to that campaign.

## Sources

- [The Hacker News: Hackers Exploit Critical Barracuda Flaw to Hijack Email Security Gateways and Erase Logs (Swati Khandelwal, December 17, 2026)](https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html): fetched and verified in full; the reporting source, including the KEV status, the November 2 advisories, and the 2023 zero-day campaign context
- [Barracuda security advisory: Unauthenticated Command Injection Vulnerability in Barracuda Email Security Gateway (ESG), published December 16, 2026](https://trust.barracuda.com/security/cve-2026-151754): fetched and verified in full; the primary source, including the affected-version table, the BNSF-40690 patch guidance, and the signs-of-compromise advice
- [Mandiant Vulnerability Disclosure MNDT-2026-0059](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md): fetched and verified in full (retrieved via the repository's raw file); the technical advisory from the disclosing firm, including the CVSS 4.0 vector and the disclosure timeline of December 11 confirmation and December 16 patch
- [ESG 9.4 release notes](https://documentation.campus.barracuda.com/wiki/spaces/BSFv51/pages/6684682/Release%2BNotes) and [CVE-2026-151754 record](https://www.cve.org/CVERecord?id=CVE-2026-151754): linked from the sources; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).