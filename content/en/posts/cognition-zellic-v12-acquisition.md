---
title: "Cognition, maker of the Devin coding agent, is acquiring security research firm Zellic and its autonomous AI system V12"
date: 2026-12-17T00:00:00+07:00
lastmod: 2026-12-17T00:00:00+07:00
categories: ["AI"]
tags: ["Cognition", "Devin", "Zellic", "V12", "cybersecurity", "AI agents", "bug bounty", "DARPA AI Cyber Challenge", "perfect blue", "Alex Stamos", "Steve Hao", "acquisition"]
description: "Cognition, the company behind the Devin AI coding agent, announced on December 16, 2026 that it is acquiring Zellic, a security research firm built by competitive hackers, together with V12, its autonomous security system, to power Devin Security including Devin Red Teaming; the terms of the deals were not disclosed."
summary: "Cognition, the company behind the Devin coding agent, announced on December 16, 2026 that it is acquiring Zellic, described as the security research firm built by the world's best competitive hackers, together with V12, Zellic's autonomous security system grown out of its DARPA AI Cyber Challenge research. The capabilities will power Devin Security, including Devin Red Teaming. Cognition said the most urgent threat every company will face in the next six to 12 months is cybersecurity, citing a world where swarms of malicious agents constantly attack every endpoint and system. The announcement listed the Zellic and V12 record: a Telegram remote code execution found in under 24 hours, a break-in to Signal's secure enclave that extracted its private key, 23 remote code execution bugs in the interpreter Microsoft built to make Edge safer, multiple Linux kernel privilege escalations, the largest bug bounty ever paid to an AI agent ($2.5 million for a fully autonomous find that put more than $100 million of user funds at risk), a Sui and Aptos bytecode-verifier bug caught before mainnet, and vulnerability disclosures to more than 100 organizations in six months. TechCrunch reported that the terms were not disclosed and that this is Cognition's second cyber acquisition in as many months after Corridor Security; Cognition also brought on Alex Stamos as chief security officer earlier this year."
images: ["images/cognition-zellic-v12-acquisition-480.webp", "images/cognition-zellic-v12-acquisition-800.webp", "images/cognition-zellic-v12-acquisition-900.webp"]
image_credit:
  description: "News illustration from cognition.com: original image from the source article page"
  credit: "Original image: Cognition (article-page illustration on cognition.com); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with Cognition"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://cognition.com/blog/zellic-joining-cognition"
---

Cognition, the company behind the Devin coding agent, announced on December 16, 2026 that it is acquiring Zellic, a security research firm built by competitive hackers, together with V12, Zellic's autonomous security system. The capabilities will power Devin Security, including the company's Devin Red Teaming product, as Cognition moves to defend companies against what it calls the coming wave of AI-driven attacks.

"For the next 6-12 months, the most urgent threat every company will face is cybersecurity," Cognition said in the announcement on its blog. "We're preparing our customers and ourselves for a world where swarms of malicious agents are constantly attacking every single endpoint and system. And today, we're making a major step towards that end."

## The deal

Cognition described Zellic as "the security research firm built by the world's best competitive hackers" and V12 as "their autonomous security system." The two organizations have known each other for a long time: two of Cognition's earliest engineers came from Zellic, and one of them competed on perfect blue, the capture-the-flag team behind Zellic, which was ranked number one in the world in 2020, 2021 and 2023 and won this year's DEF CON CTF.

For the last five years, Zellic has worked in crypto, which Cognition called "the most adversarial environment in software: billions of dollars on the line, nation-state attackers, and more than $5B stolen in hacks this year alone." The firm's thesis, the post said, was simple: "if you can win on hard mode, you can win anywhere. Everything that happened in crypto is now about to happen to the rest of the internet."

## The record Cognition cited

In the announcement, Cognition listed highlights of the Zellic and V12 record:

- A Telegram remote code execution found less than 24 hours after the feature launched in in-message apps, bypassing the patch
- A break-in to Signal's secure enclave that extracted its private key
- 23 remote code execution bugs in the interpreter Microsoft built specifically to make Edge safer
- Multiple Linux kernel local privilege escalations
- The largest bug bounty ever paid to an AI agent: $2.5 million for a critical bug, found fully autonomously, that put more than $100 million of user funds at risk
- A bug in the shared bytecode verifier of Sui and Aptos that put billions at risk before mainnet
- Vulnerability disclosures to more than 100 organizations in the last six months alone, from the Linux kernel to Cloudflare, Signal and GitHub

