---
title: "OpenAI and Anthropic say their AI models found weaknesses in the internet's encryption, and move up the post-quantum clock"
date: 2026-12-17T23:00:00+07:00
lastmod: 2026-12-17T23:00:00+07:00
categories: ["AI"]
tags: ["OpenAI", "Anthropic", "post-quantum cryptography", "NSA", "encryption", "cybersecurity"]
description: "OpenAI and Anthropic say researchers found weaknesses in some of the cryptography that protects the internet while testing unreleased models, reported them to the US government, and are moving their own post-quantum upgrades forward to the first half of 2027."
summary: "Two AI labs say testing of unreleased models uncovered long-standing mathematical weaknesses in widely used cryptography, and both are accelerating their migration to post-quantum standards."
images: ["images/openai-anthropic-crypto-weaknesses-480.webp", "images/openai-anthropic-crypto-weaknesses-800.webp", "images/openai-anthropic-crypto-weaknesses-900.webp"]
image_credit:
  description: "News illustration from openai.com: original image from the source article page"
  credit: "Original image: openai.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with openai.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://openai.com/index/joint-statement-recent-advances-cryptography/"
---

OpenAI and Anthropic have published a joint statement, dated December 5, 2026, saying that researchers at the two companies separately found weaknesses in some of the cryptography that protects the internet while testing unreleased AI models. The weaknesses lie in the underlying mathematics, have always existed, do not affect NIST's post-quantum standards, and are not an immediate threat to the public.

## What the two labs found

- Researchers at OpenAI and Anthropic found the weaknesses independently, while testing models that have not been released. The companies say the flaws are in the mathematics underneath, not in any single product, and that they predate the current AI boom.
- Both companies reported the findings to the US government promptly and have worked with it since on what to disclose and when, stressing the need to move responsibly and quickly.
- The US government referred to these discoveries in its December 2 announcement, in which the NSA advised an immediate transition to post-quantum cryptography.
- The joint statement strongly supports the government's call to speed up the move to post-quantum cryptography, because the new standards rely on different mathematical principles that do not share the same weaknesses.
- The statement also says the weaknesses are unrelated to Anthropic's recent papers on lattice cryptography.

## The labs are moving their own homework forward

- OpenAI and Anthropic are bringing forward the migration of their own systems from a timeline of several years out to the first half of 2027, with critical systems finishing earlier, according to the statement.
- The companies say they test their models' cryptographic capabilities before release because finding weaknesses early gives defenders time to act, and call this best practice in cryptography: systems earn trust by surviving repeated attempts to break them.
- They have restricted access to the findings, tightened security around their most capable models, and are not publishing their methods or exact discovery timelines.
- Both companies are also increasing safeguards around commercial and internal models to prevent them from helping to develop new attacks on widely used cryptography.
- On the debate about how much to disclose, the statement cites Turing Award-winning cryptographer Shafi Goldwasser, who wrote this week that slowing legitimate research will not prevent adversaries from making similar discoveries.

## Why this matters

For everyday users there is no immediate danger: the statement is explicit that NIST's post-quantum standards are unaffected and that the flaws are not an immediate threat. The larger point is a new dynamic in both directions: AI models are now capable of finding real weaknesses in security systems, which is pushing defenders to upgrade encryption faster, and at the same time the labs say they are locking down their most capable models so they cannot be used to build new attacks. For anyone using HTTPS, banking apps or email, the practical news is that the migration to quantum-resistant encryption just moved up, and the agencies responsible for the internet's security are treating AI-assisted discovery as a reason to move now rather than later.

## Sources

- [OpenAI: Joint statement from OpenAI and Anthropic on recent advances in cryptography, December 5, 2026](https://openai.com/index/joint-statement-recent-advances-cryptography/): primary source, fetched and verified in full
- [NSA press release: NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/): linked by the statement
- [CISA joint statement on recent advances in cryptographic and cybersecurity capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities): the government call referenced by the labs

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).