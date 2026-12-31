---
title: "Google is upgrading Android's network stack to be quantum-resistant by rolling out hybrid post-quantum key exchange, pairing classical X25519 with NIST's ML-KEM-768 as X25519MLKEM768, as the preferred TLS 1.3 key exchange mechanism on supported Android 12 and newer devices through January 2027, according to an Android Developers blog post of 29 December 2026 by the Android team, which said the change will be followed by phasing out trust in public ECDSA P-256 certificate-authority root and intermediate certificates shortly after Chrome's transition on 15 March 2027"
date: 2026-12-31T07:00:00+07:00
lastmod: 2026-12-31T07:00:00+07:00
draft: false
categories: ["Technology"]
tags: ["Android", "Google", "post-quantum cryptography", "TLS", "ML-KEM", "X25519MLKEM768", "ML-DSA", "PQC", "quantum computing", "The Hacker News"]
description: "Google is rolling out hybrid post-quantum key exchange, pairing classical X25519 with NIST's ML-KEM-768 as X25519MLKEM768, as the preferred TLS 1.3 key exchange mechanism on supported Android 12 and newer devices through January 2027, according to an Android Developers blog post of 29 December 2026, which said the upgrade is part of making Android's network stack quantum-resistant against harvest-now, decrypt-later attacks."
summary: "Google has announced that it is upgrading Android's network stack to be quantum-resistant, rolling out hybrid post-quantum key exchange X25519MLKEM768 - which pairs classical X25519 with NIST's ML-KEM-768 - as the preferred TLS 1.3 key exchange mechanism on supported Android 12 and higher devices through January 2027, according to an Android Developers blog post of 29 December 2026 by Android team members Bram Bonné, Sebastian Poreba and Shuaibo Huang. The change updates Android's classical fallback order to prefer P-384 ahead of X25519 and P-256, and Google said it will phase out trust in public certificate-authority root and intermediate certificates using ECDSA P-256, while still accepting leaf certificates, shortly after Chrome's transition on 15 March 2027; it also plans to add support for private ML-DSA trust anchors in early 2027 and a post-quantum trust store based on Merkle Tree Certificates later in the year. The safeguards roll out automatically on supported devices without requiring setting changes from users."
images: ["images/android-post-quantum-tls-rollout-480.webp", "images/android-post-quantum-tls-rollout-800.webp", "images/android-post-quantum-tls-rollout-900.webp"]
image_credit:
  description: "News illustration from developer.android.com: original image from the source article page"
  credit: "Original image: developer.android.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with developer.android.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://developer.android.com/blog/posts/securing-androids-network-connections-for-the-quantum-era"
---

Google has announced that it is upgrading Android's network stack to be quantum-resistant to help protect users against future quantum computing threats, rolling out hybrid post-quantum key exchange as the preferred TLS 1.3 key exchange mechanism on supported devices. The plan, set out in an Android Developers blog post of 29 December 2026 by Android team members Bram Bonné, Sebastian Poreba and Shuaibo Huang, pairs the classical X25519 algorithm with NIST's ML-KEM-768 in a hybrid mechanism called X25519MLKEM768.

## What Google announced

The post lists four planned steps. First, Google will roll out hybrid post-quantum key exchange (X25519MLKEM768) as the preferred TLS 1.3 key exchange mechanism on supported Android 12 and higher devices through January 2027, and update the classical fallback order to prefer P-384 ahead of X25519 and P-256. Second, Google will phase out trust in public Certificate Authority (CA) root and intermediate certificates using ECDSA P-256 - leaf certificates remain accepted - shortly after Chrome's transition, which is scheduled to take effect on 15 March 2027. Third, it will add support for private ML-DSA trust anchors in early 2027. Fourth, it will add a post-quantum trust store based on Merkle Tree Certificates (MTCs) later in the year.

"Enabling hybrid key exchange (X25519MLKEM768) helps protect confidentiality, while adding ML-DSA support prepares Android for quantum-resistant authentication," the Android team wrote. "Android will also fall back to stronger classical policies, preferring P-384 and distrusting P-256 public CA roots and intermediates, as a safety net for servers that don't yet support post-quantum cryptography."

