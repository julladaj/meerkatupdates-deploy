---
title: "Anthropic updates FlashProve, its provable-inference prototype, to up to 30x higher proof throughput, with architecture hiding and proof of safeguards"
date: 2026-12-19T01:09:00+07:00
lastmod: 2026-12-19T01:09:00+07:00
categories: ["AI"]
tags: ["Anthropic", "FlashProve", "provable inference", "zero-knowledge proofs", "zkSNARK", "model substitution", "open source", "Claude", "formal verification"]
description: "Anthropic has updated FlashProve, the open-source research prototype it released in November for proving that an AI reply came from the model a provider committed to in advance. In a December 17 research post, Anthropic and its academic collaborators report proof throughput up to 30x higher, up to 3,680 tokens per second per H100 on 1k-token requests from 110, context windows of up to 256k tokens, a variant that hides the model architecture, proofs that safeguards ran on a request and its reply, and a formally verified Rust verifier that compiles to WebAssembly."
summary: "The update keeps the November design: a provider commits to a model's weights once, an inference server answers as usual, and a separate recomputation server reruns the committed model and attaches a zero-knowledge proof; clients verify the proof in 0.3 to 0.6 seconds on one CPU core at 1k tokens. New this release: architecture hiding, where the provider publishes only a class of architectures in a domain-specific language called FlashCard, demonstrated with Llama 4 Maverick and NVIDIA Nemotron 3 Super; proof of safeguards, covering linear probes and LLM-based safeguards whose repository implementations are placeholders; a bf16 research proof of concept that commits to the original weights without quantization; and a fast Rust verifier proven with Aeneas to accept only what the Lean verifier accepts. Anthropic stresses that the proof shows a reply is consistent with the committed model rather than matching it token for token, that the protocol relies only on BLAKE2b modeled as a random oracle, and that the protocol and implementation were largely designed and written by Claude under human direction, with no independent security audit."
images: ["images/anthropic-flashprove-provable-inference-update-480.webp", "images/anthropic-flashprove-provable-inference-update-800.webp", "images/anthropic-flashprove-provable-inference-update-900.webp"]
image_credit:
  description: "News illustration from www.anthropic.com: original image from the source article page"
  credit: "Original image: www.anthropic.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.anthropic.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.anthropic.com/research/progress-on-flashprove"
---

Anthropic has updated FlashProve, the open-source prototype it released in November for proving that an AI reply came from the model a provider committed to in advance, making proofs up to 30 times more efficient and adding the ability to hide a model's architecture and to prove that safeguards ran on a request and its reply. The update was published on December 17, 2026, on Anthropic's research site, by a team from Anthropic and its academic collaborators at EPFL, MIT and the Anthropic Fellows Program.

## What FlashProve does

FlashProve is a commit-and-prove zero-knowledge proof system (a zkSNARK) for inference computations, targeting prefill, the phase in which a model processes a known prompt and reply in a single forward pass. In the design Anthropic describes, the provider commits to the model's secret weights once; the inference server generates replies as usual; a separate recomputation server, also run by the provider, reruns the committed model over each batch and produces a proof; and clients run the verifier. The proofs could help detect a compromised server that tampers with tokens or swaps the model, limit how much data can be exfiltrated in replies, and let a service provider show that it is serving a particular model, which Anthropic notes could help verify AI development pacing.

## What is new in this release

- Architecture hiding: instead of assuming the model architecture is public, the provider publishes only a class of architectures written in a domain-specific language called FlashCard, which combines blocks such as attention, mixtures of experts and state-space layers; the commitment and proofs hide which model in the class is used. As a proof of concept, Anthropic hid two quite different models, Llama 4 Maverick and NVIDIA's Nemotron 3 Super.
- Proof of safeguards: the same language lets a provider specify safeguard constraints on the inference computation and prove that safeguards ran on the request and reply. The provider commits to both a model specification and a safeguard specification. Two safeguard types are supported: probes, which apply a linear function to the model's activations, and LLM-based safeguards that ask a model whether an exchange is harmful. The safeguards in the repository are placeholders that demonstrate the mechanism; a proof confirms that a committed safeguard ran, not how effective it is.
- Improved efficiency: proving throughput is up to 3,680 tokens per second per H100 on 1k-token requests (2,900 with architecture hiding), up from 110 tokens per second in the previous release, achieved while using more precise weights (10- and 12-bit integers rather than 4-bit). Anthropic estimates the overhead at 3 to 5 times the cost of vLLM's prefill, or 4 to 7 times with architecture hiding. Verification takes 0.3 to 0.6 seconds on one CPU core at 1k tokens, and requests are batched into shared proofs (344 per proof for the fast variant at 1k tokens).
- Longer context windows: requests of up to 8k tokens fit on one GPU in short-context mode; in long-context mode a request spreads over several GPUs, reaching 256k tokens for the fast variant and 128k for the architecture-hiding and bf16 variants.
- A bf16 variant: the provider commits to the original weights in bf16 (a 16-bit floating-point format) without quantizing. It is a research proof of concept: the team fixes its own rounding rule for floating-point computation rather than reproducing the GPU's arithmetic, so small differences remain.
- A formally verified fast verifier: in addition to a formally verified executable Lean verifier, the release provides a fast verifier written in Rust. Using Aeneas, the team formally proves that its core logic accepts only what the Lean verifier accepts; the surrounding code and low-level speed optimizations are tested but carry no such guarantee. The Rust verifier also compiles to WebAssembly to run in a browser.

