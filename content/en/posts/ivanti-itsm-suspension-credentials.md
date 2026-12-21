---
title: "Ivanti has suspended its cloud-hosted IT Service Management service after attackers accessed a database of credentials customers had shared with the platform and used them in sign-ins to customers' Microsoft 365, and the company attributes the activity to automated, AI-driven tools including at least one called ARTEX"
date: 2026-12-22T01:53:31+07:00
lastmod: 2026-12-22T01:53:31+07:00
draft: false
categories: ["Technology"]
tags: ["Ivanti", "ITSM", "Microsoft 365", "Microsoft Entra", "Microsoft Graph", "Nomios", "credential theft", "integration credentials", "ARTEX", "AI-driven attacks", "cloud security", "incident response", "The Hacker News", "CVE-2026-126124"]
description: "Ivanti has proactively suspended its cloud-hosted IT Service Management (ITSM) service after attackers accessed a database of credentials that customers shared with the platform and used harvested application secrets in sign-ins to a limited number of customers' Microsoft 365 environments, detected by security firm Nomios UK; the company attributes the activity to automated, AI-driven tools including at least one called ARTEX, has given no restoration date, and lists 23 suspected malicious IP addresses for customers to block."
summary: "Ivanti has suspended its cloud-hosted IT Service Management (ITSM) service after attackers accessed a database of credentials that customers shared with the platform, the company said in a customer advisory. Credentials harvested in the attack have been used against a limited number of customer environments, and Nomios UK, a security firm and Ivanti partner, saw them used in sign-ins to customers' Microsoft 365. Nomios said its monitoring detected misuse starting at about 01:38 UTC on Sunday, with failed and successful sign-ins using application credentials against Microsoft Entra applications linked to Ivanti ITSM integrations; where the sign-ins succeeded, Microsoft Graph requests followed, asking for directory information and other resources, and the access went no further than the permissions each application already held. The credentials belong to integrations, which sign in as an application with its own secret, so whoever holds a valid secret can authenticate without any user's password or multi-factor prompt. Ivanti announced the suspension on its cloud status page and repeated it in near-hourly updates, with no restoration estimate because the company does not want to give customers a date it cannot stand behind; it is aware of only a handful of customers whose data may have been affected and has contacted them directly, and whether any data was actually taken has not been established. The suspension capped four days of trouble that began with a global VPN outage on Friday; the advisory dates the first suspicious activity to last Thursday and says it reached other environments on Sunday, with the suspicious sign-ins initially coming from Hong Kong, China and Singapore. Ivanti does not currently believe a zero-day was involved and attributes the activity to automated, AI-driven tools, including at least one tool called ARTEX, without publishing evidence for that assessment; the incident follows the December 8 release of patches for CVE-2026-126124, a CVSS 10.0 ITSM remote-code-execution flaw that cloud ITSM instances have carried the fix for since November 8 and that no evidence so far links to this incident."
images: ["images/ivanti-itsm-suspension-credentials-480.webp", "images/ivanti-itsm-suspension-credentials-800.webp", "images/ivanti-itsm-suspension-credentials-900.webp"]
image_credit:
  description: "News illustration from The Hacker News: original image from the source article page"
  credit: "Original image: The Hacker News (thehackernews.com article-page image); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with The Hacker News"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html"
---

Ivanti has suspended its cloud-hosted IT Service Management (ITSM) service after attackers accessed a database of credentials that customers shared with the platform, the company said in a customer advisory. Credentials harvested in the attack have been used against a limited number of customer environments, it said, and Nomios UK, a security firm and partner of the company, saw them used in sign-ins to customers' Microsoft 365.

The company announced the suspension on its cloud status page and repeated it in near-hourly updates. "To contain a security incident, Ivanti has proactively suspended ITSM service," the notice reads. There is no restoration estimate: the advisory says the company does not want to give customers "a date we cannot stand behind." Switching to disaster recovery infrastructure was not an option because of the nature of the attack, the advisory says.

## How the credentials were used

The credentials belong to integrations, the connections that tie the hosted service desk into a customer's own systems, such as email and directories. An integration signs in as an application with its own secret, so whoever holds a valid secret can authenticate without any user's password or multi-factor prompt.

Nomios said in its SOC advisory that its monitoring detected misuse starting at about 01:38 UTC on Sunday: failed and successful sign-ins using application credentials against Microsoft Entra applications linked to Ivanti ITSM integrations. Where the sign-ins succeeded, Microsoft Graph requests followed, asking for directory information and other resources that the integrations could access. The access went no further than the permissions each application already held.

The company says it is aware of only a handful of customers whose data may have been affected and that it has contacted them directly. It is not aware of any other customer data being affected, and whether any data was actually taken has not been established.

## Four days of trouble

