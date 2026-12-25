---
title: "ZeroTier says an intruder had unauthorized access to its internal network, databases, limited billing data and potentially its code repositories between December 18 and 22, 2026, may have reached the keys that control ZeroTier-hosted networks, and is telling users to recreate their networks, reset multi-factor authentication and check for unfamiliar devices while the company investigates, will engage independent forensics and says it will report the attack to law enforcement"
date: 2026-12-25T08:00:00+07:00
lastmod: 2026-12-25T08:00:00+07:00
draft: false
categories: ["Technology"]
tags: ["ZeroTier", "data breach", "controller keys", "network virtualization", "MFA", "credential rotation", "status page", "incident response", "Central", "Identity Management"]
description: "ZeroTier, the service that links devices into private networks over the internet, disclosed on December 25, 2026 that it detected unauthorized access to its systems on December 21 and that its preliminary findings show unauthorized access between December 18 and 22 covering its internal network, databases, limited billing data and potentially code repositories; the company says the threat actor could have accessed the keys of the network controllers ZeroTier hosts - which would allow modifying user network configurations or adding unauthorized devices - but it cannot confirm the keys were reached and has no evidence of that; it has rotated all credentials and security keys, patched vulnerabilities, deployed new servers and increased monitoring, says traffic through its networks is end-to-end encrypted, lists the affected services as the Legacy Central Dashboard Controller Pool, Identity Management and the New Central Dashboard, and recommends recreating networks, resetting multi-factor authentication and monitoring accounts, with the investigation ongoing, independent forensics to be engaged and law enforcement to be informed"
summary: "ZeroTier has told users to recreate their networks, reset multi-factor authentication and audit their accounts after an intruder spent several days inside the company's systems in December; the company's status-page notice, posted December 25, 2026 at 01:00 UTC and still marked investigating, says unauthorized access was detected on December 21 and that preliminary findings place the access between December 18 and 22, 2026, covering ZeroTier's internal network, databases, limited billing data and potentially code repositories; during the investigation the company determined the threat actor could have accessed ZeroTier-hosted controller keys, and with those keys a sophisticated adversary could modify user network configurations including adding unauthorized devices to a user's network - ZeroTier says it cannot confirm the keys were accessed and has no evidence of that, and is monitoring for indicators; as mitigation it has rotated all ZeroTier credentials and security keys, patched vulnerabilities, deployed new servers and increased security monitoring, and it stresses that traffic passing through ZeroTier networks is end-to-end encrypted and cannot be read by ZeroTier or any device outside the user's network; the affected services are the Legacy Central Dashboard Controller Pool, Identity Management and the New Central Dashboard, and networks created after the notice run on new controller keys and are unaffected; the notice asks users to recreate networks and migrate every device, remove and re-enroll MFA while deleting the old authenticator entry and saving new recovery codes, and look for devices, administrators or settings they do not recognize, recreating networks if anything looks suspicious; the company says it is reaching out directly to customers whose data may have been impacted, will engage independent forensics experts, and will report the attack to law enforcement, with the investigation ongoing and no customer count stated"
images: ["images/zerotier-breach-controller-keys-rebuild-networks-480.webp", "images/zerotier-breach-controller-keys-rebuild-networks-800.webp", "images/zerotier-breach-controller-keys-rebuild-networks-900.webp"]
image_credit:
  description: "News illustration from radixical.com: original image from the source article page"
  credit: "Original image: radixical.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with radixical.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://radixical.com/zerotier-breach-controller-keys-december-2026"
---

ZeroTier, the service that links computers and devices into private networks over the internet, says an intruder was inside its systems for several days in December and could have reached the keys that control ZeroTier-hosted networks, and it is asking users to recreate their networks, reset multi-factor authentication and check their accounts for anything unfamiliar.

## What ZeroTier disclosed

The company's status-page notice, posted December 25, 2026 at 01:00 UTC and still marked "investigating", says ZeroTier detected unauthorized access to its systems on December 21, 2026, launched an immediate investigation and moved quickly to re-secure its environment. Preliminary findings are that there was unauthorized access between December 18 and December 22, 2026, and that the access included ZeroTier's internal network, databases and limited billing data, and potentially code repositories.

## The controller keys

