---
title: "A flaw in the GNU C Library that has existed since November 2000 could let a local attacker gain elevated privileges through setuid programs on Ubuntu and Debian, the glibc maintainers disclosed on December 8, 2026; tracked as CVE-2026-136270 with a CVSS score of 7.8"
date: 2026-12-09T21:54:00+07:00
lastmod: 2026-12-09T21:54:00+07:00
categories: ["Technology"]
tags: ["glibc", "CVE-2026-136270", "Ubuntu", "Debian", "Linux", "privilege escalation", "setuid", "OUTPUT_CHARSET", "CVE-2023-4911"]
description: "glibc versions 2.2 through 2.44 fail to remove the OUTPUT_CHARSET environment variable from the environment passed to programs Linux runs in secure-execution mode, and a local attacker who can control that variable in a setuid program's environment may be able to escalate privileges; the issue carries the highest severity of four flaws disclosed in the project's advisories and fixed packages are out for Ubuntu and Debian."
summary: "Exploitation requires existing machine access, control of a program's environment and the ability to run standard setuid programs; Corgea's tests showed two katakana characters converted to ISO-2022-JP produced bytes reading as %s%s, but no public exploit and no exploitation in the wild were found; the same advisories cover CVE-2026-146837 (LANG message catalogs), CVE-2026-146838 (CP1255 overflow) and CVE-2026-145112 (regex double free), none addressed by this week's updates."
images: ["images/glibc-26-year-privilege-flaw-480.webp", "images/glibc-26-year-privilege-flaw-800.webp", "images/glibc-26-year-privilege-flaw-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html"
---

A flaw in the GNU C Library (glibc) that has existed since November 2000 could allow a local attacker to gain elevated privileges through setuid programs, the library's maintainers disclosed on December 8, 2026. glibc ships with major Linux distributions, and fixed packages are already out for Ubuntu and Debian. Tracked as CVE-2026-136270 (CVSS score: 7.8), the issue affects glibc versions 2.2 through 2.44.

## How the flaw works

The library fails to remove the OUTPUT_CHARSET environment variable from the environment passed to programs that Linux runs in secure-execution mode (AT_SECURE). Setuid binaries are the familiar example: they run with their owner's privileges instead of the user's. To exploit the flaw, an attacker must already have access to the machine, control a program's environment, and be able to run standard setuid programs. Because the flaw is in glibc itself, distributions built on a different C library, such as Alpine Linux with musl, are not affected unless they also install the vulnerable library.

The bug sits in how glibc handles translated text: OUTPUT_CHARSET selects the character encoding for translated messages, and in affected versions a value set by the user survives into secure-execution programs. Corgea, the security company that published a technical analysis, showed how the injection works: converting two katakana characters to the ISO-2022-JP encoding produced bytes that read as %s%s, and a test snippet that passed the converted text to printf consumed two injected arguments. The tests did not include an actual attack, no setuid program was targeted, and "We found no public exploit," the firm said. The technique also needs a translated message to reach printf as a format string, and an OUTPUT_CHARSET that is not ASCII-compatible.

The issue carries the highest severity score of the four flaws in the project's advisories and is credited to Ozgun Kultekin of Wakefield, a company that finds and patches software vulnerabilities. The earliest affected release, glibc 2.2, is dated November 10, 2000, which makes the vulnerable code roughly 26 years old in released versions, not a measure of how long known attacks have existed.

## Fixed packages

Ubuntu published a security notice with fixed libc6 packages for four releases, and a standard system update applies the changes: Ubuntu 26.10 (libc6 2.44-1ubuntu2.2), 26.04 LTS (2.43-2ubuntu2.8), 24.04 LTS (2.39-0ubuntu8.13) and 22.04 LTS (2.35-0ubuntu3.19). Debian has shipped fixes for two of its releases: Debian 13 trixie (glibc 2.41-12+deb13u6) and Debian 12 bookworm (2.36-9+deb12u15). As of the report's publication, Debian's testing branch forky was still listed as vulnerable, and Ubuntu's older releases including 20.04 and 18.04 LTS were marked as needing evaluation; a fixed Debian source package has been accepted into unstable.

Upstream, the fix is committed for glibc 2.45. The distribution packages carry it as a backport, so an installed glibc version below 2.45 does not by itself mean a system is vulnerable. Corgea advises rebooting after the update because running processes keep the old library loaded; for systems that cannot update yet, its fallback is to run untrusted CI jobs in containers or virtual machines that have no setuid binaries.

## Three more glibc flaws, and a precedent

No public reports of the flaw being exploited in the wild had surfaced as of publication, and it was absent from CISA's Known Exploited Vulnerabilities catalog. In October 2023, a different glibc flaw, Looney Tunables (CVE-2023-4911), exposed major Linux distributions to local privilege escalation through another environment variable, GLIBC_TUNABLES, in the library's dynamic loader.

The same advisories cover three more vulnerabilities, none addressed by this week's Ubuntu and Debian updates: CVE-2026-146837 (CVSS 7.0), where an attacker who can set the LANG variable can make a program load a message catalog from an arbitrary path through catopen(), possibly crashing the program or running code with its privileges (the path does not work against setuid or setgid programs, and the flaw goes back to glibc 2.0); CVE-2026-146838 (CVSS 7.4), a buffer overflow in wide-character conversion applying only to the CP1255 encoding used by a single locale; and CVE-2026-145112 (CVSS 3.7), a double free in the regular-expression code that triggers only when a memory allocation fails.

## Caveats

The severity scores, version ranges and package numbers come from the glibc advisories, the Ubuntu and Debian notices and Corgea's analysis as reported by THN; this newsroom fetched the THN article in full on December 20 and did not fetch the advisories individually. The 26-year figure counts the age of the vulnerable code in released versions, per the report. No exploitation in the wild was known at publication time and the situation may have changed.

## Sources

- [The Hacker News: 26-Year-Old glibc Flaw Could Let Local Attackers Escalate Privileges on Ubuntu and Debian](https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html): fetched in full; Swati Khandelwal, December 9, 2026, 20:24 IST, the timestamp used for the front matter; the flaw mechanics, Corgea's tests, package versions and the three related CVEs
- glibc security advisories (December 8, 2026), Ubuntu security notice and Debian advisory: cited via the THN article, not fetched individually
- Corgea technical analysis of CVE-2026-136270: cited via the THN article (linked from the report), not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 9, 2026 · Last updated: December 9, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).