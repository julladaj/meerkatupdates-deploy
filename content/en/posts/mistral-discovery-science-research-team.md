---
title: "Mistral announces Mistral Discovery, a Bell Labs-style science research team building open frontier AI"
date: 2026-12-22T07:00:00+07:00
lastmod: 2026-12-22T07:00:00+07:00
draft: false
images: ["images/mistral-discovery-science-research-team-480.webp", "images/mistral-discovery-science-research-team-800.webp", "images/mistral-discovery-science-research-team-900.webp"]
image_credit:
  description: "News illustration from mistral.ai: original image from the source article page"
  credit: "Original image: mistral.ai (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with mistral.ai"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://mistral.ai/news/mistral-discovery"
categories: ["AI"]
tags: ["Mistral", "Mistral Discovery", "AI for science", "open science", "open weights", "CERN", "ASML", "CNRS", "physics", "quantum matter"]
description: "French AI company Mistral has announced Mistral Discovery, a new in-house research team of about a dozen scientists working in the spirit of Bell Labs on hard fundamental problems, with partnerships spanning CERN, ASML, CNRS, INRIA and Samsung and a commitment to open methods, datasets and models."
summary: "Mistral Discovery combines domain scientists, AI researchers and engineers to conduct fundamental research and shape the next generation of open models. The team has operated for a few months; Mistral says its Mistral 5 models lead open-weight physics and mathematics benchmarks ahead of Claude Fable 5.1 on CritPt and RiemannBench, and it is building a CERN physics model trained on billions of simulated LHC collisions."
---

French AI company Mistral has announced Mistral Discovery, a new in-house research team dedicated to scientific discovery that the company describes as working in the spirit of Bell Labs. Announced December 22, 2026, the team brings together domain scientists, AI researchers and engineers to tackle hard fundamental problems and, in Mistral's framing, to return frontier AI to the scientists whose work helped make the underlying models possible. The announcement is a bet on open science: Mistral says it will publish the methods, datasets and thinking traces behind its work, positioning itself against what it calls the gatekeeping of the tools of discovery by a handful of companies.

## A team in the spirit of Bell Labs

Mistral Discovery has two missions, per the announcement: conducting ambitious research with scientists inside and outside Mistral, and leveraging the hardest scientific problems to shape the next generation of open models and AI tools that scientists can build upon. The team has already been operating for a few months, conducting fundamental research in physics and improving the scientific capabilities of Mistral's recent models. It numbers about a dozen scientists and, Mistral says, will grow significantly in the coming year, backed by the full weight of the company's research, engineering and compute resources.

The framing is deliberately pointed. Scientists whose work made recent advances possible "increasingly have no guarantee of access to the models their research helped build," the announcement reads, and access, and what one is permitted to ask, "is decided by a handful of companies gatekeeping the tools of discovery." Mistral calls its answer scientific sovereignty: open access to the methods and tools behind discovery, now including AI models. The company is hiring scientists and AI researchers who will "challenge them, improve them and help decide what we build next," and says members of the team already teach at École Polytechnique and École Normale Supérieure in Paris.

## Instruments for the physical world

Mistral says Discovery will build new computational instruments beyond plain automation rather than automating narrow, repetitive technical tasks. The goal is novel simulation methods for the physical world, from quantum matter to macroscopic molecules and materials, with applications in clean energy, chemical engineering and drug discovery. Alongside physical simulations, the team works on scientific reasoning and large language model workflows directly with Mistral's model teams, with the stated goal of frontier reasoning that is open, fast and cheap enough to run on academic hardware, even a single laptop.

As an example of the approach, the announcement cites a pair of preprints released with École Polytechnique (arXiv:2612.08449 and arXiv:2612.15105) introducing neural-network architectures that better predict the dynamical properties of materials or gases of atoms used to build quantum simulators. It also describes a statistical physics PhD student who used Mistral 5 Flash through the vibe-cli tool to build an interactive WebGPU visualizer, complete with its own fast Fourier transform, simulating hundreds of thousands of particles in real time.

## Partnerships from CERN to ASML

Mistral says Discovery lays the groundwork for new research tools through partnerships with CNRS, INRIA, universities, CERN, ASML and Samsung, while letting their hardest problems feed back into its research. The most prominent is CERN: Mistral signed a statement of intent to build a specialized physical model trained on billions of simulated LHC collisions to help drive particle physics and the design of the next detector. CERN's own announcement of the partnership, dated October 15, 2026, describes the ambition to develop a single pretrained Large Physics Model, the first foundation model for collider physics, trained on billions of simulated proton-proton collisions at the Large Hadron Collider to support tasks from reconstructing particle collisions and identifying particles to flagging unexpected signals and evaluating future detector designs. Per Physics Today reporting, CERN's AI lead has said the model should be about as complex as GPT-3 and trained on 1 to 10 trillion tokens. The statement of intent is not a contract, and neither side has disclosed a budget or timeline.

