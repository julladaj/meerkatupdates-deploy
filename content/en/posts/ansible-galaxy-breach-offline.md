---
title: "Red Hat has taken Ansible Galaxy, the official community registry where developers share automation roles and collections for the Ansible infrastructure-automation tool and which sees hundreds of millions of downloads a month, offline while it investigates a security breach in which attackers exploited a zero-day flaw in Galaxy's import worker on 7 December 2026 to run code on the platform's production servers, upload six malicious collections in just over sixteen minutes and steal administrator credentials, according to research published by the security firm Lava on 29 December 2026 and reporting by BleepingComputer the same day, with the exposed import logs revealing 31 Galaxy API tokens, 62 GitHub user tokens, the production database password, an AWS access key pair and password hashes for four administrators"
date: 2026-12-29T07:00:00+07:00
lastmod: 2026-12-29T07:00:00+07:00
draft: false
categories: ["Technology"]
tags: ["Ansible", "Ansible Galaxy", "Red Hat", "Lava Security", "zero-day", "supply chain attack", "data breach", "credential theft", "GitHub", "AWS", "automation", "DevOps", "BleepingComputer"]
description: "Red Hat took Ansible Galaxy, the official registry for Ansible automation roles and collections, offline after attackers exploited a zero-day in Galaxy's import worker on 7 December 2026 to compromise its production servers, steal administrator credentials and expose 31 Galaxy API tokens, 62 GitHub user tokens, the production database password and an AWS access key pair, according to research by the security firm Lava published on 29 December 2026; the attack ran for just over sixteen minutes and Lava assesses there is a high likelihood that AI tools were used"
summary: "Red Hat has taken Ansible Galaxy offline while it investigates a security breach in which attackers exploited a zero-day flaw in Galaxy's import worker on 7 December 2026 to run code on the production servers of the official Ansible registry, according to research published by the security firm Lava on 29 December 2026. Lava, which found the intrusion on 26 December and reported it to Red Hat the same day, said the attackers uploaded six malicious collections in fourteen versions over just over sixteen minutes and stole Galaxy administrator credentials; the exposed import logs revealed 31 Galaxy API tokens, 62 GitHub user tokens, the production database password, an AWS access key pair, the client secret for Galaxy's GitHub OAuth application, its Django secret key, its Redis password and password hashes for four administrators, and the attacker's code counted 38,215 user accounts, 6,686 API tokens and 20,432 linked GitHub accounts in the database. Because the attacker reached the registry itself, Lava warned the compromise raises the risk of malicious updates being distributed through trusted collections, including releases teams had already reviewed and pinned. Lava also assessed there is a high likelihood that AI tools were used in the attack, citing its speed. Red Hat's Ansible community team confirmed the incident on 28 December, took the site offline, rotated credentials and invalidated all Galaxy sessions, and said the site will remain offline during the investigation."
images: ["images/ansible-galaxy-breach-offline-480.webp", "images/ansible-galaxy-breach-offline-800.webp", "images/ansible-galaxy-breach-offline-900.webp"]
image_credit:
  description: "News illustration from bleepingcomputer.com: original image from the source article page"
  credit: "Original image: bleepingcomputer.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with bleepingcomputer.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/"
---

Red Hat has taken Ansible Galaxy, the official community registry where developers share automation roles and collections for the Ansible infrastructure-automation tool, offline while it investigates a security breach in which attackers exploited a zero-day flaw in Galaxy's import worker on 7 December 2026 to run code on the platform's production servers. The security firm Lava, which discovered the intrusion on 26 December and reported it to Red Hat the same day, said the attackers uploaded six malicious collections in just over sixteen minutes and stole Galaxy administrator credentials. The exposed import logs revealed 31 Galaxy API tokens, 62 GitHub user tokens, the production database password, an AWS access key pair and password hashes for four administrators, according to Lava's full technical report published on 29 December 2026 and reporting by BleepingComputer the same day.

## What happened

Ansible Galaxy is the community hub for Ansible, the open-source automation tool used to automate tasks across server and cloud infrastructure. Developers share roles and collections - reusable bundles of automation code - on Galaxy, which sees hundreds of millions of downloads each month. On 7 December 2026, according to Lava's report, an attacker exploited a zero-day vulnerability in Galaxy's import worker, the component that processes collections uploaded by the community, to run code on Galaxy's production servers. Nobody had to install a collection or run a playbook for the attack to succeed.

The attack was brief but wide-reaching. Lava's researchers found that the attacker uploaded six collections in fourteen versions between 09:02 and 09:18 UTC on 7 December, a span of just over sixteen minutes. The collections carried names inspired by proof-of-concept tooling, such as exfilpoc, exfilprobe and exfilprobe2 through exfilprobe5. Each held a single module and a single plugin - just enough to run the attack, and nothing a real user would need.

Lava uncovered the intrusion on 26 December 2026, when an automated scan of Galaxy flagged a suspicious collection. Unpacking it, the researchers found a few lines of Python in a documentation file - a documentation fragment, the mechanism Ansible uses to share help text across modules. The code was written to read the environment variables of other running processes and print their values to standard error. When Lava opened the collection's import log tab, it recognised the output: the environment variables of the Galaxy worker that had processed the upload, including an AWS key pair and the password to Galaxy's production database. The researchers found five more collections like it, all uploaded on the same day.

## What the attackers took

