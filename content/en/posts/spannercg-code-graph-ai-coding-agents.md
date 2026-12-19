---
title: "Google introduces SpannerCG, an open-source code-graph indexer and MCP tool that the company says lets AI coding agents use up to 50% fewer tokens and make up to 65% fewer tool calls on large repositories, by replacing multi-turn file scans with targeted graph queries"
date: 2026-12-19T07:00:00+07:00
lastmod: 2026-12-19T07:00:00+07:00
categories: ["AI"]
tags: ["Spanner", "SpannerCG", "Google Cloud", "AI coding agents", "MCP", "code graph", "open source", "Claude Code", "OpenAI Codex", "Google Antigravity", "token cost"]
description: "Google introduced SpannerCG, an open-source code-graph indexer and MCP tool, in a Google Cloud blog post dated December 19, 2026: the company says that, based on benchmarks with large multi-file repositories, agents using SpannerCG spend up to 50% fewer tokens and make up to 65% fewer tool calls, because the graph replaces inefficient multi-turn file scanning with deterministic search and graph traversals."
summary: "SpannerCG indexes repository syntax structures, symbol definitions, call paths and cross-repo dependencies into a queryable graph on Spanner, serves it over MCP to tools like Claude Code, Google Antigravity and OpenAI Codex, and keeps source files in the customer's environment while graph metadata lives in a customer-managed Spanner instance; the tool is MIT-licensed on GitHub, derived from CodeGraph by Colby Mchenry, runs on Node.js 22.16 or later, and its npm package @google-cloud/spannercg was created December 2, 2026 with latest version 0.1.19."
images: ["images/spannercg-code-graph-ai-coding-agents-480.webp", "images/spannercg-code-graph-ai-coding-agents-800.webp", "images/spannercg-code-graph-ai-coding-agents-900.webp"]
image_credit:
  description: "News illustration from cloud.google.com: original image from the source article page"
  credit: "Original image: cloud.google.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with cloud.google.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner"
---

Google has introduced SpannerCG, an open-source code-graph indexer and MCP tool, in a Google Cloud blog post dated December 19, 2026 by Charlie Qian and Piyush Mathur. Based on benchmarks with large multi-file repositories, SpannerCG allows AI coding agents to use up to 50% fewer tokens and make up to 65% fewer tool calls, and the company positions the tool as a way to cut the token bills that enterprise coding-agent rollouts accumulate when agents spend their turns searching for code.

## Why coding agents spend tokens finding code

According to the post, engineering leaders are equipping teams with AI coding agents such as Claude Code, Google Antigravity and OpenAI Codex, but when those agents are pointed at production codebases with hundreds of thousands of lines across microservices and use traditional file-search tools like grep, find and full-file reads, they often spend 40% to 60% of their conversation turns and token budgets just searching for code. The post names three bottlenecks. Premature token exhaustion: agents burn through tens of thousands of tokens just finding the right code, causing developers to hit usage caps, rate limits or context ceilings mid-task, often before writing any working code. Compounding multi-turn costs: when an agent loads 50,000 tokens of raw files during early exploration, those tokens are re-sent and re-billed on every subsequent conversational turn for the rest of the task. Context dilution and blind edits: flooding the context window with irrelevant files degrades model reasoning accuracy while leaving the agent unable to see the true blast radius of a change across microservices.

## What SpannerCG does

SpannerCG indexes repository syntax structures, symbol definitions, call paths and cross-repo dependencies, and builds a queryable graph within Spanner. Coding agents then execute targeted queries against that graph to retrieve precise code slices, caller chains and impact paths, eliminating redundant file reads and reducing token consumption, tool calls and non-deterministic responses.

The post lists six advantages. Lower token consumption: in internal A/B tests comparing standard agent file search against SpannerCG across open-source repositories, agents use up to 50% fewer tokens and make up to 65% fewer tool calls, with savings varying by codebase structure, language, model reasoning effort and agent harness output limits. Team-wide compounding savings: once the graph is indexed, every developer and all their agents benefit from the shared index. Safer changes via blast-radius analysis: call chains, references and test suites across multiple hops using compiler-verified bindings. Zero-checkout cross-repository navigation: agents can analyze cross-microservice relationships without local checkouts of large codebases. Enterprise code privacy and data sovereignty: parsing happens locally or in CI/CD pipelines and only structural graph metadata is stored in customer-managed Spanner instances governed by existing security policies, encryption keys and regional residency configurations. Incremental indexing and centralized governance: platform teams index repositories once in CI/CD and incremental syncs keep every agent querying the up-to-date state.

