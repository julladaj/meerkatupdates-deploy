---
title: "Perplexity launches Perplexity for Engineering, a coding agent that switches AI models mid-task"
date: 2026-12-19T00:00:00+07:00
lastmod: 2026-12-19T00:00:00+07:00
images: ["images/perplexity-for-engineering-coding-agent-480.webp", "images/perplexity-for-engineering-coding-agent-800.webp", "images/perplexity-for-engineering-coding-agent-900.webp"]
image_credit:
  description: "News illustration from thenextweb.com: original image from the source article page"
  credit: "Original image: thenextweb.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with thenextweb.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://thenextweb.com/news/perplexity-for-engineering-coding-agent-claude-code-codex"
categories: ["AI"]
tags: ["Perplexity", "Perplexity for Engineering", "coding agent", "Code Mode", "Teammates", "Artificial Analysis", "CLI"]
description: "Perplexity announced Perplexity for Engineering on December 17, 2026, a coding agent that lets engineers switch between frontier models from different providers in the middle of a task while keeping the same workspace, files and history. It is available now in the Mac app and the Perplexity CLI for macOS and Linux, on Pro and Max plans. Perplexity says its CLI tops Artificial Analysis's independent Coding Agent Index at 60.2, and The Next Web reports GitHub Copilot sits a tenth of a point behind at 60.1."
summary: "Every task runs on one harness called Code Mode, which holds the tools, files and instructions, so context lives in the harness rather than in any single model; two models can work as a pair, one writing code and the other reviewing it. Connected Devices links laptops, workstations and remote Linux or GPU servers, and persistent Teammates agents keep long-running work going after the laptop closes. Perplexity's own tests put its pass rates within two percentage points of each provider's native tool at 21 to 28 percent lower API cost than Codex and Claude Code."
---

Perplexity has launched Perplexity for Engineering, a coding agent that can switch between AI models from different companies in the middle of a task. The company announced it on December 17, 2026, and it is available now in the Mac app and the Perplexity CLI on macOS and Linux for Pro and Max subscribers, putting the AI search company in direct competition with Anthropic's Claude Code, OpenAI's Codex and Cursor, according to The Next Web's December 18 report.

## One workspace, many models

Every task runs on the same agent software, which Perplexity calls Code Mode. The harness gives a model its tools, files and instructions, and the task's context lives there rather than in any one model: the back-and-forth with the agent, the knowledge of the code base and the major product decisions. An engineer can choose a different model for each task, and even within a single task, between two messages, can switch to a model from a different provider while the task keeps its history. When a new frontier model is released, the engineer can move to it mid-task and keep the context already built. Two models can also work as a pair, with one writing code and the other reviewing it.

## Compute where the task needs it

Connected Devices links a laptop, a workstation and remote Linux or GPU servers to the Mac app and the CLI, and existing SSH configs can be imported. A unit test that needs only the checkout can run on the laptop; an integration test that needs a staging database with no public address can run only on a machine that can reach it; GPU load tests can run on an NVIDIA DGX. Tasks started in the Mac app or the CLI can be tracked from the web, Slack, iOS or Android, where an engineer can also review diffs, so the laptop can close and the work continue.

## Persistent agents for long-running work

Perplexity Teammates are persistent agents that take standing assignments and keep working after the laptop closes. Engineers hand work to a Teammate in Perplexity or in Slack; Teammates check in and report on their work and do not take consequential actions without approval. A Teammate stays on its assignment and keeps a history of what it has done and when. Shared Projects on the web and in Slack bring a team and multiple Teammates into one workspace with a live repository state.

## The benchmark claims

On the Artificial Analysis Coding Agent Index, an independent benchmark dated December 17, 2026 in Perplexity's post, the Perplexity CLI ranks at the top with 60.2. The index averages three benchmarks covering 322 tasks, including software engineering changes to open-source repositories, work in the terminal and questions about changes in codebases, and scores each agent as a model plus its harness. Perplexity's score comes from a multi-model configuration in which Gemini 4 Carbon (high) writes the code and Claude Opus 5.5 (max) reviews it; the components are FrontierCode-AA 2.0 at 46.3, Terminal-Bench 4.1 at 67.7 and SWE-Atlas-QnA-AA at 66.7. In their providers' own tools, Perplexity says Gemini 4 Carbon scores 55 and Claude Opus 5.5 scores 58. The Next Web reports GitHub Copilot sits a tenth of a point behind at 60.1, and Claude Code with Claude Fable 5.2 scores 58.5.

