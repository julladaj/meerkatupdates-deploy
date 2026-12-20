---
title: "OpenAI's public math repository now carries a claimed proof of the Birch and Swinnerton-Dyer rank conjecture for every elliptic curve over the rational numbers, added December 19, 2026 together with a Riemann-hypothesis proof for those curves, a finiteness theorem for Tate-Shafarevich groups and the full BSD formula over global function fields, all written by an unnamed internal OpenAI model"
date: 2026-12-20T08:19:35+07:00
lastmod: 2026-12-20T08:19:35+07:00
categories: ["AI"]
tags: ["OpenAI", "openai/math", "Birch and Swinnerton-Dyer conjecture", "elliptic curves", "Millennium Prize Problems", "Riemann hypothesis", "Tate-Shafarevich group", "Lean", "AI mathematics", "number theory"]
description: "OpenAI added four manuscripts to its public openai/math GitHub repository on December 19, 2026 claiming proofs of the Birch and Swinnerton-Dyer rank conjecture for every elliptic curve over the rational numbers, the Riemann hypothesis for those curves and their symmetric powers, finiteness of Tate-Shafarevich groups of abelian varieties over number fields, and the full BSD formula over global function fields; the repository's README says the manuscripts were produced by an unnamed internal OpenAI model as part of evaluating it on open research problems, and the collection is not peer-reviewed."
summary: "The openai/math repository gained four new manuscripts on December 19, 2026: proofs that for every elliptic curve over the rational numbers the rank of its rational points equals the order of vanishing of its L-function at s=1 (the BSD rank conjecture, one of the seven Millennium Prize Problems), the Riemann hypothesis for those curves and their symmetric powers, finiteness of Tate-Shafarevich groups over number fields, and the full BSD formula over global function fields. The repository README says the work came from an unnamed internal OpenAI model posed roughly 4,000 open problems, averaging about three hours of ChatGPT Pro thinking compute per result; about 42 percent of the collection's top-line results have Lean formalizations, and the rank result leaves the BSD leading coefficient undetermined in general. The material went public when the release was merged into the repository on December 20, 2026 at 01:19 UTC (08:19 in Bangkok); there was no blog post or announcement, and the claims have not been peer-reviewed."
images: ["images/openai-math-bsd-rank-conjecture-480.webp", "images/openai-math-bsd-rank-conjecture-800.webp", "images/openai-math-bsd-rank-conjecture-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://github.com/openai/math"
---

OpenAI's public math repository on GitHub now carries four manuscripts claiming proofs of the rank conjecture of Birch and Swinnerton-Dyer for every elliptic curve over the rational numbers, the Riemann hypothesis for those curves and their symmetric powers, the finiteness of Tate-Shafarevich groups of abelian varieties over number fields, and the full Birch and Swinnerton-Dyer formula over global function fields. The additions, dated December 19, 2026 in the repository's history, were merged into the public repository on December 20, 2026 at 01:19 UTC (08:19 in Bangkok time) without a blog post or announcement, and the repository's own README says the manuscripts were produced by an unnamed internal OpenAI model.

## What the result says

The Birch and Swinnerton-Dyer conjecture, usually called BSD, is one of the seven Millennium Prize Problems, each carrying a $1 million prize from the Clay Mathematics Institute. It links two very different descriptions of an elliptic curve, a type of cubic equation that sits at the center of modern number theory: the arithmetic side, how many independent rational solutions the curve has, measured by its rank, and the analytic side, the behavior of an associated L-function at the point s=1. The rank conjecture, proved in the new manuscripts according to their statements, says these two quantities are always equal: the rank of the rational points equals the order of vanishing of the L-function at s=1.

The proof, as described in the manuscript's own README, establishes both inequalities separately, using results from the companion papers on symmetric powers and on Tate-Shafarevich groups. It leaves the leading coefficient of the L-function undetermined in general; an earlier paper in the same collection, dated October 7, 2026, proves the full BSD formula for curves whose Selmer group has corank zero or one, and the new Tate-conjecture paper completes the full formula over global function fields, where the rank equality and the predicted leading-coefficient value are both proved for every abelian variety.

## The four manuscripts and the Lean proofs

The December 19 family, numbered 386 in the repository catalogue, contains four manuscripts: the rank conjecture for elliptic curves over the rational numbers; the Riemann hypothesis for those curves and their symmetric powers, meaning every zero of the completed L-function has real part 1; the finiteness of Tate-Shafarevich groups of abelian varieties over number fields; and the Tate conjecture for divisors in positive characteristic, from which the full BSD formula over global function fields follows.

The repository also publishes Lean formalizations, in which a proof assistant checks each step independently of the AI that produced it. For this family, Lean proves the rank equality over the rational numbers, the elliptic Riemann hypothesis as part of the rank argument, the finiteness of the Tate-Shafarevich groups together with the equality of the p-primary Selmer corank and the Mordell-Weil rank for each prime p, and the full BSD formula over global function fields; the extension of the Riemann hypothesis to higher symmetric powers is not part of the formalization, according to the repository's Lean guide.

## How the work was produced

The repository's README describes the collection as the output of evaluating OpenAI's models on open research problems, expanded after performance on existing mathematical evaluations saturated. The model, which the README does not name, was posed approximately 4,000 problems, and on average each result used three hours of ChatGPT Pro thinking compute with that model. The catalogue now holds 756 manuscripts organized into 381 families, with about 42 percent of top-line results formalized in Lean. OpenAI frames the manuscripts as "a form of raw research data, rather than polished academic papers", says some unformalized results could have issues, and defers "to the math community completely on matters of credit, precedence, and concurrent work".

The December 19 addition follows a run of quiet releases through December: twelve manuscripts on December 12, including one on Schanuel's conjecture, and four on December 14 claiming a proof of Beal's conjecture with a new proof of Fermat's Last Theorem. Secondary reporting, including a Wikipedia article titled "OpenAI bulk release of mathematical papers", describes the December 12 batch as also claiming the abc conjecture and the extended Riemann hypothesis; this newsroom verified the December 12 and December 14 entries in the repository's own history file and did not fetch the secondary articles. None of the December releases came with an announcement; the December 19 material surfaced on Hacker News in the early hours of December 20 UTC, where commenters noted the main paper runs to more than 800 pages and asked whether an official announcement existed, since only the repository commit was visible.

## Context: a year of AI mathematics

The result lands in the middle of what the journal Science named its 2026 Breakthrough of the Year: the transformation of mathematics by AI. Meerkat Updates covered Science's December 17 announcement and the Anthropic claim, announced November 20 by mathematician Levent Alpöge using Claude, of a proof of the Riemann hypothesis; the OpenAI collection here concerns elliptic curves, a different but closely related Riemann-hypothesis statement. Science's editorial and the mathematicians it interviewed warned that machine-made proofs are outpacing human understanding; OpenAI's own README makes a similar point in framing its manuscripts as raw data for the community to examine.

## What this newsroom checked

This newsroom fetched the openai/math repository README, the history file, the December 19 paper's README and the family's Lean guide in full on December 20, 2026 (Thailand time), and checked the commit timestamps through the GitHub API: the manuscripts were committed at 01:14 UTC and merged at 01:19 UTC on December 20, 2026, the timestamp used for the front matter; the manuscript itself carries a December 19, 2026 edition date. The library and the live site were checked for the same story: there is no prior coverage of the openai/math repository or of a BSD rank result, and the Science Breakthrough of the Year article covers a different claim.

## Caveats

The claims are OpenAI's own: the repository is not peer-reviewed, the model is unnamed, and OpenAI itself says some unformalized results could have issues and that it will keep updating the collection with Lean formalizations as it obtains them. The rank result does not settle the full BSD conjecture over the rational numbers, because the leading coefficient remains undetermined in general. The Hacker News items (posted December 20, 00:59 and 01:22 UTC, 16 and 37 points at this newsroom's check) are community discussion, not a source. The Wikipedia article and the secondary blogs named above were not fetched; their claims are labeled as secondary here.

