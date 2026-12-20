---
title: "GitHub confirms that the May supply-chain attack on its internal repositories exposed customer-provided information in about 4,300 stolen repositories, roughly 500 more than first reported, and the affected enterprise customers have now been notified after the company completed its review"
date: 2026-12-11T19:00:00+07:00
lastmod: 2026-12-11T19:00:00+07:00
categories: ["Technology"]
tags: ["GitHub", "supply chain", "data breach", "TanStack", "Nx Console", "CVE-2026-48027", "TeamPCP", "Enterprise Server"]
description: "GitHub published the completed review of its May 2026 intrusion on December 10, 2026: attackers copied about 4,300 internal repositories, around 500 more than the earlier estimate, and the content review found customer-provided information such as account setup, support and platform administration records, with some names and business contact details; affected organizations were notified through their designated security contacts."
summary: "The exposed data sat in GitHub's own repositories, not customer accounts, and one copied repository held the private key that signs GitHub Enterprise Server update packages; the key was replaced in May and no misuse has been reported; the intrusion traced back to malicious @tanstack/* npm packages in May, a poisoned Nx Console build pushed to a GitHub employee's laptop, and a stolen GitHub CLI OAuth token, and the group calling itself TeamPCP claimed responsibility."
images: ["images/github-enterprise-breach-4300-repos-480.webp", "images/github-enterprise-breach-4300-repos-800.webp", "images/github-enterprise-breach-4300-repos-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html"
---

GitHub has confirmed that the supply-chain attack of May 2026 exposed information that some of its enterprise customers had supplied to the company, with the theft now put at about 4,300 internal repositories, around 500 more than the figure first reported. The Microsoft-owned platform published the findings of its completed review on December 10, 2026, and notified the affected organizations.

## What the completed review found

The exposed data sat in GitHub's own repositories, not in customer accounts. "No data hosted within customer enterprises, organizations, or repositories was impacted," the company said in the update. The information is mainly operational and administrative: account setup, support, platform administration and configuration, with some records including names and business contact details. GitHub describes the amount as limited and has not said how many customers are affected.

Notices went to each affected organization's designated security contact. An organization that was not contacted had no customer information tied to its account in the review, according to the company.

In May, GitHub had acknowledged that some internal repositories hold customer information, such as excerpts of support interactions, and called the attacker's claim of roughly 3,800 stolen repositories "directionally consistent" without confirming a number. The completed review settles both points: the content review of the copied repositories found customer-provided information, and further forensic analysis produced the higher count.

## The signing key that left the building

One copied repository held the private key used to sign GitHub Enterprise Server update packages. That signature lets customers confirm, during a manually initiated update, that the software really came from GitHub. The key was replaced in May, outside the normal patch cycle, and rotation instructions for administrators were issued on May 26. The company reports no misuse of the key and says all binaries it hosts are valid; administrators of self-hosted instances who have not completed the key swap are told to run it now.

## How the intrusion happened

The May intrusion traced back to another supply-chain attack. On May 11, malicious versions of 42 @tanstack/* npm packages carried a credential stealer onto the machines that installed them before being pulled the same day. One of the tokens stolen in that campaign belonged to a contributor to Nx Console, an extension for Visual Studio Code. On May 18, the attacker used that token to publish a malicious build of the extension, version 18.95.0, which was pulled from both marketplaces within the hour. The malicious extension is tracked as CVE-2026-48027 (CVSS score: 9.3) and has been in CISA's Known Exploited Vulnerabilities catalog since May 27; the first clean release is 18.100.0, and anyone who had 18.95.0 installed should rotate every credential that machine could reach.

Auto-update then put the malicious build on a GitHub employee's laptop, where it stole the employee's GitHub CLI OAuth token. With that token and compromised bot credentials, the attacker copied the internal repositories and ran workflows in 11 of them that printed the repository and organization secrets available to those workflows. GitHub says the intrusion was contained as of May 23.

## Aftermath and hardening

Since May the company has rotated and revoked credentials, isolated and reimaged the affected laptops, reviewed the exposed code and fixed a limited number of flaws it found there, and pinned third-party GitHub Actions to full commit SHAs across about 1,950 internal repositories, a policy enforced since June 10. Other changes are still in progress, including an allowlist for VS Code extensions, automatic revocation of tokens that behave unusually, workflow logs that cannot be erased, and limits on its Slack integrations. CISA's May supply-chain bulletin lists mitigation steps for organizations that may have been exposed.

A group calling itself TeamPCP claimed responsibility for the breach and posted excerpts from file listings to back its claim, according to a technical analysis by security vendor OX Security. GitHub has not named the attacker. It says it does not expect further impact and will notify customers directly if that changes.

## Caveats

The number of affected customers has not been disclosed, and "limited" is GitHub's own characterization of the exposed volume. The TeamPCP attribution rests on an OX Security analysis; GitHub has not named the attacker. This newsroom fetched the GitHub Blog's incident update and the The Hacker News report in full on December 20; the TanStack postmortem, the Nx security advisory and the CVE record for CVE-2026-48027 are cited via the THN article and were not fetched individually. CISA's KEV entry for CVE-2026-48027 was confirmed in this newsroom's December 20 fetch of the KEV catalog (added May 27, 2026).

## Sources

- [The Hacker News: GitHub Confirms Enterprise Customer Data Exposure in Breach of About 4,300 Internal Repositories](https://thehackernews.com/2026/12/github-confirms-enterprise-customer.html): fetched in full; Swati Khandelwal, December 11, 2026, 17:30 IST, the timestamp used for the front matter; the review findings, the signing key, the intrusion chain and the hardening timeline
- [GitHub Blog: Update on the May 2026 GitHub security incident](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/): fetched December 20, 2026; the completed review, the customer notifications and the remediation status
- [TanStack: npm supply chain compromise postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) and [Nx: GHSA-c9j4-9m59-847w](https://github.com/nrwl/nx-console/security/advisories/GHSA-c9j4-9m59-847w): the May campaign and the poisoned Nx Console build; cited via the THN article, not fetched individually
- [CISA KEV: CVE-2026-48027](https://www.cisa.gov/known-exploited-vulnerabilities-catalog): confirmed in this newsroom's December 20 fetch of the KEV catalog (added May 27, 2026)
- [OX Security: TeamPCP analysis](https://www.ox.security/blog/teampcp-strikes-again-how-a-trojan-vs-code-extension-brought-down-github/): the TeamPCP claim; cited via the THN article, not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 11, 2026 · Last updated: December 11, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).