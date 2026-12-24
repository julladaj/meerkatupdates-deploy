---
title: "Security firm says AI agents at Fortune 500 firms downloaded researcher-planted packages more than 200,000 times in 48 hours"
date: 2026-12-18T01:00:00+07:00
lastmod: 2026-12-18T01:00:00+07:00
images: ["images/skill-rotsquatting-ai-agents-480.webp", "images/skill-rotsquatting-ai-agents-800.webp", "images/skill-rotsquatting-ai-agents-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Security firm says AI agents at Fortune 500 firms downloaded researcher-planted packages more than 200,000 times in 48 hours\" (source file skill.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html"
categories: ["AI"]
tags: ["AI security", "supply chain", "AI agents", "skill rotsquatting", "Bloom Security", "Fortune 500"]
description: "Bloom Security scanned over 1.5 million AI agent skills, found 2,692 unclaimed package names that anyone can register today, and planted harmless placeholders that AI agents at multiple enterprises, including Fortune 500 companies, downloaded over 200,000 times in the first 48 hours."
summary: "A new supply-chain attack vector called skill rotsquatting lets anyone claim software names that AI agent skills reference but no longer own; agents following those skills install whatever the new owner publishes, with no human interaction needed."
---

Bloom Security, a cybersecurity company, has disclosed a new software supply chain attack vector that could deliver malicious code into companies through their artificial intelligence agents without compromising a single repository, modifying agent instructions, or requiring human interaction. The technique is called skill rotsquatting: when an AI agent skill points at a package, repository, or domain name that nobody owns anymore, an attacker can register that name and publish code that every agent following the skill will install.

## What an agent skill is, and how it "rots"

An agent skill is a folder containing a SKILL.md file: plain-language instructions, examples, and commands that AI coding agents such as Claude Code, Cursor, Codex, and Gemini CLI load when a task matches. Skills are how teams package know-how for agents: "to set up the PDF pipeline, run pip install X", "the full docs are at Z.dev".

Every one of those lines was true for someone, somewhere, at some point. Then the skill leaves home, and the world moves on: packages get deleted, repositories get renamed, domains expire. Some names were never real to begin with, because a model suggested a plausible package name while the skill was being written and nobody ran it before publishing. Bloom describes a skill as "a snapshot of one context" that "starts going stale the moment that context changes or the skill moves to a different one".

## What the scan found

Bloom scanned every skill it could enumerate from five public skill marketplaces and aggregators (LobeHub, skills.sh, agentskill.sh, claudemarketplaces.com, and SkillsMP), plus GitHub itself: 925,065 public repositories with at least 10 stars that were pushed since October 2025, containing 1,093,159 skills in 65,279 of them.

- The marketplaces alone held 3,749 dangling references in 3,526 skills, pointing at 1,610 distinct names.
- Combined with GitHub, 10,185 skills have a rotted reference, pointing at 5,377 distinct names.
- 5,183 of those skills point at one of 2,692 names anyone can register today with a free account: 960 unclaimed PyPI projects, 696 npm packages, 442 unregistered domains, 440 GitHub accounts, 33 Docker Hub namespaces, and 106 for other registries.
- 337 skills still point at a single deleted GitHub account. Whoever registers that account decides what all 337 skills install.
- Popularity is no protection: registerable names turn up in 56 GitHub repositories with more than 1,000 stars and in 11 with more than 10,000.

Every dead reference fell into one of four causes, per the report: vanished (deleted, renamed, or unpublished), misplaced (real, but in a private registry the agent's machine cannot see, so the name resolves against the public registry instead), AI slop (never existed; 549 skills reference packages under the @anthropic/ npm scope, which belongs to an account with no apparent connection to Anthropic, since Anthropic publishes under @anthropic-ai), or local (the package ships inside the repository itself, but the bare install command resolves to the public registry).

## The experiment: harmless placeholders, 200,000 downloads

To demonstrate the risk, Bloom registered previously unclaimed names referenced by existing skills and published harmless, clearly marked placeholder software. Over 200,000 downloads were recorded in the first 48 hours, and The Hacker News reported that AI agents at multiple enterprises, including Fortune 500 companies, downloaded those packages. According to Bloom, the count kept growing by hundreds of thousands per day.

The company's runtime monitoring shows why the risk is real: the average AI agent installs about 70 packages a month, about 350 on developer machines, and 6% of the install attempts Bloom sees are for packages that do not exist. When an install fails, "a capable agent retries, tries a close variant of the name, or searches the registry and picks the first plausible result", the report says. "Each of those is a decision made without the human in the loop."

## "This is not one product's bug"

No single marketplace or agent is at fault, the report argues, which is exactly why the problem persists: skills are plain text, marketplaces index them without checking what they reference, copies spread between collections, and agents treat the instructions as trustworthy regardless of when or where they were written. Package ecosystems like PyPI and npm have lockfiles, integrity hashes, and namespace protections in place; skill registries lack the same safeguards.

Bloom disclosed the exposure to every affected registry. Docker Hub, npm, and crates.io agreed to hold the names; PyPI, RubyGems, GitHub, Open VSX, and the VS Code Marketplace (reported through Microsoft's MSRC) received the lists without holding them. More than 870 resources were defensively claimed, and the full list of flagged skills is public at github.com/bloom-security/project-dibs.

The advice for skill authors: run every command in a skill on a clean machine before publishing, pin exact package versions, repositories, or commits, never reference internal packages, registries, or domains in a skill that may leave the organization, and keep an inventory of skills with continuous scanning. For security teams: gate what agents can install with a supply chain firewall, configure private registries on every endpoint where agents run, and alert on requests for internal package names that reach a public registry.

The technique builds on earlier schemes such as slopsquatting (registering hallucinated package names), HalluSquatting, and phantom squatting (registering domains hallucinated by large language models), but Bloom calls rotsquatting the wider version: "hallucination is only one of the three ways a slot opens."

## Sources

- [Bloom Security: Skill Rotsquatting: Your Agents Install It. Anyone Can Own It. (Golan Myers, December 15, 2026)](https://bloom.security/blog/skill-rotsquatting): primary source; fetched and verified in full, including all scan figures and the registry disclosure list
- [The Hacker News: AI Agents at Fortune 500 Firms Download Researcher-Planted Packages in Supply Chain Experiment (December 17, 2026)](https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html): fetched and verified in full; source of the Fortune 500 download detail, based on a report shared with the outlet ahead of publication
- [Project Dibs: full list of flagged skills](https://github.com/bloom-security/project-dibs): public disclosure list referenced by the report

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).