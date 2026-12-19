---
title: "Cohere launches North Code, an AI coding platform whose agents build, review and maintain code under company-wide rules, with on-premises deployment planned for 2027"
date: 2026-12-17T21:00:00+07:00
lastmod: 2026-12-17T21:00:00+07:00
categories: ["AI"]
tags: ["Cohere", "North Code", "AI coding", "enterprise AI", "code review", "governance", "cubic", "Model Vault", "NVIDIA Nemotron", "on-premises", "sovereign AI"]
description: "Toronto-based Cohere announced North Code on December 17, 2026, an enterprise AI coding platform that combines coding agents, an optional security review on every pull request and centralized governance over models, tools, commands and spending into one product. The agents implement features, review code and run maintenance, handing tested changes to engineers to approve; a proprietary cyber-capable model trained by Cohere, built on the cubic code-review company Cohere acquired in November 2026, can flag vulnerabilities and propose fixes before code merges. North Code is model-agnostic, runs on dedicated Cohere infrastructure today, and is planned for customers' own cloud accounts and on-premises servers in 2027, targeting banks, governments and other regulated companies that cannot send proprietary code to an outside AI cloud. Cohere says its own engineers used the platform more than three times as much as their previous favorite coding tool within weeks of the internal rollout."
summary: "Cohere, the Toronto AI company, launched North Code on December 17, 2026, its first AI coding platform, aimed at enterprises whose privacy rules keep them away from model clouds. Coding agents take work from issue trackers, write and test changes and run background maintenance, while engineers approve what ships; when a pull request opens, North Code runs a first review round, writes tests and can scan repositories for vulnerabilities on request, and an optional security check by Cohere's own cyber-capable model explains issues and proposes fixes, built on technology from cubic, the code-review startup Cohere bought in November 2026. Administrators control which models, tools, shell commands and MCP servers each team may use, which actions need human approval, and per-person and per-team budgets, with an exportable audit log of every model call; teams can make rules stricter, never looser. Models come from any provider, including Cohere's, NVIDIA's Nemotron coding models, Amazon Bedrock, Microsoft Azure, Google Vertex AI or self-hosted open weights, with private inference through Cohere Model Vault. The platform runs on dedicated Cohere infrastructure now, with customer-cloud and on-premises deployment planned for 2027; Cohere has not published pricing, and BetaKit reports it is a separate subscription from the North workplace platform. North Code lead Paul Sanglé-Ferrière told the Globe and Mail that many regulated organizations are not using any AI coding tools today, and told BetaKit the fear is an agent going rogue and uploading code and customer data. Cohere reports internal weekly users nearly tripled, with almost 9 in 10 still using it four weeks later; the product is built on open-source projects including OpenCode and T3 Code."
images: ["images/cohere-north-code-enterprise-coding-platform-480.webp", "images/cohere-north-code-enterprise-coding-platform-800.webp", "images/cohere-north-code-enterprise-coding-platform-900.webp"]
image_credit:
  description: "News illustration from cohere.com: original image from the source article page"
  credit: "Original image: cohere.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with cohere.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://cohere.com/blog/introducing-north-code"
---

Cohere, the Toronto-based AI company, announced North Code on December 17, 2026, an enterprise AI coding platform that puts coding agents, a security review on every pull request and company-wide rules over models and spending into one product. The platform is available for enterprise deployments on dedicated Cohere infrastructure now, and Cohere plans deployment in customers' own cloud accounts and on their own servers in 2027.

## What the agents do

North Code agents take on implementation, code review and maintenance, delivering tested changes for engineers to approve and ship. Cohere's product examples include prototyping tasks from Jira requirements, migrating and testing a batch job, explaining how an order flows from an API to a database, and refactoring code to match a repository's standards.

When a pull request, a proposed change to a company's codebase, opens, North Code runs the first round of review, writes tests to increase coverage and scans repositories for vulnerabilities on request. An optional security review before merge uses a proprietary cyber-capable model trained by Cohere: it flags issues, explains why they matter and proposes a fix that engineers or agents review and can challenge. That review workflow builds on cubic, the AI code-review company Cohere acquired in November 2026.

Automations can run on schedules or respond to events such as a failed build or a newly filed bug, and the platform measures adoption, usage and cost per team.

## Control over models, rules and spend

North Code is model-agnostic. Administrators connect models from providers they choose and can switch a team's default model in a single setting: Cohere models, open models through Cohere Model Vault for private inference, NVIDIA Nemotron agentic coding models, or routing through existing agreements on Amazon Bedrock, Microsoft Azure or Google Vertex AI, plus self-hosted endpoints.

A central governance layer applies the same policy on developer laptops and in cloud sandboxes: which models, tools, shell commands and Model Context Protocol servers each group may use, which commands require human approval and which actions are blocked outright. Teams and repositories can make rules stricter, never looser. Every model call passes through the layer and is recorded in an exportable audit log, and budgets can be capped per person and per team across every agent and model.

Local agent transcripts stay on the developer's laptop, and prompts and code reach only the model endpoints the organization approves. IT teams deploy with standard device-management tools, signed installers, version pinning and single sign-on.

## Why Cohere is entering the coding market