## What the proof does and does not guarantee

A proof shows that a reply is, on the whole, consistent with what an honest server could have plausibly sent; it does not guarantee a token-for-token match. In earlier experiments, a server and a verifier running the same model picked the same token at over 98% of positions. Anthropic is explicit about the gap: in tests, replies served from a 4-bit version of a model generally passed when checked against a committed 10-bit version on English text, while replies from an entirely different model almost never did. Even so, the company argues the weaker guarantee is useful: it limits data exfiltration, because a compromised server can convey only limited information through replies that pass verification, and it provides statistical evidence when a different model has been used, since a model that behaves differently will tend to drift from the committed one across many tokens and varied prompts.

Anthropic is equally candid about cost on real traffic: because requests are padded and chat history is proved again at each turn, the fast variant took 6 to 16 times vLLM's serving time for chats and 160 to 190 times as long for long agent sessions in synthetic loads. The earlier published figure of 70 to 95 times the cost of running the model is updated too: against a faster vLLM setup found for high load, the high-load figure climbs from 95 to about 170.

## Built by Claude, not yet audited by anyone

The protocol and implementation were largely designed and written by Claude under human direction, with the protocol's structure and many ideas coming from Alessandro Chiesa, Giacomo Fenzi and Guy Weissenberg; AI agents ran the tests and code audits described in the post. Confidence rests on formal verification and testing: Lean proves soundness, completeness and zero knowledge for an idealized prover, while the GPU prover is tested but not proved. Zero-knowledge was tested with no clear leaks found, though in one of 15 checks at 128k tokens a classifier told two models' proofs apart slightly better than chance, most likely by luck.

The cryptography relies only on a widely used hash function, BLAKE2b, modeled as a random oracle; the design is plausibly post-quantum and avoids structured assumptions such as factoring, discrete logarithms and lattices. The post stresses two open risks: the protocol, Lean statements and code have not had an independent security audit, and AI-written cryptographic protocols raise reward-hack concerns, including around the Fiat-Shamir step. Because the verifier is open source it can be audited, but the authors state that for closed-source verifiers, AI-generated cryptographic protocols should not be trusted based only on Lean random-oracle-model security.

## Caveats

- All performance figures are Anthropic's own measurements on Llama 4 Maverick; the "up to 30x" efficiency claim is the company's own.
- The research post carries a December 17, 2026 date but no publish time; the front-matter date is the earliest verified report with a timestamp (Crypto Briefing, December 18, 13:09 EST).
- The safeguards in the FlashProve repository are placeholders; a proof shows a safeguard ran, not that it is effective.
- The prototype has not had an independent security audit, and Anthropic says so explicitly; it is a research prototype, not a product.
- This library had no prior FlashProve article; this draft covers the December 17 update, and the original November release is linked from the post but was not fetched individually.

## Sources

- [Anthropic Research: Progress on FlashProve: New features and improved efficiency](https://www.anthropic.com/research/progress-on-flashprove): fetched in full; primary; December 17, 2026, by Alex Allain, Alessandro Chiesa, Miranda Christ, Rahul Dalal, Giacomo Fenzi, Ben Mayer, Roy Rinberg and Guy Weissenberg (listed alphabetically); all figures, features and guarantees above
- [Crypto Briefing: Anthropic says FlashProve update makes provable AI inference up to 30 times more efficient](https://cryptobriefing.com/anthropic-flashprove-update-provable-ai-inference): fetched in full; December 18, 2026, 13:09 EST, by Diego Almada Lopez; the tamper-evident-seal framing and the model-substitution motivation
- [FlashProve repository on GitHub](https://github.com/anthropics/FlashProve): linked from the post; the open-source release
- [Anthropic Research: the original FlashProve post](https://www.anthropic.com/research/provable-inference): linked from the update post; the November release; not fetched individually
- [TechCrunch: Anthropic is working on a system to prove AI models' identity](https://techcrunch.com/2026/11/03/anthropic-is-working-on-a-system-to-prove-ai-models-identity/): located via the search index; November 3, 2026; coverage of the original November release; not fetched directly
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).