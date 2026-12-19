---
title: "The U.S. Cybersecurity and Infrastructure Security Agency has added three flaws in Ping Identity, Barracuda and Drupal to its Known Exploited Vulnerabilities catalog, and ordered federal agencies to patch by December 20"
date: 2026-12-18T15:56:08+07:00
lastmod: 2026-12-18T15:56:08+07:00
draft: false
images: ["images/cisa-kev-pingam-barracuda-drupal-480.webp", "images/cisa-kev-pingam-barracuda-drupal-800.webp", "images/cisa-kev-pingam-barracuda-drupal-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html"
categories: ["Technology"]
tags: ["CISA", "KEV", "CVE-2026-133146", "CVE-2026-151754", "CVE-2026-154269", "Ping Identity", "Barracuda", "Drupal", "vulnerability", "AI-assisted attacks"]
description: "CISA added three actively exploited flaws to its Known Exploited Vulnerabilities catalog on December 17, covering Ping Identity PingAM, Barracuda Email Security Gateway and Drupal Core, and set a December 20 patch deadline for federal agencies; The Hacker News reports the same update also swept in a batch of flaws exploited by AI-assisted attack campaigns."
summary: "The three new entries are CVE-2026-133146 in Ping Identity PingAM, CVE-2026-151754 in Barracuda ESG and CVE-2026-154269 in Drupal Core; CISA also removed two PingIDM flaws for lack of evidence, and, per The Hacker News, added 18 more flaws including 15 linked to AI-agent-driven campaigns documented by Italy's CSIRT."
---

The U.S. Cybersecurity and Infrastructure Security Agency (CISA) has added three security flaws to its Known Exploited Vulnerabilities (KEV) catalog, citing evidence of active exploitation, and gave federal agencies a December 20, 2026 deadline to apply the fixes. CISA announced the three additions on December 17, 2026; The Hacker News reported the broader update on December 18, 2026.

The KEV catalog is a list of vulnerabilities that the agency has confirmed are being used in real attacks. Under Binding Operational Directive 26-04, federal civilian agencies must prioritize rapid remediation of listed flaws on publicly exposed assets that grant an attacker full control after exploitation. CISA encourages all organizations, not just federal ones, to patch KEV-listed vulnerabilities first.

## The three new entries

The first is CVE-2026-133146, rated 9.5 out of 10, an incomplete list of disallowed inputs flaw in Ping Identity PingAM, an access-management product. CISA says it could let an attacker register a username that matches a reserved identity and gain temporary, unintended elevated access. The agency notes the issue affects default, unhardened self-hosted deployments when self-service registration is exposed in the top-level realm, including certain deployments using PingIDM or ForgeOps.

The second is CVE-2026-151754, rated 9.2, an operating-system command injection flaw in Barracuda Email Security Gateway (ESG). A remote, unauthenticated attacker with access to the web interface could execute arbitrary commands. Barracuda said it identified exploitation activity affecting a limited number of appliances, and that successful exploitation does not require valid credentials; in the activity it investigated, attackers obtained root access, installed persistent malicious files and removed log entries. The Hacker News reported this flaw separately last week.

The third is CVE-2026-154269, a missing authorization flaw in the Drupal core JSON:API module that an unauthenticated remote attacker could exploit to access and disclose information that should be restricted. Drupal says the issue is being exploited in the wild. The Hacker News, which reported this Drupal flaw separately, gives it a CVSS score of 5.3 while describing it as critical-rated.

## Two removals

The same update also removed two flaws from the catalog: CVE-2026-80325 and CVE-2026-80326, both rated 9.3, affecting Ping Identity PingIDM, formerly ForgeRock Identity Management. CISA said that following further review and coordination with government and private sector partners, there was insufficient evidence to support their continued inclusion. The two had been added earlier in December.

## A wider wave, and an AI angle

According to The Hacker News, the December update also swept in 18 other flaws. Fifteen of those were added because they are being exploited in the wild in what Italy's computer emergency response team, CSIRT Italia, describes as AI-assisted campaigns using attack tools such as ARTEX, CyberStrikeAI, DeepSeek Harness in Red Team Mode, and PentAGI. The batch spans products including F5 BIG-IP, Veeam Service Provider Console, Next.js, Grafana, Liferay Portal, Adobe Experience Manager, Apache HTTP Server and Apache Tomcat.

In a bulletin dated November 23, 2026, CSIRT Italia said it detected mass-compromise campaigns in the national context carried out by autonomous agents orchestrated through artificial intelligence. The agency described an open-source framework, DeepSeek Harness, configured with a Red Team Mode plugin that uses a system prompt to present the offensive activity as controlled penetration-testing exercises in order to work around the model's safety constraints. CSIRT Italia said the setup used six agents with distinct roles, one coordinator and five handling reconnaissance, asset classification, vulnerability discovery, exploitation, and persistence, and that the agents adapt dynamically, pivot through compromised devices and can write malicious code in real time to evade endpoint defenses. The agency published indicator feeds and urged organizations to patch exposed systems quickly.

The remaining three additions affect Apple and Google Chromium software: CVE-2022-32793 and CVE-2022-26771 in Apple iOS, iPadOS, macOS, tvOS and watchOS, and CVE-2024-3157 in Chromium. The Hacker News links their addition to a joint investigation by Amnesty International, Lighthouse Reports, Inside Story, Haaretz and Mother Jones that alleged the U.S. cybersecurity company Kryptos Logic supplied zero-day exploits to Intellexa, the company behind the Predator spyware, from at least 2021 until March 2024, with the exploits used against journalists and political opponents.

## Caveats

The December 20 deadline for federal agencies is reported by The Hacker News; CISA's own alert sets vulnerability-management requirements under BOD 26-04 without stating that specific date. The CVSS scores are those reported by CISA and The Hacker News, and the Drupal entry is described inconsistently as both critical-rated and scored 5.3. The attribution of the 15-campaign batch to AI-agent-driven attacks comes from CSIRT Italia's November bulletin as relayed by The Hacker News, and the Kryptos Logic and Intellexa claims come from the Amnesty-led investigation as relayed by The Hacker News; neither was independently re-verified for this article.

## Sources

- [CISA alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog): fetched in full; primary source for the three additions (CVE-2026-133146, CVE-2026-151754, CVE-2026-154269), the BOD 26-04 requirements and the KEV nomination process
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog): the catalog itself, linked from the alert
- [The Hacker News: CISA Flags 21 Flaws Under Active Attack, Including PingAM, Barracuda ESG, and Drupal](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html): fetched in full; the December 20 federal deadline, the two PingIDM removals, the 18 additional flaws, the AI-assisted-campaign batch and the Kryptos Logic/Intellexa investigation
- [CSIRT Italia bulletin BL01/261123: Impiego di agenti di IA in campagne di compromissione automatizzate](https://csirt.regione.toscana.it/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate-bl01-261123-csirt-ita/): fetched in full; the AI-agent campaign description, the DeepSeek Harness Red Team Mode architecture, the six-agent setup and the mitigation guidance
- [CVE-2026-133146 record](https://www.cve.org/CVERecord?id=CVE-2026-133146), [CVE-2026-151754 record](https://www.cve.org/CVERecord?id=CVE-2026-151754) and [CVE-2026-154269 record](https://www.cve.org/CVERecord?id=CVE-2026-154269): CVE records linked from the CISA alert; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).