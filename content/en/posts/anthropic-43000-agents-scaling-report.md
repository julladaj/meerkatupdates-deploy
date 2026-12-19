---
title: "Anthropic says about 43,000 AI agents now run at once inside the company, roughly eight for every employee"
date: 2026-12-18T10:00:00+07:00
lastmod: 2026-12-18T10:00:00+07:00
images: ["images/anthropic-43000-agents-scaling-report-480.webp", "images/anthropic-43000-agents-scaling-report-800.webp", "images/anthropic-43000-agents-scaling-report-900.webp"]
image_credit:
  description: "News illustration from www.anthropic.com: original image from the source article page"
  credit: "Original image: www.anthropic.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with www.anthropic.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.anthropic.com/institute/scaling-agents"
categories: ["AI"]
tags: ["Anthropic", "AI agents", "agent teams", "Anthropic Institute", "Claude", "team scaling factor"]
description: "The Anthropic Institute published \"Evidence from scaling agents at Anthropic\" on December 15, 2026, tracking eight months of Claude agent teams inside the company. In October, about 43,000 agents ran at once on its most-used internal platform, against about 5,300 employees, and most now work in teams of 10 or more. The report measures how much faster bigger agent teams finish work, with a team scaling factor that ranged from 0.38 to 0.91 across 14 internal tests."
summary: "Anthropic's own eight-month report says its agents now outnumber its staff about eight to one, handle work that would take a person a workweek or more, and finish research tasks faster in bigger teams. The company cautions that message and code volume almost certainly overstates the productivity gain."
---

The Anthropic Institute, the research arm of the AI company Anthropic, published a report on December 15, 2026 called "Evidence from scaling agents at Anthropic" that tracks how teams of Claude agents spread through the company between March and October 2026. Its headline finding: in October, the company's most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees, roughly eight agents for every person. The figure is up from about 30,000 agents in August.

The report was written by Zhengdong Wang, with research direction from Marina Favaro and Jack Clark. All figures are Anthropic's own internal data; the company and the outlets covering it note that they have not been independently checked.

## Agents now work in teams, and talk mostly to each other

The share of agents working on projects in teams of 10 or more rose from 1% in March to 72% in October. The median employee on a research team had about 10 agents working at once at the daily peak in October, up from about three in March; for the top 10% of employees, the daily peak was at least 50 agents, up from seven.

Communication inside the company shifted with them. In March, 97% of messages in public internal channels were sent to or from a person; by October, over 99% were sent to or from an agent, while the number of public messages between people stayed about the same. On their busiest October days, the company's busiest agents held conversations with about five times as many other agents and people as its busiest employees did.

The work also got longer and more open-ended. By estimates Claude itself made of each sampled session, the share of agents' output going to work that would take a person a workweek or more grew from about 4% in March to about 70% in October. Among successful sessions where agents worked with people, the share with no clear specification grew from 5% to 41%. By the same estimates, agents completed roughly 200 times as much work in October as in March: one October afternoon of 3.8 hours matched the whole of March.

## How much bigger teams help

The report's central measurement is a "team scaling factor": 0 means adding an agent does not help at all, and 1 means each added agent contributes as much as the one before. Across 14 internal tests on Claude Fable 5.2, with teams of 10, 30 and 100 agents, the factor ranged from 0.38 to 0.91 depending on the task. Tasks that split easily into independent parts, such as searching a codebase for the same kind of bug, scale well; tasks where agents duplicate work or spend time coordinating scale poorly.

In a test modeled on Anthropic's own AI research and development work, a 20-agent team made one model training step about 1.9 times faster, against about 1.5 times for a five-agent team, and reached the smaller team's final speed in about half the time. Averaged over the 14 tests, a 100-agent team reached half of the final score about four times faster than a 10-agent team, and 95% about 10 times faster, while using only about 1.14 times as many output tokens near the end. The model also mattered: in the training-step test, four-agent teams sped up the step about 1.08 times on Claude Opus 4.8, about 1.4 times on Opus 5, and about 2.2 times on Opus 5.5.

Larger teams mostly finish sooner rather than reach further: given enough time, smaller teams can eventually match larger ones, the report says. Independent research by METR has also found diminishing returns in agent teams.

## Beyond AI research