During the investigation, ZeroTier says it determined that the threat actor could have accessed ZeroTier-hosted controller keys. Using these keys, the notice says, a sophisticated adversary could modify user network configurations, including adding unauthorized devices to a user's ZeroTier network. The company cannot confirm whether these keys were accessed and says it has no evidence of this occurring; it is monitoring for indicators of such activity. The services affected, per the notice, are the Legacy Central Dashboard Controller Pool, Identity Management and the New Central Dashboard.

As mitigation and response, ZeroTier says it has rotated all ZeroTier credentials and security keys, patched vulnerabilities, deployed new servers and increased security monitoring. Traffic that passes through ZeroTier networks, the notice adds, is end-to-end encrypted and cannot be read by ZeroTier or any device outside the user's network.

## What users are told to do

The notice recommends three actions as a precaution. First, recreate ZeroTier networks: users should create new networks and migrate all devices; all new networks created after the notice are built on new ZeroTier-hosted controller keys and are unaffected by the incident. Second, reset multi-factor authentication: remove the current ZeroTier MFA setup and enroll again, deleting the ZeroTier entry from the authenticator app and saving any new recovery codes somewhere secure; users not already using MFA are strongly recommended to turn it on. Third, monitor accounts for unexpected activity: look for devices, administrators or network settings that are not recognized, and recreate networks if suspicious activity is identified.

ZeroTier says it is reaching out directly to customers whose data may have been impacted and will provide updates on the status page, that the investigation is ongoing and the company will engage independent forensics experts to assist, and that, given the nature of the attack, it will be reporting it to law enforcement and other appropriate authorities. The notice was the only update as of this newsroom's check, and the number of affected customers has not been stated.

## What this newsroom checked

This newsroom fetched the company's status-page notice in full through its browser session on December 25, 2026 (Thailand time): the notice at status.zerotier.com is the primary source and the source of every fact, figure and recommendation above. Carrier coverage - Radixical (published December 25, 2026, 09:45 UTC), Cybersixt, imisofts, Unauthorised Access, theterminal.space, answerstamp, NodeLoc, pwn.watch and web-observer - was read through search results and corroborates the December 18-22 access window, the three recommendations and the absence of any stated customer count or confirmation of data copying. The front-matter date follows this newsroom's convention of converting the primary's timestamp to Thailand time: the notice was posted December 25, 2026 at 01:00 UTC, which is 08:00 in Thailand.

## Caveats

This is the company's own account of its own incident: the December 18-22 window is preliminary, the controller-key access is explicitly unconfirmed ("we cannot confirm if these keys were accessed and we have no evidence of this occurring"), and the investigation is ongoing with independent forensics still to come; whether data was copied and how many customers are affected have not been stated. Self-hosted controller deployments are not the subject of the notice, which concerns ZeroTier-hosted controller keys, though users with Central accounts are still advised to review members and MFA. ZeroTier has not named an attacker or attributed the intrusion. No cover image is published: the company's status notice carries no image, and policy allows only original source images, so this article runs without a cover.

## Sources

- [ZeroTier status page: "Important information regarding December 21, 2026 data security incident" (notice PEAUZTB)](https://status.zerotier.com/posts/details/PEAUZTB): the primary source; fetched in full through this newsroom's browser session on December 25, 2026; posted December 25, 2026 01:00 UTC, status investigating; the source of the detection date, the access window and scope, the controller-key statement, the mitigation list, the affected services, the three recommendations and the forensics and law-enforcement commitments above
- [Radixical: "ZeroTier advises users to rebuild their networks after a breach" (December 25, 2026, 09:45 UTC)](https://radixical.com/zerotier-breach-controller-keys-december-2026): read through search results; corroborates the access window, the limited billing data and the three recommendations
- [Cybersixt: "ZeroTier breach: users told to recreate networks and reset MFA"](https://cybersixt.com/originals/zerotier-breach-controller-keys): read through search results; corroborates the controller-key risk and the recommendations
- [imisofts: "ZeroTier Data Breach: What Was Accessed and What to Do Now"](https://imisofts.com/blog/zerotier-data-breach): read through search results; notes that as of 07:34 UTC on December 25 the notice was the only update and the affected-customer count was not stated
- [Unauthorised Access: "ZeroTier was broken into. Rebuild your networks and reset the extra login check" (December 25, 2026)](https://unauthorisedaccess.co.uk/news/zerotier-break-in): read through search results; corroborates the internal network, databases, billing data and code-repository scope

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 25, 2026 · Last updated: December 25, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).