The suspension capped four days of trouble. Ivanti's disruption timeline opened with a global VPN outage on Friday, and at 22:19 UTC that night the company cut access to all environments in its WAZ region, saying it did so "to protect our customer environments." The advisory says the company itself stopped VPN and two other services during containment. On Saturday it locked environments globally, then reported a fix in production and said it believed the suspicious activity was limited to WAZ at that point. The advisory now dates the first suspicious activity to last Thursday and says it reached other environments on Sunday.

Early in the day of the suspension, four minutes after it was announced, the earlier status threads were marked resolved and folded into the new incident notice. The resolved labels mean the threads were merged, not that service is back.

## What customers should do

The advisory and the Nomios guidance set the same priorities: list every integration and credential shared with the hosted service, starting with email and identity systems; rotate those application secrets, API keys and service-account credentials, and confirm the old ones no longer work; hunt for unusual application sign-ins and Microsoft Graph activity from last Thursday onward, especially around apps holding Mail.ReadWrite, Mail.Send, User.Read.All or Directory.Read.All; cut each application's permissions to what it needs, and preserve sign-in and audit logs for the investigation.

According to the advisory, the suspicious sign-ins initially came from Hong Kong, China and Singapore and may shift to other regions. Customers can geofence those regions, and Tencent-based IP addresses can be blocked outright, because those will never be valid calls from the company's products. The advisory lists 23 suspected malicious IP addresses, and the full customer advisory carries the company's rotation list of 30 credential types across mail, directory, business and infrastructure connectors. It is being updated as the investigation continues. Nomios cautions that an address match alone does not confirm a compromise, and it says it found more suspicious infrastructure that it is sharing through private channels.

## The AI-driven-tools attribution, and the December context

How the attacker got in is not established in the reporting available so far. Ivanti does not currently believe a zero-day was involved, according to the advisory, which also attributes the activity to automated, AI-driven tools, including at least one tool called ARTEX, without publishing evidence for that assessment. ARTEX is among the AI-driven attack tooling this newsroom has tracked before, in [Hackers breached the U.S. Justice Department's emergency alert system using AI-assisted attack tools, researchers say](https://www.meerkatupdates.com/en/posts/doj-emergency-alert-ai-breach/).

The incident follows a separate ITSM scare this month. On December 8 the vendor released patches for CVE-2026-126124, a CVSS 10.0 flaw that allows remote code execution without a login, and attackers aimed exploitation attempts at a decoy ITSM server a day later, according to threat intelligence firm Previdian. No evidence so far links that flaw, or any other, to this incident, and cloud ITSM instances have carried the fix since November 8.

## Caveats

- The incident is active and under investigation; Ivanti has given no restoration date, and whether any customer data was actually taken has not been established. The number of affected customers ("a handful") is Ivanti's own account and may grow.
- The AI-driven-tools attribution, including the reference to a tool called ARTEX, is Ivanti's assessment as reported in the advisory, and the advisory does not publish the evidence for it. It should not be read as a confirmed attribution to a specific threat actor.
- The primary sources are Ivanti's customer advisory and the Nomios UK SOC advisory, neither of which was fetched directly for this article; the details here are carried as reported by The Hacker News, which fetched and summarized them. The 23 IP addresses and the 30-credential-type rotation list are in the advisory, which is being updated.
- The disruption timeline (the Friday VPN outage, the WAZ region cut, the Saturday global lock, the "last Thursday" first suspicious activity and the Sunday spread) is Ivanti's and Nomios's account as reported; the exact calendar dates are given relative to the report ("yesterday," "last Thursday," "Sunday") and are not all pinned to specific dates here.
- The CVE-2026-126124 context (the December 8 CVSS 10.0 flaw, the decoy-server exploitation attempts a day later per Previdian, and the November 8 cloud fix) is separate from this incident; no evidence links the two.
- The front-matter date follows The Hacker News report's publication timestamp (December 21, 2026, 18:53 UTC / December 22, 01:53 in Bangkok).

## Sources

- [The Hacker News: "Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365"](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html): Swati Khandelwal, The Hacker News, December 21, 2026 (18:53 UTC per the feed); fetched in full; the carrier report of the Ivanti customer advisory and the Nomios UK SOC advisory, including the credential-harvest and Microsoft 365 sign-in details, the suspension and no-restoration-date statements, the four-day disruption timeline, the customer guidance, the 23 IP addresses, the AI-driven-tools/ARTEX attribution and the CVE-2026-126124 context
- [Ivanti customer advisory and cloud status page](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html): the primary source referenced by The Hacker News; not fetched directly for this article, its contents are carried here as reported by The Hacker News
- [Nomios UK SOC advisory](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html): the primary source referenced by The Hacker News for the detection timeline and the Microsoft Graph activity; not fetched directly for this article
- [The Hacker News: earlier Ivanti ITSM coverage of CVE-2026-126124](https://securityweek.com/hackers-target-ivanti-itsm-a-day-after-max-severity-flaw-comes-to-light): context for the December 8 CVSS 10.0 ITSM flaw and the decoy-server exploitation attempts; located via search, not fetched in full for this article

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).