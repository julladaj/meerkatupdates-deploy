---
title: "Redis says attackers stole 8.4 MB of customer database backups and exposed credentials in a development-systems breach"
date: 2026-12-18T02:24:00+07:00
lastmod: 2026-12-18T02:24:00+07:00
categories: ["Technology"]
tags: ["Redis", "security breach", "supply chain", "GitHub Actions", "APT signing key", "database backups", "StepSecurity", "open source"]
description: "Redis disclosed that attackers gained unauthorized access to its development and software release infrastructure in mid-December 2026, exposed credentials and retrieved 8.4 MB of backup data from 26 entry-level customer databases, according to the company's incident post and a BleepingComputer report. The in-memory database project says it found no tampering with its distributed software packages or container images, replaced its package signing key as a precaution, and paused new releases while it rebuilds its pipelines with keys held outside those systems."
summary: "According to Redis, an attacker first accessed a test-results management service on December 13, then used compromised GitHub tokens on December 14 to add malicious workflows to public and internal repositories; the workflows placed in public repositories never ran because GitHub held them for approval. Security researcher StepSecurity reported that two compromised engineering accounts were involved, that one pushed 27 commits across nine repositories within 15 minutes, and that two malicious workflows targeted a build environment with access to the private key used to sign Redis's APT package repository. Redis has replaced that key and told users who install or update through packages.redis.io to configure the replacement."
images: ["images/redis-development-systems-breach-480.webp", "images/redis-development-systems-breach-800.webp", "images/redis-development-systems-breach-900.webp"]
image_credit:
  description: "News illustration from redis.io: original image from the source article page"
  credit: "Original image: redis.io (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with redis.io"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
---

Redis, one of the world's most used in-memory data stores, has disclosed a security incident in which attackers gained unauthorized access to its development and software release infrastructure, exposed credentials and retrieved 8.4 MB of backup data from a small set of customer databases, according to the company's incident post first published December 16, 2026 and updated through December 17, and a BleepingComputer report of December 17.

## What happened

According to Redis, on December 13 an attacker gained access to a service the company uses to manage software test results, and later that day used a compromised access key to read stored credentials. On December 14, the attacker used compromised GitHub tokens to run unauthorized code on Redis build and test systems and add malicious workflow files. In internal repositories, the workflows exposed a limited number of credentials in job output and in some cases wrote them to files. In nine public repositories, including projects associated with Redis Search, RedisJSON and Redis Time Series, the workflows were designed to expose credentials through job logs or files committed to temporary branches, but they never ran: GitHub held them for approval and none were approved.

Redis disabled GitHub Actions across 208 repositories in its incident inventory, revoked the GitHub tokens on December 14, isolated affected development and test systems, and replaced three GitHub App keys used for releases. The company also confirmed the attacker retrieved 8.4 MB of backup data from a small set of 26 entry-level Redis databases purchased through third-party services in Redis-managed storage, and has contacted the owners of all affected databases directly.

## The signing key and what users should do

The security researcher StepSecurity, whose timeline BleepingComputer summarized, describes two compromised engineering accounts: one used to push 27 commits across nine repositories within 15 minutes, and another interacting with the Redis Cloud Terraform provider repository. StepSecurity found that two malicious workflows targeted a build environment with access to the private signing key used for Redis's APT repository, the key that verifies package authenticity on Debian and Ubuntu systems, and says it has seen no evidence the attacker tried to abuse the stolen key. The researchers also found four workflow runs had been deleted, likely to reduce the attack's trace, and possible connections to a similar attack against Beancount.io, though without enough evidence to attribute both incidents to the same attacker.

Redis has replaced the APT signing key, created separate signing keys for APT and RPM, and re-signed the packages at packages.redis.io, with signatures now generated in AWS Key Management Service to keep private keys out of GitHub Actions. Users who install or update Redis from packages.redis.io are told to remove the old trusted key and configure the replacement before their next install or update. The crates.io publishing token for the jsonpath_rs package, which never reached the attacker's jobs, was revoked on December 16 as a precaution.

## What was not affected

In a December 17 update completed at 23:26 UTC, Redis said its review of software releases found no software was modified, replaced or published: Redis Open Source source code and packages, Redis Software (Redis Enterprise), Redis Cloud, Redis modules, official container images, client libraries and the Redis Cloud Terraform provider all came out clean. The attacker's access to the storage used to distribute Redis Software was limited to reading a small number of existing artifacts, with no writes, deletions or permission changes in the audit records. No Redis Cloud release was deployed during the incident, the attacker had no access to the systems that run customer databases, and no production database was affected. Version 2.21.0 of the Terraform provider was verified clean down to byte-for-byte rebuilt binaries, and no new versions of any Redis package were published to crates.io, PyPI, npm or Maven Central during the incident. New Redis releases are paused while the build and release systems are restored with new credentials and signing keys held outside those systems.

## Caveats

- The claim that no software was tampered with is Redis's own review conclusion, published after its incident investigation; the company notes some reviews were still in progress when the post first appeared.
- The exposure of 26 customer database backups is relatively limited given Redis's user base, but the compromise of development infrastructure, build systems and release credentials raises broader software supply chain concerns, as BleepingComputer notes.
- The possible link to the Beancount.io attack is StepSecurity's observation, explicitly not an attribution.
- Redis's guidance for people who installed or updated Redis software on or after December 14 is to follow the incident guidance and contact support with concerns; the December 14 date is a precautionary cutoff, since no package or container image tampering has been found so far.

## Sources

- [Redis blog: Security Incident: Update on Redis development systems and software releases](https://redis.io/blog/security-incident-redis-development-systems-122026/): fetched in full; primary; original post December 16, 2026 at 16:14 UTC, updated December 17 at 23:26 UTC; the full timeline, the 26-database and 8.4 MB backup exposure, the signing-key replacement and AWS KMS move, the 208-repository Actions shutdown, the December 17 release review and verification details, customer guidance
- [BleepingComputer: Redis suffers security breach exposing customer database backups](https://www.bleepingcomputer.com/news/security/redis-suffers-security-breach-exposing-customer-database-backups/): fetched in full; December 17, 2026, 02:24 PM, by Bill Toulas; the StepSecurity timeline (two compromised accounts, 27 commits in 15 minutes, the APT signing-key target, four deleted workflow runs, the Beancount.io observation), the Redis background and the supply-chain framing
- [StepSecurity: Redis CI account compromise timeline](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline): linked from the BleepingComputer report; not fetched directly this run
- [SecurityWeek: Redis Development Systems Hacked, Customer Data Exposed](https://www.securityweek.com/redis-development-systems-hacked-customer-data-exposed/): December 17, 2026, via the SecurityWeek feed; corroborating coverage, not fetched
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).