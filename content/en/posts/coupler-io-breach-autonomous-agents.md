---
title: "Data-integration company Coupler.io says a deliberate attack that began December 20, 2026 broke into its service through the data-transformation pipeline and accessed stored connection credentials and some customer data, and the company believes autonomous AI agents carried it out - though it has published no evidence for that belief and the root cause is still under investigation"
date: 2026-12-24T07:00:00+07:00
lastmod: 2026-12-24T07:00:00+07:00
draft: false
categories: ["Technology"]
tags: ["Coupler.io", "data breach", "autonomous AI agents", "credentials", "Railsware", "data integration", "GDPR", "FBI", "SOC 2", "ISO 27001", "supply chain"]
description: "Coupler.io, the data-integration product of Railsware Products Studio, disclosed on December 24, 2026 that on December 21, 2026 an attacker who had registered an account on December 20 broke through its data-transformation pipeline, ran commands inside the service and took stored connection credentials that customers use to connect their data sources and destinations, along with some customer data; the company says it believes the attack was carried out using autonomous AI agents but has published no evidence for that belief, the root cause remains under investigation, no evidence indicates the still-rolling-out EU infrastructure was affected, and its timeline runs from the attacker's first command execution (December 20, 11:23-17:43 UTC) through detection (December 21, 17:23 UTC), patching (18:14 UTC), credential rotation, customer notifications, reports to the FBI, police and the attacker's hosting provider, a rejected return attempt (December 22, about 20:10 UTC) and service restoration (December 23, 15:17 UTC), with the attacker's IP address 65.108.206.145 published for customers to check their logs against"
summary: "Coupler.io, a data-integration platform from Railsware Products Studio, disclosed on December 24, 2026 that an attacker deliberately broke into its service and accessed stored connection details and some customer data, and that the company believes - without publishing evidence - the attack was carried out using autonomous AI agents. According to the company's own timeline, the attacker registered a regular account on December 20, 2026, spent hours probing before getting through the data-transformation pipeline between 11:23 and 17:43 UTC that day, began running commands inside the service and took the first stored connection credentials, and the first known use of the stolen credentials appeared in the audit log on December 21 at 13:49 UTC; the incident was detected at 17:23 UTC the same day, a patch blocking the access route reached production at 18:14 UTC, credentials were rotated and revoked from 23:14 UTC onward, affected customers were emailed at 02:11 UTC on December 22, the incident was reported to the FBI, the police and the company hosting the attacker's server between 09:54 UTC and December 23, and when the attacker returned with a new account at about 20:10 UTC on December 22 all attempts were rejected and the data-transformation pipeline was disabled as a precaution before being restored on December 23 at 15:17 UTC with additional controls. The company published the attacker's IP address, 65.108.206.145, told customers to revoke credentials in every connected system and check logs for that address, stated that no evidence indicates the still-rolling-out EU infrastructure was affected and that the root cause remains under investigation, and notes it holds SOC 2 Type II and ISO/IEC 27001:2022 certifications and is meeting its GDPR obligations."
images: ["images/coupler-io-breach-autonomous-agents-480.webp", "images/coupler-io-breach-autonomous-agents-800.webp", "images/coupler-io-breach-autonomous-agents-900.webp"]
image_credit:
  description: "News illustration from hol.org: original image from the source article page"
  credit: "Original image: hol.org; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with hol.org"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://hol.org/blog/coupler-io-credential-theft"
---

Coupler.io, the data-integration platform built by Railsware Products Studio, disclosed on December 24, 2026 that an attacker deliberately broke into its service in an intrusion that began on December 20, 2026, accessed stored connection details and some customer data, and that the company believes - without publishing evidence for the claim - the attack was carried out using autonomous AI agents. The company's own incident report, published on its blog, describes the intrusion, its timeline and the steps customers should take.

## What the company says happened

According to Coupler.io's disclosure, the attacker registered an account on December 20, 2026 like any regular user, and after repeated failed attempts and hours of probing got through the data-transformation pipeline between 11:23 and 17:43 UTC that day, started running commands inside the service and took the first stored connection credentials - the credentials customers use to connect their data sources and destinations. The first known use of the stolen credentials was identified in the audit log on December 21 at 13:49 UTC; the incident was detected at 17:23 UTC the same day and escalated to the full team, a patch blocking the attacker's access route through the pipeline reached production at 18:14 UTC, and from 23:14 UTC onward credentials were rotated and revoked, app secrets replaced, API tokens rotated and long-lived tokens issued by connected apps revoked.

The company informed affected customers by email at 02:11 UTC on December 22 and shared fuller findings the same afternoon; it reported the incident to the FBI, the police and the company hosting the attacker's server between 09:54 UTC on December 22 and December 23. When the attacker returned with a new account at about 20:10 UTC on December 22, all attempts from that account were rejected with no impact found, and as a precaution the team completely disabled the data-transformation pipeline before restoring it on December 23 at 15:17 UTC with additional preventive controls.

## The AI-agent belief, and what is not established

The disclosure states the attack was "deliberate" and that Coupler.io "believe[s]" it was carried out using autonomous AI agents, but the company has not published evidence for that attribution, the root cause remains under investigation, and it has preliminarily established only which customers and records are affected. The company also states that, based on its investigation to date, it has found no evidence indicating that its EU infrastructure - which is still being rolled out - was affected by the incident. Coupler.io holds SOC 2 Type II and ISO/IEC 27001:2022 certifications and says it is responding to the same standards, including its GDPR obligations.

## What customers are told to do

Because an exposed credential could be used to read, change or delete data in the connected system depending on its permissions, Coupler.io asks all customers to revoke the credentials used with it in each connected system - removing Coupler.io's access in the apps they signed into, deleting and replacing API tokens and service account keys, and changing database passwords, starting with anything that can write or delete data - and to check the logs of their connected systems from December 21 until the credentials were revoked for unrecognized activity, including from the attacker's IP address 65.108.206.145, which does not belong to Coupler.io. The service is back online; customers may resume using it once they have reconnected their sources and destinations with new credentials, and the company stresses that no credentials stored in Coupler.io before the incident should be reused.

## What this newsroom checked

This newsroom fetched in full on December 25, 2026 (Thailand time) the primary source, Coupler.io's own incident report "Update on the December 21, 2026 Security Incident" (Olexander Paladiy, Product Director at Railsware who leads Coupler.io, published December 24, 2026 on blog.coupler.io), which is the source of every fact, figure and quotation above. The front-matter date follows this newsroom's date-only convention for the report's publication date (December 24, 2026, no clock time) as 07:00 Bangkok time. No major carrier article was found in the named feeds for this story this run; digest-level carry-overs (agentnewsdaily, aitoolsrecap) were noted but not fetched, and the underlying investigation findings beyond the company's own report have not been independently verified.

## Caveats

The attribution to autonomous AI agents is Coupler.io's belief, stated without published evidence, and the root cause remains under investigation; this article reports the belief as the company's characterization, not as an established fact. The number of affected customers and records is not disclosed - the company says it has preliminarily established which customers and records are affected and contacts them directly. The timeline is the company's own, from its audit logs and incident record. The front-matter date follows the date-only convention (December 24, 2026 = 07:00 ICT); the incident dates (December 20-23, 2026) come from the company's timeline.

## Sources

- [Coupler.io blog: "Update on the December 21, 2026 Security Incident" (December 24, 2026)](https://blog.coupler.io/security-incident-dec-2026/): the primary company disclosure; fetched in full on December 25, 2026; the source of every fact, figure and quotation above

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 24, 2026 · Last updated: December 24, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).