## What it means for users and app developers

The company said the concern is that recorded traffic could be decrypted years later - a "store now, decrypt later" attack - and that classical server signatures could eventually be forged. On supported Android 12 and higher devices, the safeguards roll out automatically without requiring setting changes from users, helping protect apps that use the default network stack as server support expands.

For app developers, the post notes that WebView, HttpEngine, Cronet and Chrome rolled out ML-KEM support in 2024-2025 as the preferred key exchange mechanism, and that the change to elliptic-curve prioritization to prefer P-384 ahead of X25519 and P-256 is in the early stage of rollout. For Conscrypt-based surfaces such as HttpsURLConnection, and common third-party embedded HTTP clients like OkHttp in their default TLS configuration, ML-KEM support and P-384 prioritization are targeted to roll out in January 2027 through Google Play system updates. Developers are urged to verify that their servers, CDNs, load balancers and TLS-terminating endpoints are RFC 9846 (TLS 1.3) compliant and correctly handle multi-packet TLS ClientHello messages - split across multiple TCP segments, as well as larger QUIC Initial packets - and to verify that servers and firewalls, with a focus on bot-protection and DoS-protection solutions, correctly support changing key exchange groups and signature algorithms. The default key exchange mechanism order in Conscrypt is planned to change from X25519, P-256, P-384 to X25519MLKEM768, P-384, X25519, P-256 in January 2027.

## Context

The shift comes amid growing concern that mathematical discoveries by leading artificial-intelligence labs could pose a risk to some traditional public-key cryptography, prompting the United States and the United Kingdom to advise organizations to migrate to post-quantum cryptography on an accelerated timeline. The joint guidance flags four algorithm groups for migration - DSA, deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24), elliptic-curve pairing-based cryptography, and cryptography based on prime-field elliptic curves other than P-384 or P-521 (such as EC DH P-256, EC DSA P-256 or Ed25519) - to secure against harvest-now, decrypt-later (HNDL) attacks. Google's Android rollout is one of several recent post-quantum migrations by major technology companies, alongside plans Microsoft and Meta have set for 2027.

## Caveats

The technical details rest on the Android Developers blog post of 29 December 2026 and the companion Google Security blog post, both of which describe plans rather than a completed rollout; the hybrid key exchange reaches supported devices "through January 2027," and the Conscrypt default-order change and the private ML-DSA trust anchors are scheduled for 2027 and have not yet shipped as of the announcement. Google has not stated what share of Android devices are on Android 12 or higher, and the phased rejection of ECDSA P-256 certificate-authority roots and intermediates depends on the Chrome transition taking effect on 15 March 2027. The framing that AI-lab mathematical discoveries motivated the urgency is from The Hacker News carrier report rather than the Android blog post, which attributes the change to future quantum computing threats generally. The front-matter date follows the Android Developers blog post, which carries a publication date of 29 December 2026 with no clock time, so the date-only convention applies; The Hacker News carrier report is of 31 December 2026.

## Sources

- [Android Developers: "Securing Android's network connections for the quantum era" (Bram Bonné, Sebastian Poreba, Shuaibo Huang, 29 December 2026)](https://developer.android.com/blog/posts/securing-androids-network-connections-for-the-quantum-era): fetched in full on 31 December 2026; the primary source - the four-step plan, the X25519MLKEM768 hybrid mechanism, the fallback order, the ECDSA P-256 phase-out, the ML-DSA and Merkle Tree Certificate plans, and the app-developer guidance
- [Google Security: "Post-quantum security on Android: From hardware to applications"](https://blog.google/security/post-quantum-security-on-android/): the companion official post on the same effort
- [The Hacker News: "Google Rolls Out Post-Quantum TLS Protection for Supported Android 12 and Newer Devices" (Ravie Lakshmanan, 31 December 2026)](https://thehackernews.com/2026/12/google-rolls-out-post-quantum-tls.html): fetched in full on 31 December 2026; the carrier - the rollout details and the government post-quantum migration context

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).