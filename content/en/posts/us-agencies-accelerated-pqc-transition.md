---
title: "Five US agencies warn that mathematical discoveries by frontier AI labs put some traditional public-key encryption at risk, name the algorithms to replace first, and urge an accelerated move to post-quantum standards as Chrome prepares a 2027 cutoff for P-256 certificate chains"
date: 2026-12-31T06:00:00+07:00
lastmod: 2026-12-31T06:00:00+07:00
draft: false
categories: ["Technology"]
tags: ["post-quantum cryptography", "PQC", "NSA", "CISA", "NIST", "ODNI", "ONCD", "encryption", "elliptic curve", "Diffie-Hellman", "DSA", "Google Chrome", "Anthropic", "OpenAI", "cryptography", "cybersecurity"]
description: "Five US agencies say mathematical discoveries by frontier AI labs pose a risk to some traditional public-key cryptography, name the algorithms to replace on an accelerated timeline, and urge a faster move to post-quantum standards; Google says Chrome will block ECDSA P-256 certificate chains from March 15, 2027."
summary: "The Office of the Director of National Intelligence, the Office of the National Cyber Director, the NSA, CISA and NIST issued a follow-up joint statement on December 30, 2026 saying that mathematical discoveries by US frontier AI labs threaten some traditional public-key encryption, listing DSA, deprecated Diffie-Hellman groups, pairing-based and certain prime-field elliptic-curve algorithms for accelerated replacement with NIST post-quantum standards, while Google sets a March 15, 2027 deadline for ECDSA P-256 certificate chains in Chrome."
images: ["images/us-agencies-accelerated-pqc-transition-480.webp", "images/us-agencies-accelerated-pqc-transition-800.webp", "images/us-agencies-accelerated-pqc-transition-900.webp"]
image_credit:
  description: "News illustration from bleepingcomputer.com: original image from the source article page"
  credit: "Original image: bleepingcomputer.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with bleepingcomputer.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/"
---

Five US federal agencies said on December 30, 2026 that mathematical discoveries by US frontier AI labs have revealed findings that pose a risk to some traditional public-key cryptography, and they are calling on organizations to accelerate their move to post-quantum cryptography (PQC) with greater urgency. The joint statement was issued by the Office of the Director of National Intelligence (ODNI), the Office of the National Cyber Director (ONCD), the National Security Agency (NSA), the Cybersecurity and Infrastructure Security Agency (CISA) and the National Institute of Standards and Technology (NIST), and follows an earlier December 2, 2026 statement from the same agencies.

## What the statement names for replacement

The joint statement lists the cryptographic algorithms that should be migrated to post-quantum standards on an accelerated timeline:

- DSA (Digital Signature Algorithm)
- Deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24)
- Elliptic Curve Pairing-based cryptography
- Cryptography based on prime-field elliptic curves other than P-384 or P-521 (such as EC DH P-256, EC DSA P-256, or Ed25519)

The agencies said DSA, the deprecated Diffie-Hellman groups and pairing-based cryptography are the most vulnerable and should be mitigated immediately, by configuring or updating to approved cryptography, adding compensating controls, or adding layers of protection until full updates can be made. Elliptic curve cryptography has the broadest impact: P-256 underpins many TLS connections and digital certificates, while Ed25519 is commonly used for SSH keys and software signing, so it should be transitioned quickly in line with NSA's Commercial National Security Algorithm (CNSA) guidance and NIST and CISA advice. High-value assets should be prioritized where the algorithm and exposure are the same.

## What the AI labs found

BleepingComputer, citing the companies, reported that Anthropic and OpenAI have confirmed that they independently discovered the weaknesses while testing unreleased AI models. The companies said the flaws lie in the mathematical foundations rather than in any specific software, but did not name all of the affected algorithms. The agencies' statement does not explain what the weaknesses are, how practical an attack would be, or report any exploitation. NIST said it has assessed the recent research and remains confident in the security of its post-quantum standards, which the AI labs say are not affected by the discoveries and rely on different mathematical principles.

