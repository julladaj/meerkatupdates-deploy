---
title: "Anthropic open-sources Rattle, a Rust-like language that proves programs correct all the way down to the executable bytes, as a research preview"
date: 2026-12-17T22:10:54+07:00
lastmod: 2026-12-17T22:10:54+07:00
categories: ["AI"]
tags: ["Anthropic", "Rattle", "AnTT", "formal verification", "dependently typed", "open source", "LLM code", "x86"]
description: "Anthropic has published Rattle, a Rust-like, dependently-typed programming language built for end-to-end formal verification, on GitHub under the Apache 2.0 license as a research preview; the repository was created December 17, 2026 (15:10 UTC per the GitHub API) and drew roughly 6,000 to 8,700 stars within two days. Rattle lets functions carry requires and ensures contracts, checked by Anthropic's AnTT proof assistant, and compiles to x86-64 Linux executables whose bytes are proved to preserve the program's semantics; its demos include a verified zlib decompressor and a translated Lean Mathlib of over 230,000 theorems. The README warns the tools are not security audited, unmaintained and not to be used in production."
summary: "Rattle's stated goal, in the README's words, is that \"formal verification of programs is a critical technology for enabling the correct and secure development of software when LLMs write most code\". The repository bundles the Rattle compiler and standard library, AnTT (the dependent type theory and proof assistant contracts are written in), and a formal x86 and Linux model in both Lean and AnTT on which Linux boots and GCC, Python, Java with JIT, nginx and Doom run. Headline claims, all self-reported and labelled preliminary in the README: debug builds aimed at 10x faster than Rust with under 100ms incremental edit-to-binary; a verified self-hosted O3 backend competitive with LLVM O3; a verified zlib that decompresses whole files about 1.5x as fast as libdeflate in a preliminary benchmark; and AnTT holding nearly all of Lean's Mathlib (over 230,000 theorems translated and checked) plus a 1.4 GB of checked proof terms for a Lean proof of the Generalized Riemann Hypothesis based on Levent Alpöge's proof with Claude, which the README itself flags as not peer-reviewed. The warnings are equally prominent: a research preview, not maintained and not accepting contributions; \"not security audited, so it should not be used for deployment or verification of untrusted or malicious code\"; known holes in both AnTT and Rattle; proofs that end at an x86 and Linux model whose match with the real thing is tested, not proved; no guarantees for programs built without proofs; and x86-64 Linux only, with no glibc. A third-party writeup the same day, \"Three bugs in Anthropic's verified Rattle parser\", drew 175 points on Hacker News."
images: ["images/anthropic-rattle-formal-verification-preview-480.webp", "images/anthropic-rattle-formal-verification-preview-800.webp", "images/anthropic-rattle-formal-verification-preview-900.webp"]
image_credit:
  description: "News illustration from github.com: original image from the source article page"
  credit: "Original image: github.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with github.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://github.com/anthropics/rattle"
---

Anthropic has published Rattle, a Rust-like programming language built so that programs can be proved correct end to end, down to the bytes of the executable that runs on the processor, on GitHub under the Apache 2.0 license. The repository, created December 17, 2026 at 15:10 UTC per the GitHub API and last pushed the same evening, is labelled a research preview: \"Not maintained and not accepting contributions.\" Its own README carries the warning in bold: Rattle \"is not security audited, so it should not be used for deployment or verification of untrusted or malicious code.\"

## What Rattle is

Rattle is a dependently-typed language in the Rust family: its syntax, type system, MIR intermediate representation and standard library follow Rust's, its borrow checker follows Polonius, and it is aimed at low-level systems programming, \"from OS kernels and drivers to language runtimes to distributed systems\". Functions are annotated with requires and ensures contracts, written in AnTT, Anthropic's dependent type theory and proof assistant; the compiler lifts those contracts into proof obligations over MIR, and lowers MIR into x86-64 Linux executables through verified backends, each of which must prove it preserves the program's semantics. The README is candid about the soft spot: because the surface language has no defined semantics yet, \"the frontend's compilation of Rattle source to MIR is trusted.\"

