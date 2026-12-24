---
title: "A mostly-AI-written algorithm claiming a new attack on the cryptography that protects Bitcoin and Ethereum goes public unchecked; Ethereum switches to war mode"
date: 2026-12-18T02:00:00+07:00
lastmod: 2026-12-18T02:00:00+07:00
images: ["images/ai-generated-ecc-attack-ethereum-response-480.webp", "images/ai-generated-ecc-attack-ethereum-response-800.webp", "images/ai-generated-ecc-attack-ethereum-response-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"A mostly-AI-written algorithm claiming a new attack on the cryptography that protects Bitcoin and Ethereum goes public unchecked; Ethereum switches to war mode\" (source file crypto.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/ai-generated-attack-on-bitcoin-and.html"
categories: ["AI"]
tags: ["AI", "cryptography", "post-quantum", "Bitcoin", "Ethereum", "elliptic curve", "OpenAI Codex", "Ethereum Foundation", "Tornado Cash"]
description: "Tsinghua researcher Kaiyi Zhang released a paper claiming a classical, subexponential algorithm for the elliptic curve discrete logarithm problem, crediting OpenAI Codex with much of the work and stating that no part of it has been both checked and understood by a human. The Ethereum Foundation has responded with a BN254 security warning, a 'war mode' post-quantum push, and a tightening withdrawal deadline."
summary: "An algorithm that its author says is mostly the work of AI, and that no human has fully checked, claims a new attack on the elliptic-curve math behind Bitcoin and Ethereum; by his own estimate it still cannot crack real keys. Ethereum is not waiting: the Foundation calls post-quantum security its top priority, has told Tornado Cash users to withdraw within days, and says a seven-person team has found an unpublished 'much more devastating' attack."
---

A new algorithm for breaking elliptic curve cryptography, the signature math that secures Bitcoin, Ethereum, and much else online, went public this week. Its author says it is mostly the work of an AI, and that no human has fully checked it. By his own rough estimate, it also cannot crack a real key faster than existing attacks, which are themselves far out of reach. Ethereum's developers are not waiting for the checking to finish. The Ethereum Foundation has put post-quantum security ahead of everything else on its roadmap, and test networks for the upgrade are already running.

## The claim

Kaiyi Zhang, a postdoctoral researcher at Tsinghua University, released the work on Tuesday (December 15). The paper claims a classical algorithm, needing no quantum computer, for the elliptic curve discrete logarithm problem: the hard math that stops anyone from computing a private key from a public one. The claimed running time is subexponential, meaning its cost grows far more slowly than the cost of the best attacks known today as key sizes grow.

Zhang describes it as the first publicly disclosed classical algorithm to reach that speed bound for the general problem. The paper cites earlier work from this year on the same problem, and the ranking is his own, not an audited finding.

The research preprint credits OpenAI Codex with much of the algorithm's design, the math, the formal proofs, and the writing. Its provenance statement says that, as of this version, "no part of the work has been both checked and understood by a human." Zhang also says OpenAI suspended his account that Tuesday morning, before the evening release, and that the reason has not been stated publicly.

## What is checked, and what is not

The release comes in two parts, and they carry different weight. A machine-checked proof in the Lean proof language covers the weaker claim that such an algorithm exists with an unspecified constant factor in its running time, and the release says that two external proof checkers accepted it. The sharper bound in the headline result has no end-to-end formal proof; supplementary checks cover parts of it, and the paper flags that gap.

Outside contributors are working on that gap in public. A proposed formalization claiming a complete machine-checked proof of the sharper bound was submitted on December 17, but as of publication it had neither an approving review nor a reply from the author. Another contributor built an independent verifier for three of the paper's sections, found 18 bugs, and reported that all 18 were in his own code, none in the paper; he did not test the sections where the claimed bound lives, and said so. A third effort proved the sharper bound inside a simplified cost model, while stating that the link between that model and a real machine remains unverified.

Several of the checks declare AI assistance. None of them has a sign-off from the author or an outside auditor. Scott Aaronson, writing on his blog Shtetl-Optimized, described the result as a major advance, though he said he had not checked the proofs himself.

## Why wallets are safe for now

None of this makes a wallet crackable today. Zhang's own rough estimate puts the method at about 2^151 operations on a 256-bit curve, worse than the roughly 2^128 operations of the best existing attack, which is itself far beyond what any real attacker can manage. None of the numbers are measurements from real hardware. No recovery of a real key with this method has been demonstrated, or claimed, in the material published so far.

## Ethereum's response: a BN254 warning, then "war mode"

The Ethereum Foundation moved before the paper appeared. A security warning it published on December 6, by researchers Justin Drake and Antonio Sanso, says the BN254 curve, used by privacy applications such as Tornado Cash, RAILGUN, and Privacy Pools, should now be treated as insecure even against ordinary, non-quantum computers. Ethereum L1 is not at risk, and ETH and tokens held in ordinary wallets are unaffected and need no action.

The advisory tells Tornado Cash users to "calmly withdraw their funds in the coming weeks": withdrawal is one transaction per deposit, to a wallet the user controls, ideally to a fresh address for privacy; the secret note that controls a deposit should never be shared, because no one legitimate will ask for it; and users should expect fake sites and fake recovery services. Rollups, bridges, and applications using BN254 proofs on any chain should re-examine their defence in depth. Most Ethereum applications remain unaffected.

Two days later, on December 8, the Foundation made the urgency official. "Until Ethereum is post-quantum on Mainnet, the EF is in war mode, and all hands are, to the fullest extent possible, on PQAI-related work," its announcement (PQAI #2: Cryptographic War Mode) says. Recent cryptanalysis and frontier AI capability developments have substantially increased the urgency, the announcement says, and post-quantum and post-AI security is now the top priority of everyone at the Foundation, regardless of role, even at the expense of progress on other roadmaps and internal initiatives.

The plan: the first upgrade, called Hegotá, targets release on mainnet in the first quarter of 2027, which would provide full in-protocol post-quantum security on the execution layer. A path for the consensus layer in the same quarter is being explored, with a full proposal expected soon. Parameters for the leanSPHINCS and leanXMSS signature schemes are about to be frozen, so wallets and apps can start building broader post-quantum support. Test networks are already running: the first joint test network for the upgrade launched this week, and the Foundation's development updates target a second one for December 18.

The migration does not move existing accounts by itself. The protocol change only adds the option of post-quantum signatures, and wallets and account owners must adopt them; an old key keeps its authority until every path that accepts it is closed. Exposure follows signatures: an account's public key stays hidden until others see a signature from it, and sending a transaction reveals the key for good, which is why the warnings single out addresses with exposed public keys.

## Drake tightens the deadline, and discloses an unpublished attack

During a webinar hosted by Ethereum Institutional on Wednesday (December 16), Foundation researcher Justin Drake, a co-author of the BN254 advisory, said Tornado Cash users should withdraw within days rather than weeks. More than $362 million remains in the protocol, which he said makes an attack economically viable to target: "You know potentially the cost of such an attack being significantly less than the hundreds of millions of dollars that are being secured by Tornado Cash."

Drake also revealed that a seven-person Foundation team has found a "much more devastating" attack on elliptic curve cryptography that it has not published. "We're working, you know, very, very hard to understand the consequences and publish in a responsible way," he said. He advised institutions holding more than $1 billion in customer funds at addresses with exposed public keys to consider moving their assets relatively soon, and named Binance, which on December 5 announced it would migrate its cold-wallet holdings to fresh addresses whose public keys had never appeared onchain, as moving to "bunker mode."

Earlier in the same webinar, Drake called Zhang's paper a "massive breakthrough" by a Chinese cryptographer, though he said the attack remained impractical. The Hacker News reviewed the webinar's automatically generated transcript, which matches the reported remarks, the Binance comment, and the billion-dollar threshold; the host, Ethereum Institutional, is an independent nonprofit and does not speak for the Foundation.

Net outflows from Tornado Cash have slowed since the warning: its Ether holdings fell by nearly 43,000 ETH in the three days to December 9, compared with just over 10,000 ETH in the following seven days, according to data compiled by PriFi.

## Background: a loud month of crypto warnings

The paper landed in a month already loud with warnings. On December 5, OpenAI and Anthropic said researchers at each company had separately found weaknesses in some of the cryptography that protects the internet, private disclosures they are keeping restricted and describe as no immediate threat to the public; both companies moved their own systems to post-quantum standards with a first-half-2027 target. The US government had acknowledged those findings three days earlier in an agency warning urging faster upgrades, and NIST said the next day that it remains confident in its post-quantum standards.

Whether those private findings, the Foundation's unpublished attack, and Zhang's public result describe the same mathematics is not established in anything published so far.

## What to do now

Official guidance so far splits by role:

- **Tornado Cash and other BN254 app users:** follow the Foundation's December 6 advisory. Withdraw deliberately, use a fresh address for each deposit, never share your note, and expect scam sites offering to help.
- **Holders:** most people need to do nothing today, because no migration path is live yet. Do not give a private key or seed phrase to anything offering to make a wallet quantum-safe.
- **Custodians and institutions:** map long-lived keys that control large value, prioritize high-value hot wallets, and plan around the first-half-2027 target rather than a fork date.
- **Everyone else running cryptography:** NIST's standards assessment stands. It remains confident in its post-quantum standards and advises accelerating the migration rather than rethinking it.

## Sources

- [The Hacker News: AI-Generated Attack on Bitcoin and Ethereum Cryptography Goes Public but Stays Impractical (Swati Khandelwal, December 17, 2026)](https://thehackernews.com/2026/12/ai-generated-attack-on-bitcoin-and.html): fetched and verified in full; the reporting base for this article, including the verification-effort details and the transcript check
- [Ethereum Foundation: A security warning about the BN254 curve (Justin Drake, Antonio Sanso, December 6, 2026)](https://blog.ethereum.org/2026/12/06/bn254-security-warning): primary source; fetched and verified in full
- [Ethereum Foundation: PQAI #2: Cryptographic War Mode (Fredrik, December 8, 2026)](https://blog.ethereum.org/2026/12/08/pqai-2): primary source; fetched and verified in full, including the Hegotá timeline and devnet details
- [Cointelegraph: Justin Drake urges Tornado Cash users to exit 'over the coming days' (Felix Ng, December 17, 2026)](https://cointelegraph.com/news/justin-drake-urges-tornado-cash-users-to-exit-over-the-coming-days): fetched and verified in full; source of the webinar remarks, the $362 million figure, the Binance cold-wallet migration, and the outflow data
- [Kaiyi Zhang's research preprint (hexagonmath.org/2612.02490v1)](https://hexagonmath.org/2612.02490v1): linked by The Hacker News; not fetched by this newsroom, so the paper's provenance statement is quoted via that reporting
- [NIST: statement on implications of recent research for cryptographic security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): linked by The Hacker News; the migration plan and user guidance live at [pq.ethereum.org](https://pq.ethereum.org/plan/)

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).