## How it works, in two steps

Step one is for DevOps and platform teams: install the open-source CLI with npm install -g @google-cloud/spannercg, sign in and configure a Spanner Enterprise instance with gcloud and spannercg setup, onboard each repository with spannercg census and spannercg index, optionally passing SCIP files for compiler-verified references, and commit the small spannercg.json file that carries only the repository ID and exclude patterns, never cloud coordinates. Running spannercg sync in CI/CD keeps the graph fresh as pull requests merge, and a Terraform template is available.

Step two is for developers: install the agent plugin, for which the post gives commands for Google Antigravity, Claude Code and OpenAI Codex, or install the CLI and run spannercg connect for any other MCP-compatible coding agent, then ask the agent to "Set up SpannerCG" to connect to the team's instance.

The GitHub README for cloudspannerecosystem/spannercg adds the detail. SpannerCG is MIT-licensed, runs on Node.js 22.16 or later, and is based on and derived from CodeGraph by Colby Mchenry, originally released under the MIT license, with both copyright notices preserved in the LICENSE file. The agent gets two tools, spannercg_explore for questions and spannercg_list_repos for the repo list, and the installer detects Claude Code, Cursor, Codex CLI, opencode, Hermes Agent, Gemini CLI, Antigravity and Kiro. Structural extraction covers TypeScript, JavaScript, Python, Go, Rust, Java, C#, Swift, Kotlin and several dozen other languages in one graph, with compiler-verified SCIP accuracy available for TypeScript/JavaScript, Python, Java, Kotlin, C#, Go, Rust, Ruby and C/C++. Individual developers can run it locally with the SpannerOmni Developer edition for 90 days.

## What this newsroom checked

This newsroom fetched the Google Cloud blog post in full and the GitHub README in full, and checked the npm registry and the GitHub repository metadata through the public GitHub API on December 20, 2026 (Thailand time): the repository was created November 30, 2026, last pushed December 17, 2026, carried 21 stars at check time, and the npm package @google-cloud/spannercg was created December 2, 2026 with its latest version 0.1.19 modified December 16, 2026. The codelab and the Spanner graph documentation links return 200. The library and the live site were checked for the same story: no existing SpannerCG or code-graph article.

## Caveats

SpannerCG is the vendor's own launch. The 50% and 65% figures come from Google's internal A/B tests across open-source repositories and are upper bounds: the post does not name the repositories, models or sample sizes, so the results are hard to reproduce independently, and no third-party benchmark numbers were published with this run's coverage. Shared team deployments require a Spanner Enterprise instance, so the associated cloud and operational costs need separate assessment, and the npm package is at an early 0.1.x version. The blog page shows December 19, 2026, but a search-index snapshot of the same URL showed December 18, 2026 and one aggregator published coverage on December 18; this article uses the date shown on the page. The Hacker News thread about the tool (46 points at the time of this newsroom's check) is community discussion, not a source.

## Sources

- [Google Cloud blog: Cut AI coding agent token costs with code graphs on Spanner](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner): fetched in full; primary; Charlie Qian and Piyush Mathur, December 19, 2026 as shown on the page; the benchmark claims, the 40-60% search-turn figure, the six advantages, the two-step setup, the SCIP note and the SpannerOmni 90-day edition
- [GitHub: cloudspannerecosystem/spannercg README](https://github.com/cloudspannerecosystem/spannercg): fetched in full; MIT license, derived from CodeGraph by Colby Mchenry; Node.js 22.16+, the two roles, the commands, the agent and language support; repository metadata (created November 30, 2026, pushed December 17, 2026, 21 stars) checked through the public GitHub API on December 20, 2026 (Thailand time)
- [npm registry: @google-cloud/spannercg](https://www.npmjs.com/package/@google-cloud/spannercg): created December 2, 2026, latest version 0.1.19 modified December 16, 2026
- [Hacker News item 50967147](https://news.ycombinator.com/item?id=50967147): community discussion, 46 points at the time of this newsroom's check; not a source

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).