The malicious code targeted Galaxy's cloud and cluster credentials, its database and the GitHub OAuth tokens of Galaxy users, Lava said. Galaxy's own AWS access key and administrator credentials were exposed in the public import log, and the attacker's attempts to create a new AWS key and assume other roles were denied.

In total, the logs exposed 31 Galaxy API tokens, 62 GitHub user tokens, the production database password, an AWS access key pair, the client secret for Galaxy's GitHub OAuth application, Galaxy's Django secret key, its Redis password and password hashes for four administrators, Lava said. The attacker's code also counted what the database held: 38,215 user accounts, 6,686 API tokens and 20,432 linked GitHub accounts. Because Galaxy's configuration asked GitHub for permission to read users' email addresses and organisation membership, the stolen GitHub tokens may give access to both, Lava noted.

In one collection, the code compiled a summary of the worker's environment variables for the import log and connected to the database using a password stored on the worker, Lava said. Further down, the code queried Galaxy's database for user and administrator credentials.

## The supply-chain risk

The most serious concern, Lava said, is that the compromise raises the risk of malicious updates being distributed through trusted collections. By compromising the registry itself, the attacker put every collection on Galaxy at risk, including releases a team had already reviewed and pinned. If the attacker could replace a release and its checksum, the next build could download malicious code under the exact version number a team approved and still pass verification, the report said. That is the classic software supply-chain attack pattern: rather than striking each downstream user directly, the attacker compromises a trusted distribution point that users already rely on.

Red Hat has not said whether any collections were tampered with or whether the stolen credentials were used against customers, and Lava's report does not establish that malicious code reached end users, only that the attacker had the access to make it possible.

## The AI angle

Lava said the speed of the attack, and the fact that corrected versions followed almost immediately after the code failed, led it to believe there is a high likelihood that AI tools were also used during the breach. The report does not say which tools or how they were used. The assessment is Lava's inference from the attacker's behaviour rather than a confirmed fact, and Red Hat has not commented on it.

## Red Hat's response

In a security notice posted to the Ansible forum on Monday 28 December, a member of the Ansible community team said the team was aware of a security incident related to Ansible Community Galaxy, the free community site for Ansible automations, and that an active investigation had activated incident response procedures. Containment measures - including taking the site offline, credential rotation and invalidation of all Galaxy sessions - have been implemented to reduce risk while forensic analysis, remediation and validation activities continue, the notice said. Galaxy's status page lists the site as offline, and the Ansible team said the site will remain offline during the investigation, which the community is treating with urgency. As of publication Red Hat had published no detailed post-mortem and had not confirmed the full scope and impact of the incident.

## What users should do

Lava recommends that all Ansible Galaxy users check the integrity of downloaded collections, either by comparing the source files with a known trusted copy from a previous build or by validating the manifest signature using a trusted signing key. Users should audit all collections downloaded from Galaxy since 7 December and check automated CI/CD workflows, internal package repositories and third-party mirrors or proxies for signs of compromise. Anyone who has signed in to Galaxy with GitHub, even once, should rotate the Galaxy API tokens used to publish and revoke the Ansible Galaxy app in their GitHub settings under Applications and Authorized OAuth Apps. Lava also offers Ansible Check, a free tool to scan collections and roles for hidden security risks such as risky code, misconfigurations and exposed secrets.

## Caveats

The zero-day exploited in this breach has no public CVE identifier and Red Hat has published no security advisory, so the technical detail of the flaw rests on Lava's report. Lava has not disclosed which part of the import worker was vulnerable or how the attacker gained the initial foothold beyond the zero-day. Red Hat has not confirmed whether any collections were tampered with, whether the stolen credentials were used against customers, or the full scope of the data exposed; the counts of exposed tokens, accounts and credentials are Lava's findings from the import logs and the database rather than a Red Hat statement. Lava's assessment that AI tools were likely used is an inference from the attack's speed, not a confirmed fact. The front-matter date follows Lava's full technical report, which carries a publication date of 29 December 2026 with no clock time; the underlying events span 7 December (the attack), 26 December (Lava's discovery and report to Red Hat, and Galaxy taken offline) and 28 December (Red Hat's public confirmation and containment notice). BleepingComputer reported the breach and the offline status on 29 December 2026.

## Sources

- [Lava Security: "Ansible Galaxy Registry Breach: Full Technical Details" (29 December 2026)](https://lava.security/blog/ansible-galaxy-zero-day-breach): fetched in full on 29 December 2026; the primary research - the zero-day in the import worker, the six malicious collections and their exfilpoc and exfilprobe names, the sixteen-minute timeline, the exposed tokens and credentials, the database contents, the supply-chain risk, the AI-tools assessment and the remediation guidance
- [Lava Security: "Lava Research Team Uncovers Major Breach of Ansible's Official Registry" (28 December 2026)](https://lava.security/blog/ansible-galaxy-compromise): Lava's first report of the breach, published the day Red Hat confirmed the incident
- [BleepingComputer: "Red Hat takes Ansible Galaxy offline following security breach" (29 December 2026)](https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/): fetched in full on 29 December 2026; the carrier - the offline status, the containment notice, the exposed-credential tally and the user-remediation summary
- [Ansible Community forum: "Galaxy (ansible.com) currently down" (the Ansible community team security notice, 28 December 2026)](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041): fetched in full on 29 December 2026; Red Hat's official statement of the incident and the containment measures
- [Ansible Galaxy status page](https://status.eng.ansible.com/status/galaxy): the official status of the offline registry

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 29, 2026 · Last updated: December 29, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).