The three stated goals: correctness (end-to-end verification of general-purpose programs, memory safety by default, scaling up to functional correctness proofs of large systems, with environment assumptions stated clearly); fast compilation (debug builds aimed at 10x faster than Rust, and under 100ms from an edit to a binary in incremental mode); and fast binaries (a fully verified, self-hosted O3 backend \"competitive with LLVM O3\"). The motivation is explicit: \"We believe formal verification of programs is a critical technology for enabling the correct and secure development of software when LLMs write most code.\" The design is intended to scale as models get smarter and can help mechanize proofs.

## The demos

The repository ships three headline demos. A verified compiler translates a small expression language to x86 executables, with a one-line theorem: when Linux loads and runs the bytes it emits, they print what the interpreter returns. A verified zlib decompresses whole files about 1.5x as fast as libdeflate, \"the fastest unverified library in our preliminary benchmark\", with three implementations meeting the same 500-line specification and even the inline AVX-512 assembly proved. A verified ray tracer is proved from the physics over real numbers down to floating point, SIMD and threads, and is \"competitive with industry ray tracers on millions of shapes (preliminary)\".

AnTT, the proof assistant, holds \"nearly all of Lean's Mathlib\": over 230,000 theorems translated and checked, plus an existing Lean proof of the Generalized Riemann Hypothesis, based on Levent Alpöge's proof with Claude, translated into 1.4 GB of AnTT proof terms and checked; the README notes that proof \"has not been peer-reviewed yet\". A formal x86 processor and Linux model, executable in Lean, boots Linux from reset to a shell on four processors, can boot a second Linux inside a virtual machine, and runs real user-space applications: GCC, Python, Java with its JIT, nginx and Doom; Lean itself runs on the model, checking a proof about the model while running on it.

## The warnings

The security section is unusually blunt for a launch. Both AnTT and Rattle \"have known holes, and there may be more. Please do not use either for production use cases.\" Bootstrapping the Rattle toolchain depends on AnTT, \"which is currently unverified\", which in turn uses the Rust toolchain. The proofs end at a model of x86 and Linux \"whose match with the real ones is tested, not proved\", and the model assumes its environment: no processor or kernel bugs, no debugger attached, nothing writing to the program's memory through /proc. A check \"does not defend against hostile build files or forged caches\"; Rattle makes no guarantees for a program built without proofs; and calls to C take their declared contract as an axiom, so no theorem covers the resulting executable. The repo supports x86-64 Linux with no glibc, and its open-questions list spans effect systems, contract legibility, liveness and constant-time proofs, FFI, kernel development, more targets, scaling to distributed systems and package management.

## Reception

The main Hacker News thread, posted December 18, 2026 at 16:15 UTC, had reached 562 points by the time of this run's fetch; The Context and One Step Tech Digest reported roughly 6,000 to 6,900 stars in the first day, and the GitHub API showed 8,726 stars at fetch time. The same evening, a third-party writeup titled \"Three bugs in Anthropic's verified Rattle parser\" (modulovalue.com) reached 175 points on Hacker News, a reminder that the proofs cover Rattle programs, not the toolchain's every corner.

## Caveats

- The front-matter date is the GitHub repository creation timestamp (2026-12-17T15:10:54Z, via the GitHub API), the closest thing to an original publish time; the repository was pushed the same day at 18:59 UTC, may have been created private and made public later that day, and drew its widest coverage December 18-19 (HN thread December 18, 16:15 UTC).
- Every performance and speed figure (10x debug builds, under-100ms incremental, the 1.5x zlib result, the O3 backend comparison) is Anthropic's own and labelled preliminary or aimed-for in the README; none is independently benchmarked here.
- The star counts are a moving target: 8,726 at fetch time versus 6,000-6,900 reported by the December 18-19 digests.
- The README's own security section states the tools are unaudited, unmaintained and unfit for production; the modulovalue parser-bug writeup was not fetched individually.
- No Anthropic blog post or announcement accompanied the release in the sources checked; the repository itself is the primary.

## Sources

- [GitHub: anthropics/rattle README](https://raw.githubusercontent.com/anthropics/rattle/main/README.md): fetched in full (via raw.githubusercontent.com); primary; the language design, goals, demos, security warnings, open questions and Apache 2.0 license; repository metadata (created 2026-12-17T15:10:54Z, pushed 2026-12-17T18:59:46Z, 8,726 stars, Apache-2.0) via the GitHub API at fetch time
- [Hacker News: Anthropic's Rattle Language](https://news.ycombinator.com/item?id=50953345): main thread posted 2026-12-18T16:15:01Z, 564 points and 355 comments at fetch time (via the Algolia API); related threads: \"Rattle: Anthropic's Formally Verified Rust\" (item 50952448, 12 points) and \"Three bugs in Anthropic's verified Rattle parser\" (item 50958822, modulovalue.com, 2026-12-18T23:17:24Z, 179 points; not fetched)
- [The Context: AI Frontier Daily Briefing, 2026-12-19](https://thecontext.dev/en/briefing/2026-12-19/): fetched via search index; the first-day star count, the 444-point HN figure, the benchmark claims and the research-preview framing
- [One Step Tech Digest EP277, 2026-12-19](https://yiichenhi.com/en/digest/2026-12-19/): fetched via search index; 6,898 stars, 481 points and 328 comments at its write time; the kernel/driver/runtime targeting and the README warnings
- [Kim Kyung-jin AI Institute briefing, 2026-12-19](https://kimkj.com/en/ai-board-en/?mod=document&uid=25476): fetched via search index; the December 17 release dating, the AnTT theorem count and the no-commercial-deployment advice
---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).