## The accelerated migration timeline

NIST published a revised cryptographic algorithm transition schedule alongside the statement, on a new web page showing the status of each NIST-approved algorithm and the dates when its status changes. According to NIST's Computer Security Resource Center, elliptic-curve cryptography on curves smaller than 384 bits, including P-256 and Ed25519, is now deprecated and NIST recommends migrating off these curves now; finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are disallowed. NIST is accelerating the transition from quantum-vulnerable public-key algorithms, such as RSA and elliptic-curve cryptography, to its post-quantum standards ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205). Owners of national security systems should move to the CNSA 2.0 suite, or CNSA 1.0 until 2.0 implementations are available. The statement also pointed to Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks," which President Trump signed in June 2026, as part of more than a decade of US effort to push the move to PQC standards.

## The Chrome deadline

Google has said that starting March 15, 2027, Chrome will block website certificates if any certificate authority in their chain uses an ECDSA P-256 key. The change applies to certificates that chain to a root in the Chrome Root Store, not to locally trusted private PKIs. According to Google, P-256 certificate authorities accounted for about 25% of the unexpired TLS certificates trusted by Chrome as of December 2, although more than 99% of those were due to expire before the deadline. Organizations that cannot make the transition in time are advised to switch to algorithms that remain approved under NIST's revised guidelines, or to apply compensating controls, prioritizing high-value and internet-facing systems and data that must stay confidential for longer.

## What is not known

The agencies stressed that their December 2 assessment - that the advances did not pose an immediate and widespread threat - has not changed, but that the migration should now be treated with an increased sense of urgency and prioritization. The statement did not name all of the affected algorithms, did not explain the weaknesses or how practical an attack would be, and did not report any exploitation. It also did not name RSA among the algorithms to replace, since RSA's exposure to a future quantum computer is a separate, longer-term concern that NIST is also addressing through its post-quantum migration.

## Caveats

The primary source is the US Government's "USG Follow-Up Joint Statement on Post Quantum Cryptography," published by CISA on December 30, 2026 and fetched in full for this article, together with NIST's revised transition schedule on its Computer Security Resource Center, also dated December 30, 2026. BleepingComputer reported the statement on December 30, 2026 and is the carrier cited here for the Anthropic and OpenAI confirmation and the Chrome deadline. The government statement uses the phrase "frontier SI labs," an acronym it does not define; BleepingComputer identified the labs behind the discoveries as Anthropic and OpenAI. The statement does not explain the weaknesses, how practical an attack would be, or whether any exploitation has occurred. This article is published on December 31, 2026 (ICT) in response to the December 30 statement, so the front-matter date follows the publication date rather than the statement's date.

## Sources

- [CISA: USG Follow-Up Joint Statement on Post Quantum Cryptography (December 30, 2026)](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography): the primary source - the five-agency joint statement (ODNI, ONCD, NSA, CISA, NIST), fetched in full on December 31, 2026, stating that mathematical discoveries by US frontier labs pose a risk to some traditional public-key cryptography, naming DSA, deprecated Diffie-Hellman groups, pairing-based and certain prime-field elliptic-curve algorithms for accelerated PQC migration, and calling for immediate mitigation of the most vulnerable algorithms
- [NIST CSRC: Accelerating Cryptographic Algorithm Transition Timelines (December 30, 2026)](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition): NIST's revised transition schedule, deprecating elliptic curves smaller than 384 bits (including P-256 and Ed25519) now, disallowing finite-field Diffie-Hellman and MQV with FIPS 186-type parameters, and accelerating the move to ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205)
- [BleepingComputer: "NSA confirms weaknesses in ECC, DSA, and Diffie-Hellman cryptography" (December 30, 2026)](https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/): the carrier report, adding that Anthropic and OpenAI confirmed independent discovery while testing unreleased models and that Chrome will block ECDSA P-256 certificate chains from March 15, 2027

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).