## Sources

- [GitHub: openai/math repository README (at the December 20, 2026 release commit)](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf): fetched in full; primary source; the model-evaluation framing, the roughly 4,000 problems, the three-hours-of-compute average, the 756-manuscript catalogue and the ~42% Lean formalization share
- [GitHub: openai/math history file](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/history.md): fetched in full; primary source; the December 19, 2026 entry describing family 386 and its four manuscripts, the December 14 Beal entry and the October 7 low-Selmer-corank paper
- [GitHub: the rank conjecture paper, README and PDF](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026): fetched in full (README); primary source; the statement proved, the two-inequalities method, the undetermined leading coefficient and the companion-paper dependencies
- [GitHub: Lean guide for family 386](https://github.com/openai/math/blob/82134501e62799757b9ca899d24403885c3dd1bf/lean/docs/386.md): fetched in full; primary source; the formalization scope, including what is and is not formalized
- [GitHub API commit list for openai/math](https://api.github.com/repos/openai/math/commits): checked December 20, 2026; the December 19 manuscripts committed at 01:14:40 UTC and merged at 01:19:35 UTC, and the December 5, 12 and 15 release commits
- [Hacker News: "OpenAI's proof of the rank conjecture of Birch and Swinnerton-Dyer for EC over Q"](https://news.ycombinator.com/item?id=50972351): community discussion, posted December 20, 01:22 UTC, 37 points at check; the 800-page paper note and the missing-announcement question
- [Wikipedia: "OpenAI bulk release of mathematical papers"](https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers): secondary context on the release pattern; not fetched by this newsroom

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 20, 2026 · Last updated: December 20, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).