With ASML, Mistral's Applied Science team built a transformer that forecasts the behavior of pressure and velocity fields based on material properties while cutting computational cost, per a preprint (arXiv:2610.14687). Mistral's AI for Engineering team also introduced Crashtral, a physics foundation model that predicts how cars deform when crashing with millimeter accuracy at a small cost.

## Openness, and the numbers Mistral cites

True to its open-weight culture, Mistral says Discovery will release what underpins its results: methodologies, datasets and thinking traces, so scientists everywhere can reproduce and extend the methods. As a first step, the company is building an open mathematical dataset with CNRS, INRIA and mathematicians worldwide so that frontier mathematical capabilities remain open to everyone.

Mistral also cites benchmark results for its existing models. Over the last three months, it says, Mistral 5 Flash and Nano went from trailing on research-level physics and mathematics to leading the open-weight field on CritPt, RiemannBench, BrokenArXiv and the general MathArena leaderboard, ahead of Claude Fable 5.1 on CritPt and RiemannBench, with models seven times smaller than Kimi K3.1. For this year's International Mathematical Olympiad, Mistral says Mistral 5 Flash and Claude Fable 5 both earned a perfect 42/42, at less than $1 for Flash versus $51 for Claude, and that Nano comfortably cleared the gold-medal threshold of 29 points for about $2. For the William Lowell Putnam Mathematical Competition held December 5, 2026, Mistral says both models solved 11 of 12 problems. Its smallest model, Nano, produced four solutions to Erdős problems on a student laptop for under $3, per the announcement. The company notes the trials ran in sandboxed environments with no web access and no tools, were judged by an independent frontier model, and included measures to exclude training-data contamination.

## Hiring and an open invitation

Mistral is actively growing the team across seniority levels, with openings for domain experts in chemistry, materials science, physics, mathematics, biology and medical sciences; AI researchers working on LLM workflows and reasoning for scientific tasks; research interns; a computational chemist and materials science lead; and quantum physicists. The announcement closes with an open invitation to the scientific community: a scientist's access to the best AI models "should not depend on who signs their paycheck."

## Caveats

The announcement is Mistral's own first-party post, and the benchmark and competition results are company-supplied; the chart in the post attributes other models' scores to the Surge AI leaderboard as of December 21, 2026. The team has operated for a few months, so the announcement reveals an existing group rather than a brand-new one. The CERN partnership is a statement of intent signed on October 15, 2026, months before this announcement, and is not a contract with a disclosed budget or timeline. The primary source carries the date (December 22, 2026) without a time; the front-matter date uses midnight UTC per the convention for date-only primary sources.

## Sources

- [Mistral: Mistral Discovery: Frontier AI in the hands of scientists (December 22, 2026)](https://mistral.ai/news/mistral-discovery): the primary source, fetched and verified in full, including the team description, the two missions, the Bell Labs framing, the simulation and reasoning goals, the CERN, ASML, CNRS, INRIA and Samsung partnerships, the open-science commitments, the benchmark and competition claims and the hiring list
- [CERN: CERN and Mistral join forces to accelerate AI for science (October 15, 2026)](https://home.cern/cern-and-mistral-join-forces-to-accelerate-ai-for-science/): verified via the search index; corroborates the statement of intent, the Large Physics Model ambition, the training on billions of simulated LHC collisions and the CERN and Mistral quotes
- [Physics Today: CERN unveils plans for AI foundation model to tackle particle physics (November 30, 2026)](https://physicstoday.aip.org/news/cern-unveils-plans-for-ai-foundation-model-to-tackle-particle-pysics): verified via the search index; source of the GPT-3-complexity and 1-to-10-trillion-token details from CERN's AI lead
- [Officechai: After Anthropic Bars AI Research On Future Models, Mistral Launches Mistral Discovery With The Ambition Of Bell Labs And The Openness Of CERN (December 22, 2026)](https://officechai.com/ai/after-anthropic-bars-ai-research-on-future-models-mistral-launches-mistral-discovery-with-the-ambition-of-bell-labs-and-the-openness-of-cern/) and [CryptoBriefing: Mistral AI launches Mistral Discovery to build open AI tools for science (December 22, 2026)](https://cryptobriefing.com/mistral-ai-launches-mistral-discovery-science/): verified via the search index; carrier coverage framing the announcement against Anthropic's restrictions and noting the team's size and the Bell Labs and CERN framing

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).