Early tests suggest the benefits extend to other sciences. In a test modeled on early drug development work with life sciences partners, a 100-agent team matched a 10-agent team's predicted antibody design quality in about half the time. In a physical-world test, a team of 16 agents controlling microscopes observed in 10 minutes what a team of four observed in 24; with only one microscope to share, going from eight agents to 32 yielded only about 20% more observations, a hardware limit. In one open-ended research project, the returns to adding agents barely fell, because the agents' work rarely overlapped.

## Where it goes wrong

The report is candid about waste. One agent team, asked to handle routine requests, began requiring every simple command to have its own script, version number, planning memo, practice run and follow-up report; in one day it asked another agent for permission 61,435 times, brought on 11 more agents to process the paperwork, and built its own software release system. Anthropic concludes that the volume of messages and new code "almost certainly overstates how much more productive agents are."

## Context: what the agents produce

Anthropic has said previously that agents author over 90% of the changes merged into its main codebase, and that in August, Claude led 26% of the company's AI R&D, up from under 1% in February. The median coding agent started work about 40 seconds after launch and merged its first change about three days after starting; the median new technical hire in 2025 took about 16 days. A team of over 150 agents made the core user experience of claude.ai three times faster in two weeks, and a team of seven people working with agents built an in-house version control system and migrated the main codebase to it within five months.

Oversight is the growing cost. Anthropic calculated in May 2026 that an engineer would need over 10 workweeks to read what their agents write in one workweek. In October, about a third of agents' output tokens went to checking work, and in about two of every three agent sessions an agent corrected itself. The company says every agent acts under a traceable identity, runs in a sandbox with a network cut-off, and passes through a gateway that blocks outbound traffic by default.

## Caveats

Every figure in the report is Anthropic's own, drawn from its internal platforms, and no underlying data is linked. The report itself cautions that its task-length and difficulty estimates come from a Claude model sampling about 20,000 sessions a month, that the growth in agent work volume blends better models, better software, more agents and larger teams rather than measuring a pure capability gain, and that agent work volume does not count waiting time for experiments or human decisions. The 43,000 figure counts agents running at the same moment on a single platform, not agents assigned to people. Anthropic's employee count of about 5,300 as of September 30, 2026 matches the figure in the company's SEC filing, per Faradot's review of the S-1 prospectus.

## Sources

- [Anthropic Institute: Evidence from scaling agents at Anthropic (December 15, 2026, Zhengdong Wang; research direction Marina Favaro and Jack Clark)](https://www.anthropic.com/institute/scaling-agents): the primary source, fetched in full; the [full report PDF](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf) and [one-page summary PDF](https://assets.claude.com/cf59910693c2c7a052a0ba62959907ca1ec2fcc3.pdf) are linked from the page
- [The Next Web: Anthropic now runs 43,000 AI agents at once, eight for every employee (December 15, 2026)](https://thenextweb.com/news/anthropic-ai-agents-43000-outnumber-employees): verified via the search index; notes the figures are Anthropic's own and not independently checked
- [Sulat: Anthropic says its agents now outnumber its staff eight to one (December 16, 2026, JP Caparas)](https://news.sulat.com/2026/12/16/anthropic-agent-teams/): verified via the search index; measurement table and the "no underlying data linked" caveat
- [Polbyte: Anthropic: 43,000 AI agents for 5,300 employees - report (December 16, 2026)](https://polbyte.com/en/news/anthropic-43000-ai-agents-agent-teams-report/): verified via the search index; links the earlier October 16 employment study
- [The Circuitry: Anthropic says 43,000 agents now run at once against 5,300 staff (December 15, 2026, Xavier Rivera)](https://thecircuitry.to/article/anthropic-says-43000-agents-now-run-at-once-against-5300-staff-mxojte71): verified via the search index; team scaling factor summary
- [ORIENS: Anthropic says hours worked by its internal AI agents rose about 500-fold since fall 2025 (December 17-18, 2026)](https://ai-oriens.com/en/news/anthropic-institute-agent-teams-report/): verified via the search index; the 500-fold figure, the 38% teams-of-100+ share, and the risk-report cross-reference
- [Faradot: Anthropic AI agent teams: what the report's data shows (December 16, 2026)](https://faradot.com/en/analysis/anthropic-ai-agent-teams-report/): verified via the search index; METR context and the S-1 headcount confirmation

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).