V12 grew out of Zellic's research for the DARPA AI Cyber Challenge and is now, in Cognition's words, "one of the strongest autonomous vulnerability research agents in the world." Those capabilities will power Devin Security, including Devin Red Teaming. The announcement closed: "Starting today, the best hackers in the world are on defense, working for you."

## What other reporting adds

TechCrunch, which covered the deal the same day, reported that Cognition declined to give details on the terms. The acquisition is Cognition's second cyber acquisition in as many months: less than two months earlier it acquired Corridor Security, a startup aimed at securing code written by AI agents, and it brought on Alex Stamos as chief security officer earlier this year. TechCrunch quoted Cognition co-founder Steve Hao: "We just want to get all the most thoughtful builders and security experts together to build the AI security product that will actually defend against these new attacks."

TechCrunch placed the deal at an exceptionally chaotic time for cybersecurity professionals: AI models have enabled a new wave of easy-to-exploit cyberattacks, often coordinated autonomously at relentless speed using tools like Artex, and in December alone AI-powered attackers were responsible for a breach at DoorDash, a breach at the insurance giant Athene, and a string of attacks on U.S. government infrastructure. Cognition's answer is Devin Red Team, released earlier in December: similar to human-led red-teaming, it launches a swarm of agents to seek out vulnerabilities in a company's infrastructure, testing attacks from a range of different privilege levels, and once the weak points are revealed a separate Security Bot offering can triage the vulnerabilities and get to work fixing them. Unite.AI put the general-availability launch of Red Teaming at December 7, 2026.

Zellic has worked as a contractor for some of the most high-profile projects in the cryptocurrency space, including Zcash, the Solana Foundation and Polymarket, TechCrunch reported, and GovConWire reported that Zellic completed 338 security reviews in 2025, finding critical or high-impact issues in 45 percent of them; its clients also include LayerZero and Cognition itself. V12, GovConWire added, reviews pull requests in connected GitHub repositories, runs on a set schedule or with each code change, and lets coding agents launch audits and apply fixes through its command-line interface, application programming interface and Model Context Protocol server. The Defiant noted that the announcement did not spell out what happens to Zellic's crypto audit business.

## Caveats

The claim that more than $5 billion was stolen in crypto hacks this year is Cognition's own figure in its announcement and was not independently verified for this article; TRM Labs' year-in-review report, which this library carries as a separate draft, puts total crypto theft in 2026 near $9 billion across all attack types. The claim that the $2.5 million bounty is the largest ever paid to an AI agent is also Cognition's, and the underlying V12 posts on X that the announcement links were not fetched. The Telegram, Signal, Microsoft, Linux kernel, Sui and Aptos findings are from Cognition's list and were not independently re-verified. The deal terms were not disclosed. The December breach context (DoorDash, Athene and U.S. government infrastructure) is TechCrunch's account; this library carries separate drafts on the U.S. Justice Department breach and the state unemployment-office attacks.

## Sources

- [Cognition: Cognition is acquiring Zellic and V12](https://cognition.com/blog/zellic-joining-cognition): primary; fetched in full; by The Cognition Team, 2026.12.16; page metadata datePublished 2026-12-16T09:00:00-08:00; the full text used for this article
- [TechCrunch: Cognition acquires Zellic, its second cyber acquisition in as many months](https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/): fetched in full; Russell Brandom; December 16, 2026, 10:00 AM PST; page metadata datePublished 2026-12-16T18:00:00Z
- [PYMNTS: Cognition Buys Zellic to Help Companies Fight Malicious AI Agents](https://www.pymnts.com/cybersecurity/2026/cognition-buys-zellic-to-help-companies-combat-malicious-ai-agents/): December 16, 2026; notes that Zellic shared the Cognition announcement on X; via the search index, not fetched
- [GovConWire: Cognition to Acquire Security Research Firm Zellic & V12](https://www.govconwire.com/articles/cognition-to-acquire-zellic-v12-security-research-devin): December 17, 2026; Jane Edwards; the 338-reviews figure, the V12 interface details and the client list; via the search index, not fetched
- [Unite.AI: Cognition to Acquire Zellic and V12 to Expand Devin Security](https://www.unite.ai/cognition-to-acquire-zellic-and-v12-to-expand-devin-security/): December 16, 2026; the December 7, 2026 general-availability date for Red Teaming; via the search index, not fetched
- [The Defiant: Cognition Says It Is Acquiring Crypto Auditor Zellic and AI Tool V12](https://thedefiant.io/frontier/ai/cognition-says-it-is-acquiring-crypto-auditor-zellic-and-ai-tool-v12): December 16, 2026; notes the announcement did not spell out Zellic's crypto audit business; via the search index, not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).