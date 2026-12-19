---
title: "Hackers stole live AWS keys and PyPI publishing tokens from the Julia programming language CI systems, maintainers say"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/julia-ci-breach-aws-pypi-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Hackers stole live AWS keys and PyPI publishing tokens from the Julia programming language CI systems, maintainers say\" (source file julia.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-breach-julia-programming.html"
categories: ["Technology"]
tags: ["Julia", "supply chain security", "CI/CD", "AWS", "PyPI", "SciML", "credential theft", "SafeDep"]
description: "Attackers stole live secrets from the continuous integration systems that build and ship the Julia programming language, including 4 AWS access keys and 2 PyPI publishing tokens, the project's maintainers disclosed. The access has been mitigated and users do not need to act, but the revocations that followed may make older Julia versions fail signature checks on some operating systems."
summary: "The theft surfaced when turbopuffer, a vector-search company, reported that an IAM user from Julia's AWS account had tried to access its systems. Investigators found that a sealing key compromised in May had been reused for ecosystem-wide secrets and had leaked in the output of a SciML benchmarks repository. The project says the attacker's apparent goal was to escalate access and run AI inference on AWS Bedrock, and that its checks found no tampered artifacts and no malicious releases. SafeDep, a supply chain security firm, traced the leak to a failed Conda install that printed the CI secret-sealing keys into a published benchmark page in August 2023."
---

Hackers stole live secrets from the continuous integration (CI) systems that build and ship the Julia programming language, including 4 AWS access keys and 2 PyPI publishing tokens, according to a security advisory published by the project's maintainers on December 16. The access has been mitigated and users do not need to take action, the maintainers said, but the revocations that followed may make older Julia versions fail signature checks on some operating systems.

## How the breach surfaced

It surfaced on the day of the disclosure, when the security team at turbopuffer, a vector-search company, reported that an IAM user from the project's AWS account had tried to access its systems. That user was only used for testing CI scripts, and its repository contained an accidentally checked-in copy of the key that seals its own CI secrets. Scanning for other leaks turned up the bigger problem: the sealing key for Julia's base CI, the same key compromised in May through an arbitrary code execution issue found by security researchers, had been reused for ecosystem-wide secrets and had leaked in the output of a SciML benchmarks repository. The team had been "under the mistaken impression that these keys were separate," the advisory says.

Supply chain security company SafeDep traced the leak in a December 17 technical analysis: a failed Conda install step in a SciML benchmark printed the job's full environment, including the CI secret-sealing keys and a Buildkite token, into a published results page, and those values sat in public build output and git history since August 4, 2023. SafeDep dates the attacker's pushes to December 7, nine days before the disclosure: 19 commits to about 10 branches under faked author names, followed by workflow runs that probed self-hosted runners and tried to assume cloud roles in two Julia AWS accounts and six unrelated organizations.

## What the logs show

The stolen secrets, all since revoked, include 2 PyPI publishing tokens for the enzyme-ad and enzyme-jax package accounts, which logs show were never used; 1 SSH deploy key, which the attacker used to create branches and attempt privilege escalation, believed to have failed apart from stealing the repository's Codecov upload token; and 1 Cloudflare R2 access key that was broad enough, in theory, to overwrite artifacts served from Julia's package servers. CloudTrail recorded 154 to 205 attempted API calls on each of the 4 AWS keys, mostly attempts to collect data or run inference on AWS Bedrock; nearly all failed against narrowly scoped permissions. Logs also cannot settle whether the attacker read the package server logs, which hold request IP addresses and usage statistics from the past 30 days and no other user data: "we cannot exclude the possibility that package server access logs may have been exfiltrated," the advisory says.

The attacker's apparent goal was to escalate access and eventually run AI inference on AWS Bedrock, the advisory says, working through rotating IP addresses that appear to come from compromised home routers. The GitHub Actions scripts match an earlier, unsuccessful, AI-assisted campaign against the project's hosted CI, and the team believes the same actor, or at least a shared toolset, is behind both. The primary investigation was performed by AI, Claude Mythos 5.2, while human team members revoked the credentials and contacted the affected projects.

The project has also revoked a GPG signing key and asked Apple to revoke a code signing certificate, both carried over from its base CI; that is why older Julia versions can start failing signature checks. The maintainers recommend the latest supported point releases, currently 1.13.5 and 1.10.14, signed with unaffected keys.

## Sources

- [The Hacker News: Hackers Breach Julia Programming Language CI Systems, Steal AWS Keys and PyPI Tokens (Swati Khandelwal, December 16, 2026)](https://thehackernews.com/2026/12/hackers-breach-julia-programming.html): fetched and verified in full; the reporting source, including the SafeDep update section
- [Julia Discourse: Security Advisory (No user action required): Wide-scale compromise of CI secrets (December 16, 2026)](https://discourse.julialang.org/t/security-advisory-no-user-action-required-wide-scale-compromise-of-ci-secrets/143871): fetched and verified in full; the primary source, the maintainers' disclosure, including the list of stolen secrets, the log findings, and the hardening recommendations
- [SafeDep: How a Failed Conda Install Leaked Julia's CI Keys to an AI Attack Agent (December 17, 2026)](https://safedep.io/blog/julia-sciml-ci-compromise): fetched and verified in full; adds the leak vector, the December 7 attacker activity, and links to other December CI attacks
- [Julia Discourse: PSA: All CI Services Temporarily Halted (June disclosure)](https://discourse.julialang.org/t/psa-all-ci-services-temporarily-halted/137559): linked from the advisory; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).