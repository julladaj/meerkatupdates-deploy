---
title: "Microsoft says its own security scan set off the Azure outage that disrupted flights and business apps"
date: 2026-12-17T22:00:00+07:00
lastmod: 2026-12-17T22:00:00+07:00
images: ["images/azure-outage-security-scan-cause-480.webp", "images/azure-outage-security-scan-cause-800.webp", "images/azure-outage-security-scan-cause-900.webp"]
image_credit:
  description: "News illustration from www.geekwire.com: original image from the source article page"
  credit: "Original image: www.geekwire.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.geekwire.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.geekwire.com/2026/microsoft-says-its-own-security-scan-set-off-sundays-azure-storage-outage/"
categories: ["Technology"]
tags: ["Microsoft", "Azure", "cloud outage", "post-incident review", "IndiGo"]
description: "A preliminary Microsoft review traces Sunday's Azure storage outage to an internal security scan that triggered a dormant bug in the Host Agent software, forcing servers offline and disrupting flights, school software and business apps."
summary: "Microsoft's preliminary review blames an internal security scan and a dormant bug in its Host Agent software for the Azure outage that canceled 287 IndiGo flights and hit more than two dozen cloud services."
---

An internal Microsoft security scan set off the Azure outage that disrupted flights, school software and business apps on Sunday, the company said on December 16, 2026 in a preliminary post-incident review, according to GeekWire.

## How a security scan took down storage

- The scan triggered a **dormant bug** in the Host Agent, the software that runs on each Azure storage server and monitors its health. When the agent quit unexpectedly, Azure took the affected servers offline as a safety feature to protect the data stored on them.
- Those servers then stopped handling requests for customers' data, and the outage spread to **more than two dozen Azure services** that depend on storage, including virtual machines, databases and developer tools.
- Microsoft found **no evidence of malicious activity or unauthorized access**. The scans are part of its work to find and fix potential vulnerabilities in the platform.

## The recovery, step by step

- The problematic scan ended around 10:25 a.m. Pacific on Sunday, about an hour after the server failures began, but the outage dragged on for hours.
- Each affected server's Host Agent had to be reset before it could safely return to service. The recovery procedure was new, and problems with Microsoft's tools and permissions slowed efforts to automate it. About a third of the affected servers had recovered by 3:46 p.m. Pacific.
- By 8:30 p.m. Sunday, more than 99.9% of the affected data was accessible again; the remaining storage was restored by 3:55 a.m. Monday. Microsoft said there was **no risk of losing customer data**.

## The fallout

- India's largest airline, **IndiGo, canceled 287 flights** on Monday as a result, according to India's Ministry of Civil Aviation, as cited by GeekWire.
- It is the second major Microsoft cloud outage in about a month, after a global Microsoft 365 outage on November 12. A separate network problem in West Europe disrupted some Microsoft 365 services on Monday morning, which Microsoft has not linked to the Azure outage.
- Microsoft CEO Satya Nadella acknowledged last month that the flood of AI-discovered bugs, and the rush to patch them, is making systems less stable.

## What changes next

- Future security scans, including runs of the same scan, will roll out gradually starting with a limited scope, following Azure's staged change process.
- Microsoft expects to finish deploying a **permanent fix for the Host Agent bug in April 2027**, and plans a final review after an internal retrospective that generally takes about two weeks.

## Why this matters

The incident is a concrete example of the stability cost Microsoft itself has warned about: security work, including AI-assisted vulnerability hunting, now collides with the reliability of the cloud infrastructure that airlines, schools and businesses depend on. The slow, server-by-server recovery (all data accessible again within about a day) also shows how carefully Microsoft must balance taking sick servers offline against keeping services up.

## Sources

- [GeekWire: Microsoft says its own security scan set off Sunday's Azure storage outage, December 16, 2026](https://www.geekwire.com/2026/microsoft-says-its-own-security-scan-set-off-sundays-azure-storage-outage/): primary reporting, citing Microsoft's review
- [Microsoft preliminary post-incident review (Azure update history, tracking ID YG6T-SK8)](https://azure.status.microsoft/en-us/status/history/?trackingId=YG6T-SK8): underlying primary document, linked by GeekWire
- [GeekWire: Microsoft restores Azure storage after outage disrupts flights, school software and business apps](https://www.geekwire.com/2026/microsoft-restores-azure-storage-after-outage-disrupts-flights-school-software-and-business-apps/): earlier coverage of the outage and recovery

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).