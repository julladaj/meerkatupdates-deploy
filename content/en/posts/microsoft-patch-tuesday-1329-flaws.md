---
title: "Microsoft closed out 2026 with fixes for a record 1,329 security flaws in its products in the December Patch Tuesday release, including two already-public vulnerabilities under active exploitation, and security researchers say AI-assisted discovery has helped inflate vulnerability volume across the industry"
date: 2026-12-09T13:22:00+07:00
lastmod: 2026-12-09T13:22:00+07:00
categories: ["Technology"]
tags: ["Microsoft", "Patch Tuesday", "CVE-2026-139934", "CVE-2026-145693", "CVE-2026-135312", "CVE-2026-20961", "CVE-2026-142748", "CVE-2026-145705", "NemesIIS", "IIS2Bleed", "Exchange", "Entra"]
description: "Of the 1,329 flaws Microsoft fixed, 811 were in Windows, 220 in Office, 104 in SQL Server, 78 in Developer Tools and 43 in SharePoint Server, plus 197 non-Microsoft vulnerabilities for a total of 1,526; two flaws under active exploitation were added to CISA's KEV catalog: CVE-2026-139934 (CVSS 9.8), an authorization flaw in Azure API Management, and CVE-2026-145693 (CVSS 9.3), a cross-site scripting flaw in Exchange Server."
summary: "Other notable fixes include CVE-2026-135312, a Windows Narrator lock-screen bypass needing physical access, and CVE-2026-20961, the Entra Connect Sync flaw researchers call Syncjacking that can escalate on-premises write access to Entra cloud tenant admin; the release also carries NemesIIS (CVE-2026-142748), an unauthenticated RCE in classic ASP.NET discovered with assistance from OpenAI's Daybreak models, and IIS2Bleed (CVE-2026-145705), an HTTP.sys out-of-bounds read; Tenable counts nearly 6,500 Microsoft CVEs patched this year, a 474% rise over 2025."
images: ["images/microsoft-patch-tuesday-1329-flaws-480.webp", "images/microsoft-patch-tuesday-1329-flaws-800.webp", "images/microsoft-patch-tuesday-1329-flaws-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/microsoft-patches-record-1329-security.html"
---

Microsoft closed out 2026 with fixes for a record 1,329 security flaws in its products in the December Patch Tuesday release published on December 9, 2026 (Thailand time), including two vulnerabilities flagged as publicly known at the time of the release. Of these, 811 flaws were addressed in Windows, 220 in Office, 104 in SQL Server, 78 in Developer Tools and 43 in SharePoint Server; the updates also address 197 non-Microsoft vulnerabilities, bringing the total to 1,526. More than 560 vulnerabilities are privilege escalation flaws, followed by 390 remote code execution flaws and 220 information disclosure flaws.

## The two exploited flaws

Two flaws, details of which are already public, have come under active exploitation:

- CVE-2026-139934 (CVSS score: 9.8) - an incorrect authorization vulnerability in Azure API Management that allows an unauthorized attacker to elevate privileges over a network.
- CVE-2026-145693 (CVSS score: 9.3) - an improper neutralization of input during web page generation, that is, cross-site scripting, in Microsoft Exchange Server that allows an unauthorized attacker to perform spoofing over a network.

Both were added to CISA's Known Exploited Vulnerabilities catalog, requiring federal agencies to apply the necessary mitigations by December 7 and 10, respectively. This newsroom confirmed both KEV entries on December 20: CVE-2026-139934 was added December 4, 2026, and CVE-2026-145693 December 7, 2026.

## The Narrator bypass and Syncjacking

Two other publicly disclosed flaws stand out. CVE-2026-135312 (CVSS score: 6.8) is an authentication bypass in Windows Narrator: an unauthenticated attacker with physical access to an affected device could use Narrator from the lock screen to bypass sign-in restrictions and run code in the context of the account used by the Windows sign-in experience, though the device must offer a Microsoft-account sign-in option. "In practice, it's likely that the Narrator component is simply an accessibility component which can be abused to circumvent an on-screen security control, so we must concede that there's no magic word which can unlock the PC," Adam Barnett, lead software engineer at Rapid7, said, noting that only Windows 11 24H2 or newer, or Server 2025, receive patches.

CVE-2026-20961 (CVSS score: 7.2) is an incorrect authorization in Microsoft Entra Connect Sync. Microsoft said successful exploitation could let an attacker escalate from write privileges on a synced on-premises Entra account to administrator privileges in the Entra cloud tenant, ultimately taking control of the affected Microsoft Entra ID account without user interaction: "This attack, often referred to as Syncjacking, leverages the synchronization process between on-premises and cloud environments to achieve full account takeover." Jack Bicer, director of vulnerability research at Action1, told THN that while the attacker needs high privileges, a successful attack could give full administrator control of Entra ID, allowing a threat actor to create backdoor accounts, read sensitive data, change security settings and lock out real administrators.

## NemesIIS, IIS2Bleed and the AI-assisted discovery angle

Another vulnerability of note is CVE-2026-142748 (CVSS score: 9.8), aka NemesIIS, unauthenticated remote code execution affecting Microsoft IIS running classic ASP.NET: specially crafted characters in an HTTP request path can be injected into the source ASP.NET generates during dynamic compilation, allowing attacker-controlled code to be compiled and executed on the server. Searchlight Cyber researcher Adam Kues, credited with reporting the flaw, said it was discovered following an in-depth review of Microsoft IIS with assistance from OpenAI's Daybreak models. "IIS instances with ASP.NET Framework ranging from Windows Server 2012 to Windows Server 2025 (all current versions) are vulnerable to NemesIIS," Kues said, and Searchlight Cyber told THN the flaw is entirely logic-based, does not rely on memory corruption and can be exploited with a single HTTP request. This newsroom covered NemesIIS exploitation separately in December.

Rounding off the release is CVE-2026-145705 (CVSS score: 7.5), codenamed IIS2Bleed, an out-of-bounds read in the HTTP.sys driver that could allow an unauthorized attacker to disclose information over a network. It affects every HTTP.sys build across Windows Server 2022, Windows Server 2025, Windows 11 and the Windows 11 Insider Preview, and researchers Pietro Foroni, Daniele Farronato and Alessio Dalla Piazza say it can be exploited to read server memory, such as web.config with its machineKey and connection strings, achieve remote code execution using the leaked machineKey, and trigger a denial-of-service condition. This newsroom also covered IIS2Bleed exploitation separately in December.

## The numbers in context

With the latest update, Microsoft has patched nearly 6,500 CVEs in its software portfolio this year alone, a 474% increase over 2025's total of 1,130 CVEs, Satnam Narang, senior staff research engineer at Tenable, told THN. "While we are certainly floored by the sheer number of CVEs patched each month, the actual number of CVEs that impact most organizations remains smaller by comparison," Narang added. Dustin Childs, head of Threat Awareness at the Zero Day Initiative, described raw volume as a vanity metric: "Because AI-assisted discovery has inflated vulnerability volume across the entire industry, disclosing the most bugs no longer indicates impact," Childs said. ZDI now measures speed to protection and how effectively it disrupts the markets where vulnerabilities are bought, sold and exploited.

## Caveats

The flaw counts, category breakdowns and CVE descriptions come from the Microsoft release and the expert comments as reported by THN; this newsroom fetched the THN article in full on December 20 and did not fetch the Microsoft advisory or the vendor blogs individually. The CISA deadlines of December 7 and 10 are as stated in the THN report; the current KEV catalog entries' required-action text references CISA's BOD 26-04 guidance rather than fixed dates in this newsroom's December 20 fetch. The 474% figure and the 6,500-CVE count are Tenable's, per Narang's statement.

## Sources

- [The Hacker News: Microsoft Patches Record 1,329 Security Flaws as Hackers Actively Exploit Two of Them](https://thehackernews.com/2026/12/microsoft-patches-record-1329-security.html): fetched in full; Ravie Lakshmanan, December 9, 2026, 11:52 IST, the timestamp used for the front matter; the counts, all CVE details, expert quotes and KEV deadlines
- [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog): fetched December 20, 2026 (catalog version 2026.12.18); CVE-2026-139934 (added December 4) and CVE-2026-145693 (added December 7) confirmed
- [meerkatupdates: IIS2Bleed exploitation](https://www.meerkatupdates.com/en/posts/iis2bleed-cve-2026-145705-exploitation/): this newsroom's separate December coverage of CVE-2026-145705 and NemesIIS mentioned in the report
- Microsoft December 2026 security update guide and vendor blogs: cited via the THN article, not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 9, 2026 · Last updated: December 9, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).