Perplexity also ran Terminal-Bench 4.1, a set of 66 command-line tasks, on frontier models from Anthropic, OpenAI and Google, each in Perplexity's tool and in its provider's own harness (Claude Code, Codex or Antigravity) at low, medium and high effort. It says its pass rates landed within two percentage points of the native harness on every model, at cost parity with Antigravity, 21 percent lower API cost than Codex and 28 percent lower than Claude Code. Its published example, Claude Opus 5.5 at high effort, shows the Perplexity tool at a 56 percent pass rate and $3.04 average cost against Claude Code at 55 percent and $4.31.

## Perplexity on Perplexity

Perplexity says the vast majority of pull requests across its repositories are authored, reviewed and merged end-to-end with Perplexity Computer. On CobbleDB, the storage system it uses to retrieve web pages at search time, two engineers worked with hundreds of coding agents to build the core infrastructure in two months: the engineers set the architecture and decided what went into production, while the agents followed the work across code reviews, builds and rollouts. After the migration, the median time to read a batch of pages fell from 31.4 ms to 5.6 ms, per the post.

Chief executive Aravind Srinivas wrote on X, as quoted by The Next Web, that in the first week of December, 80 percent of the company's pull requests were created with Perplexity. He said merged pull requests grew 3.7 times over six months, incidents fell 11 percent over the past three months and the rate of reverted code dropped by more than 55 percent. Versions for the browser and Windows, and enterprise support, are coming soon, he added.

## Availability

Perplexity for Engineering is available today in the Mac app and the Perplexity CLI (macOS and Linux) for all Pro and Max plans. Engineers already using Claude Code or Codex can migrate their chats, skills and remote MCP servers, per the migration docs Perplexity links. For teams, Perplexity Enterprise adds identity, governance, sharing and resource-management controls, and teams can share org-level skills under one model-agnostic budget. The Next Web notes that Perplexity was reported in July to be building a coding tool internally under the name Teammate, a name that now belongs to the product's persistent agents, and that the launch follows the December 14 year-end update in which Srinivas said a new round valued Perplexity at $35 billion with participation from Nvidia.

## Caveats

- The 60.2 Coding Agent Index score is a multi-model configuration (Gemini 4 Carbon writing, Claude Opus 5.5 reviewing) in the Perplexity harness, not a single model's score; the Artificial Analysis index page itself was not fetched for this article and is linked from Perplexity's post.
- The cost figures (21 and 28 percent below Codex and Claude Code, parity with Antigravity) come from Perplexity's own Terminal-Bench test, not an independent benchmark.
- The GitHub Copilot (60.1) and Claude Code (58.5) figures are The Next Web's reading of the same index.
- Srinivas's internal-adoption figures come from his X post, quoted via The Next Web (X blocks direct fetch).
- The CobbleDB figures and the migration docs are from Perplexity's own post and linked pages; the linked CobbleDB post and docs were not fetched individually.

## Sources

- [Perplexity blog: Introducing Perplexity for Engineering](https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering): fetched in full; primary source, December 17, 2026, the launch and availability, Code Mode and mid-task switching, Connected Devices, Teammates, the Coding Agent Index figures and components, the Terminal-Bench table, the CobbleDB figures, and the migration and enterprise links
- [The Next Web: Perplexity launches a coding agent that swaps AI models mid-task](https://thenextweb.com/news/perplexity-for-engineering-coding-agent-claude-code-codex): fetched in full; December 18, 2026, by Ana Maria Constantin; the Copilot 60.1 and Claude Fable 5.2 58.5 figures, the Teammate history and the July report, the $35 billion December 14 round, and the Srinivas X post quotes
- [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents): linked from the Perplexity post; not fetched individually
- [Perplexity blog: CobbleDB](https://www.perplexity.ai/hub/blog/cobbledb): linked from the Perplexity post; not fetched individually
- [Migration docs from Claude Code and Codex](https://github.com/perplexityai/perplexity/blob/main/docs/getting-started/migrate-from-claude-and-codex.md): linked from the Perplexity post; not fetched individually
- [Aravind Srinivas on X](https://x.com/AravSrinivas/status/2133618590335094924): via The Next Web; X blocks direct fetch

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).