---
title: "1Password says a fake job interview, not a vault break-in, led to the theft of some customer account records in its November incident"
date: 2026-12-18T13:04:58+07:00
lastmod: 2026-12-18T13:04:58+07:00
draft: false
images: ["images/1password-fake-job-interview-breach-480.webp", "images/1password-fake-job-interview-breach-800.webp", "images/1password-fake-job-interview-breach-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html"
categories: ["Technology"]
tags: ["1Password", "AgileBits", "data breach", "social engineering", "supply chain", "GitHub", "CrowdStrike"]
description: "1Password published two reports on December 17, 2026 explaining that a fake recruiter's coding exercise led to a stolen GitHub token and the deployment of malicious code that copied a subset of customer account records from its US environment; the company says encrypted vaults were not taken."
summary: "The root-cause report says the attacker moved from a developer's personal computer to a corporate Linux device, tagged unreviewed code as a release, and reached production in 24 minutes; it lists the fixes and notes a separate class action and an unrelated browser-extension flaw."
---

1Password has published the root cause of its November 2026 security incident, saying a fake job interview led an attacker to steal a developer's GitHub token and push malicious code that was deployed to a production service and used to download a subset of customer account records. The password manager said in two reports published on December 17, 2026 that it found no evidence that encrypted vaults or the keys that protect them were accessed or downloaded.

## From a fake interview to a stolen token

According to the company's root-cause report, the intrusion began on LinkedIn, where someone claiming to be a recruiter contacted one of 1Password's developers about a backend job at a large European financial technology company and sent a coding exercise. The developer ran the exercise on a personal computer on November 14, and it carried malicious code. From that computer, 1Password's investigation indicates, the attacker crossed an existing SSH connection to the developer's corporate Linux device and took a GitHub CLI OAuth token for the company's internal repositories. The Linux machine was running only part of the required security tooling. The stolen token was first used on November 17 to list and copy private repositories, two days before any code shipped. The company has not attributed the attack to any group.

## An unreviewed release reaches production

Merging code at 1Password required a second person's review, but shipping it did not: tag and release rules were set repository by repository, with gaps, and the deployment pipeline assumed that any release tag pointed to approved code. On November 19, the attacker tagged their own unreviewed commit as a release, and the pipeline built and deployed it. Five pushes produced three live deployments in 21 minutes, all to one backend service, per the company's technical analysis. The first malicious version went live at 13:46:49 UTC and wrote its first export files one second later; the first files were downloaded via the content delivery network at about 13:53, and responders rolled back the service at 14:11, 24 minutes after the code went live.

Revoking the stolen token did not end the intrusion, because the attacker had also rewritten workflows on unprotected branches, causing continuous-integration runs to log repository secrets. Those logs exposed three GitHub App private keys with write access to code and releases, which the attacker turned to after the revocation, the report says, trying 11 times in two minutes to unsuspend one of the Apps. No later release reached production, and the last trace of the attacker's activity is dated November 26.

## What was taken, and what was not

1Password traced the downloads to rows from two database tables, users and file_references, in its US hosting environment. Accounts hosted in its Canadian, European and other regions were not affected, and not every user record was taken. The user rows held names, email addresses, language settings, account identifiers, and metadata such as permissions and preferences, along with sign-in material: public keys, Secure Remote Password (SRP) parameters, the non-secret format and identifier at the start of a Secret Key, and tokens used in verification emails. The file rows connect item and vault identifiers and carry no file names or contents.

In its root-cause report, the company writes: "We have concluded that encrypted vaults were not taken." The conclusion rests on its review of access logs, the attacker's activity, and the malicious code itself. The SRP verifier alone cannot sign someone in or read a vault, and a token alone cannot open an account; completing an invitation or recovery also requires a single sign-on login or a code sent to the user's email, and those codes were lengthened in November from six digits to ten letters and numbers. A review found no tampering with the web app, the client apps, the browser extensions, the command-line tool, the SCIM Bridge, or software updates, and no production code-signing or release keys were exposed.

## The fixes, and two loose ends

The fixes, set out in the root-cause report, close each gap in turn: inbound remote access to corporate devices, already against company policy, is now blocked by a technical control, and Linux work machines must run the full security stack, with internal use of Linux corporate devices being deprecated. In the pipeline, only approved release automation can create release tags, every change needs pull-request approval, and publishing credentials are now issued per job, tied to reviewed code and a single repository. The company engaged CrowdStrike to validate its investigation, containment and remediation, and said it has found no evidence so far that contradicts its conclusions.

Two items sit alongside the breach. A customer, Mark De Santis, filed a proposed class action against AgileBits Inc., the Toronto company that does business as 1Password, in federal court in Texas on December 2, alleging negligence; the complaint gives no count of affected people, and the company has not said how many users or organizations are affected. Separately, the security company Terra published research on "1Leak", a flaw in the 1Password browser extension unrelated to the breach, where any web page opened while a vault was unlocked could infer saved information from the autofill suggestions; Terra says card digits were fixed on December 1 and name matching removed in version 8.12.50.20, but email addresses still leak under default settings.

## Caveats

This article summarizes 1Password's own root-cause and technical-analysis reports and the reporting around them. The incident details, timeline and fixes are self-reported by the company, and the number of affected users or organizations has not been disclosed. The attacker has not been identified; 1Password says several traits of the operation, including user agents tied to an AI coding tool called OpenCode, make AI assistance plausible rather than proven. The separate "1Leak" browser-extension research is unrelated to the breach.

## Sources

- [1Password: November 2026 security incident: Root cause and remediation](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026): the primary source, fetched in full, including the timeline, the what-was-taken table, the SRP and verification-token explanations, the lessons learned and the full remediation list
- [1Password: Technical analysis of the November 2026 security incident](https://1password.com/blog/security-incident-technical-analysis-nov-2026): the detailed timeline and attack mechanics; linked from the root-cause report
- [1Password: Update on a security incident involving 1Password's backend systems](https://1password.com/blog/update-on-nov-2026-security-incident): the November 25 disclosure; verified via the search index
- [The Hacker News: 1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft (December 18, 2026)](https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html): fetched in full, including the 21-minute and 24-minute timings, the three GitHub App keys, the class action and the "1Leak" research
- [PCMag: 1Password Traces Hack to Developer Scammed by Fake Job Interview](https://pcmag.com/news/1password-traces-hack-to-developer-scammed-by-fake-job-interview): the GitHub CLI OAuth token detail; verified via the search index
- [Analytics India Mag: Fake Job Interview Leads to 1Password's Customer Data Breach](https://analyticsindiamag.com/ai-news/a-fake-job-interview-led-to-1passwords-customer-data-breach): the December 17 root-cause publication date and the US-environment detail; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).