Cohere frames the product around a problem it says has kept large organizations from using coding agents: in environments with strict privacy and security requirements, sending proprietary code to a model provider's cloud often is not an option, and agents spread across thousands of laptops need central security policies, visibility and spend controls.

North Code lead Paul Sanglé-Ferrière told the Globe and Mail that because of those rules "a lot of them are not using any" AI coding tools, and told BetaKit, "What people are really scared [of] is that a developer runs an AI agent, that agent goes rogue, and takes all your code and customer data and uploads it to the internet." The Globe and Mail notes the launch puts Cohere against Anthropic's Claude Code and OpenAI's Codex; Cohere's pitch, as Canadian tech outlet The Circuit puts it, is control rather than raw power. The product targets the same cautious customers as Cohere's North workplace AI: governments, banks and other regulated companies. Cohere has not published pricing; BetaKit reports North Code is a separate subscription from North.

The launch is also a bet on Canada's sovereign-AI pitch: The Circuit notes Ottawa committed $1.6 billion to Cohere's latest funding round in exchange for commitments that include keeping its head office in Canada.

## Internal numbers and open source

Cohere says it built with agents every day and tested North Code alongside the tools teams already used: weekly users nearly tripled within a short period, and almost 9 in 10 were still using it four weeks later, with engineers using it more than three times as much as the coding tool they used most before. New hires built coding agents to onboard to new codebases, senior staff set background automations, and non-technical team members coded more, the company says.

North Code builds on open-source projects, including OpenCode and T3 Code, alongside other open-source libraries and Cohere's own open-weight model releases.

## Caveats

The usage and retention figures are Cohere's own and were not independently verified; the company has published no coding-speed or software-quality results, and detection rates for the security review are unpublished. On-premises deployment and the customer-cloud option are planned for 2027, not available today. The Sanglé-Ferrière quotes come from The Circuit's account of his Globe and Mail and BetaKit interviews; neither interview was fetched directly for this article. Pricing is unpublished.

## Sources

- [Cohere blog: Introducing North Code: The sovereign AI coding platform, built for enterprise control](https://cohere.com/blog/introducing-north-code): fetched in full; December 17, 2026 (page JSON-LD datePublished 2026-12-17T14:00:00Z, used as the front-matter date); primary announcement (product scope, agents, security review, cubic, governance, model choice, deployment options, internal usage, open-source basis)
- [The Circuit: Cohere launches North Code, an AI coding platform for banks and governments wary of the cloud](https://thecircuit.ca/posts/2026-12-17-cohere-north-code-ai-coding/): fetched in full; December 17, 2026; The Sanglé-Ferrière quotes (Globe and Mail and BetaKit), the Claude Code and Codex comparison, the separate-subscription note and the Ottawa $1.6 billion round context
- [The Logic: Cohere launches its first AI-powered coding tool](https://thelogic.co/briefing/cohere-launches-its-first-ai-powered-coding-tool/): December 17, 2026; positioning and Cubic background; via the search index, not fetched
- [BetaKit: Cohere breaks into AI coding with new North Code platform](https://betakit.com/cohere-breaks-into-ai-coding-with-new-north-code-platform): December 17, 2026, Madison McLauchlan; separate-subscription report and the BetaKit half of the Sanglé-Ferrière quote; via the search index, not fetched
- [tao.media: Cohere Launches North Code With AI Coding Agents and Company-Wide Controls](https://www.tao.media/cohere-launches-north-code-with-ai-coding-agents-and-company-wide-controls/): December 17, 2026, 8:43 AM; agent and review workflow summary; via the search index, not fetched
- [Unite.AI: Cohere Launches North Code for Governed Enterprise AI Coding](https://www.unite.ai/cohere-launches-north-code-for-governed-enterprise-ai-coding/): December 16-17, 2026; governance-layer and audit-log summary; via the search index, not fetched
- [Zeniteq: Cohere Launches North Code for Enterprise AI Coding](https://www.zeniteq.com/news/cohere-launches-north-code-for-enterprise-ai-coding-8muxc3): December 19, 2026; deployment-option table; via the search index, not fetched
- [Infercline: Cohere launches North Code for firms that cannot send their code to outside AI clouds](https://infercline.com/story/cohere-launches-north-code-for-firms-that-cannot-send-their-code-to-ou-8e2c): December 17, 2026; plain-language summary and the cloud-account timing discrepancy; via the search index, not fetched
- [Superpower Daily: Cohere details North Code, an AI coding platform with company-wide controls](https://superpowerdaily.com/posts/cohere-details-north-code-an-ai-coding-platform-with-company-wide-controls): December 16-17, 2026; automation triggers and retention figures; via the search index, not fetched
- [alphasignal.ai: Cohere Launches North Code to Give Enterprises Full Control Over AI Coding](https://alphasignal.ai/news/cohere-launches-north-code-to-give-enterprises-full-control-over-ai-coding): December 17, 2026; model-routing and retention summary; via the search index, not fetched
- [The Globe and Mail: Cohere launches AI coding platform into crowded market](https://www.theglobeandmail.com/business/technology/article-cohere-launches-ai-coding-platform-into-crowded-market-aimed-at/): linked from The Circuit; paywalled; not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).