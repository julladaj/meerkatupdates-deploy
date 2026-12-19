---
title: "Palo Alto Networks says it has agreed to acquire Clutch Security, a startup that discovers AI agents and secures the non-human identities they act through"
date: 2026-12-17T23:00:00+07:00
lastmod: 2026-12-17T23:00:00+07:00
categories: ["AI"]
tags: ["Palo Alto Networks", "Clutch Security", "AI agents", "non-human identity", "Prisma AIRS", "Idira", "agent security", "acquisition"]
description: "Palo Alto Networks announced on December 17, 2026 that it has entered into a definitive agreement to acquire Clutch Security, an Israeli startup that discovers AI agents running in enterprises and maps the non-human identities, such as service accounts, API keys and access tokens, that those agents use to act. Neither company disclosed the deal's value in the announcement; reports that surfaced in November, while the firms were still negotiating, put the price at roughly 500 million dollars."
summary: "Clutch's platform locates AI agents on endpoints, in SaaS apps and in the cloud, and charts how each one links to human, agentic and non-human identities through its proprietary Identity Lineage Graph; Palo Alto says Clutch has more than 100 integrations spanning cloud infrastructure, SaaS applications, code repositories, CI/CD pipelines, secrets vaults and developer environments. The capabilities will be integrated into Palo Alto's Prisma AIRS AI security platform and its Idira identity security platform after the deal closes, which SecurityWeek reports is expected in Palo Alto's fiscal third quarter of 2027. Clutch was founded in 2023, came out of stealth in July 2024 and has raised 28.5 million dollars to date."
images: ["images/palo-alto-clutch-acquisition-480.webp", "images/palo-alto-clutch-acquisition-800.webp", "images/palo-alto-clutch-acquisition-900.webp"]
image_credit:
  description: "News illustration from www.paloaltonetworks.com: original image from the source article page"
  credit: "Original image: www.paloaltonetworks.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.paloaltonetworks.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.paloaltonetworks.com/blog/ai-security/prisma-airs-clutch-security/"
---

Palo Alto Networks has agreed to acquire Clutch Security, an Israeli startup whose technology finds the AI agents running inside enterprises and maps the non-human identities, such as service accounts, API keys and access tokens, that those agents use to act, according to the companies' announcements of December 17, 2026.

## What Clutch does

Clutch's platform locates AI agents running on endpoints, in SaaS apps and in the cloud, and charts how each one links to human, agentic and non-human identities, according to SecurityWeek's report of the announcement. Its Identity Lineage Graph helps security teams trace agents' credentials to their origins, identify associated users, and determine where the credentials are used and what they can access. Palo Alto says Clutch has more than 100 integrations spanning cloud infrastructure, SaaS applications, code repositories, CI/CD pipelines, secrets vaults and developer environments, and that it correlates agent activity with credential usage and downstream resource access.

"AI agents act through the non-human identities that give them access, and that is where their agency comes from," said Ofir Har-Chen, Clutch's co-founder and CEO, in the announcement. "We founded Clutch to give organizations complete visibility and control over that agency." He added that joining Palo Alto Networks will pair Clutch's discovery and Identity Lineage technology with the real-time protection inside Prisma AIRS, "bringing comprehensive agent security to the world's largest enterprises".

## Why AI agent identities

Palo Alto's announcement blog argues that AI agents inherit the machine identities enterprises have relied on for decades, with one difference: "A service account does what its code tells it to do. An agent decides what to do." Every action an agent takes, from reading a customer record to calling another agent, is carried out with a service account, API key or access token, and agents increasingly delegate tasks to other agents, adding more identities and permissions to a single workflow. To illustrate the exposure, Palo Alto cites Clutch's observation on a single developer's laptop: four AI coding agents operated through 29 credentialed tools holding 88 distinct credentials across 12 services, with collective reach extending into production databases, cloud identity infrastructure, source control and enterprise applications.

## The deal and what comes next

Neither company disclosed the deal's value in the December 17 announcement, according to SecurityWeek, which notes that reports surfacing in November, while the two firms were still negotiating, put the price at roughly 500 million dollars; Israeli outlets Calcalist and Globes also reported the figure as an estimate. Clutch was founded in 2023, came out of stealth in July 2024 and has raised 28.5 million dollars to date. The transaction is expected to close in Palo Alto's fiscal third quarter of 2027, pending the usual closing conditions, per SecurityWeek.

After the close, Palo Alto plans to integrate Clutch's capabilities into Prisma AIRS, its AI security platform, and Idira, its identity security platform, so customers can trace an agent's access from the employee who deployed it through the tools and credentials it uses to the applications, infrastructure and sensitive data it can reach. The company lists four planned capabilities: discovering AI agents and their dependencies across endpoints, cloud environments, SaaS applications and self-hosted agent frameworks; assessing risk based on effective access, including revoking exposed credentials and assigning owners to identities that have none; detecting agent manipulation, unauthorized tool invocations, credential misuse and data exfiltration even when the agent uses valid credentials; and governing which tools agents can invoke and which resources they can access, with additional authorization for high-impact operations.

## Caveats

- The announcement did not disclose the deal's value; the roughly 500 million dollar figure comes from November negotiation reports and Israeli outlet estimates, not from either company's announcement.
- The fiscal third quarter 2027 closing estimate is SecurityWeek's reporting; Palo Alto's announcement describes the deal as a definitive agreement subject to closing conditions, and its blog includes forward-looking statements about the risks of the transaction.
- The "four agents, 88 credentials" example is Clutch's own observation on one laptop, cited by Palo Alto to illustrate a general pattern.

## Sources

- [Palo Alto Networks blog: Securing the Expanding Reach of AI Agents](https://www.paloaltonetworks.com/blog/ai-security/prisma-airs-clutch-security/): fetched in full; primary; December 17, 2026, by Anand Oswal; the definitive agreement, the agent-identity argument, the laptop example, the planned Prisma AIRS and Idira integration and the four planned capabilities
- [Palo Alto Networks press release: Palo Alto Networks to Acquire Clutch Security to Discover and Secure All AI Agent Identities Across the Enterprise](https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-acquire-clutch-security-discover-and-secure): December 17, 2026, 09:00 ET, via PRNewswire; title, date and the intent-to-acquire wording verified via the search index; the investors.paloaltonetworks.com page blocks direct fetch
- [SecurityWeek: Palo Alto Networks Confirms Clutch Security Deal Following Reported $500M Talks](https://www.securityweek.com/palo-alto-networks-confirms-clutch-security-deal-following-reported-500m-talks/): fetched in full; December 18, 2026; the Har-Chen quotes, the undisclosed value, the roughly 500 million dollar November reports, the fiscal Q3 2027 closing expectation, Clutch's founding, stealth exit and 28.5 million dollars raised
- [Calcalist: Palo Alto Networks to acquire Israeli cyber startup Clutch Security in $500 million deal](https://www.calcalistech.com/ctechnews/article/46krmv61s) and [Globes: Palo Alto Networks acquiring Israeli startup Clutch Security](https://en.globes.co.il/en/article-palo-alto-networks-1001568060): via the search index; the estimated 500 million dollar price and Clutch's investor background
- [Clutch: One laptop, four agents, 88 credentials](https://www.clutch.security/blog/one-laptop-four-agents-88-credentials): linked from the Palo Alto blog; the laptop observation cited in the announcement
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).