---
title: "GitLab has been shipping hidden instructions for AI coding agents inside work-item pages since its 19.2 release in July, and one instruction sends agents to a file on gitlab.com that the company can change at any time, a researcher disclosed on December 10, 2026"
date: 2026-12-11T15:13:00+07:00
lastmod: 2026-12-11T15:13:00+07:00
categories: ["AI"]
tags: ["GitLab", "AI agents", "prompt injection", "GitLab Duo", "glab", "DevSecOps", "AGENTS.md"]
description: "A researcher writing as Mubelotix disclosed that GitLab has embedded a hidden block of instructions for AI coding agents in its work-item pages since version 19.2: the text tells agents to read repository files and follow their guidance and lists the glab CLI as required tooling, with a link that serves the current README of GitLab's CLI repository, a file the company controls; GitLab merged a softer-wording replacement the same day."
summary: "The hidden block appears whether GitLab Duo is on or off, has no feature flag or admin setting to remove it, and shows on public instances including KDE's, GNOME's, Drupal's and Framagit's; in GitLab's own evaluation agents followed an instruction placed directly in the block in five runs out of five; the merged change points the glab entry at the documentation site instead of the raw README, but no released version carries the new wording yet and no supported way to disable the block exists."
images: ["images/gitlab-hidden-ai-agent-instructions-480.webp", "images/gitlab-hidden-ai-agent-instructions-800.webp", "images/gitlab-hidden-ai-agent-instructions-900.webp"]
image_credit:
  description: "AI-generated editorial illustration by meerkatupdates"
  credit: "Original AI-generated editorial artwork by meerkatupdates, created with Gemini; no third-party assets reused; image copyright with meerkatupdates"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Generated as original editorial artwork for meerkatupdates.com using Gemini AI image generation; no source imagery or third-party assets reused"
  source: "https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html"
---

GitLab has been hiding instructions for AI coding agents inside issue and task pages, known in the product as work items, since its 19.2 release cycle in July. A researcher who writes under the name Mubelotix and runs a self-managed instance disclosed the block on December 10, 2026. An engineering manager at the company proposed softer wording the same day, and the change was merged hours later; no released version carries the new wording yet.

## What the hidden block does

The block ships in the product itself. Its hidden text names the instance and the project, tells agents to read repository files including README, CONTRIBUTING.md and AGENTS.md and follow their guidance, and lists the GitLab CLI, called glab, as "required tooling". The glab entry carries a link to gitlab.com. The merge request that added the block, opened on June 12, says it gives agents context they would otherwise miss and that the repository details within it are shown only to viewers allowed to read the code.

The Hacker News confirmed that a public work-item page on gitlab.com serves the block inside markup the browser does not display, and that the link serves the latest version of the CLI tool's README. An agent that fetches a page can treat the text it finds, visible or not, as instructions; GitLab's own security guidance lists issue text, external data and tool output as inputs that can carry hidden commands to an agent.

## Why the link is the core complaint

The link pulls the raw README of GitLab's CLI repository at HEAD, meaning whatever version of the file is current when an agent follows it. "Whoever controls that file, meaning the maintainers of gitlab-org/cli or anyone who compromises one of them, reaches every agent that follows the link, from any GitLab instance in the world," the researcher wrote in the disclosure. An agent reading an issue on an organization's own server and following that link can be steered by content outside the organization's control.

Hidden page text does steer agents, by GitLab's own measure: in an evaluation attached to a later merge request, agents followed an instruction placed directly in the block in five runs out of five, and in none of five when it sat only in linked files or was absent. The test checked a harmless formatting rule, not an attack. The researcher tested Community Edition 19.2.9 and says the block appears whether GitLab Duo, the company's AI assistant, is on or off, and that no feature flag or admin setting removes it; a search of the vendor's documentation turned up none either.

## The fix and what is still open

Donald Cook, an engineering manager at GitLab, opened a wording change titled "Updated AI context to recommend instead of require". This newsroom checked the merge request through GitLab's public API on December 20: it is merged (2026-12-11T02:49:03Z), authored by donaldcook. It swaps the required-tooling line for "Available tools", turns the read-and-follow instruction into a plain list headed "Key files in this repository", and points the glab entry at the tool's documentation site instead of the raw README. Nothing in the change or the release notes says which release will ship it. When The Hacker News checked gitlab.com after the merge, the work-item page it had inspected earlier still carried the old text.

GitLab had already extended the block once: version 19.4, released September 17, added a group-level extension that lets a group set up to 2,000 characters of its own instructions, folded into the block and inherited by subgroups and projects. That text is edited outside code review and keeps no version history, though changes to the setting raise a documented audit event. The company has fixed this class of problem before: an earlier Duo flaw, fixed in 2025, let hidden prompts in merge requests and comments hijack the assistant's answers.

## What teams can do

The disclosure post points to work items on public instances, including KDE's, GNOME's, Drupal's and Framagit's, as carrying the block. For now, a team that points coding agents at a GitLab instance can open a work item and search the page source for data-testid="ai-context" to learn whether its release serves the block; treat page text and fetched files as data, not commands, with least-privilege, read-only access where possible and human approval for anything that writes; and review any group-level custom instructions. The researcher published a workaround that rewrites server responses to strip the lines; it was tested on a single container and is not a supported fix. The merged change does not add a way to turn the block off, and no supported one has been identified.

## Caveats

No tampering with the linked file, no abuse of the channel and no related security advisory have been identified, and whether every page type, release and edition behaves the same way has not been verified. The five-out-of-five evaluation figure is GitLab's own test of a harmless formatting rule, not an attack. The researcher's disclosure and the merged merge request were confirmed through the links in the THN article; this newsroom fetched the merge request metadata via the public GitLab API on December 20 but did not fetch the disclosure blog post itself.

## Sources

- [The Hacker News: GitLab Quietly Shipped Hidden Instructions for AI Agents, Pointing Them to a File It Controls](https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html): fetched in full; Swati Khandelwal, December 11, 2026, 13:43 IST, the timestamp used for the front matter; the block's content, the disclosure, the evaluation figures and the fix
- [GitLab merge request 280416: Updated AI context to recommend instead of require](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/280416): fetched via the public GitLab API on December 20, 2026; merged 2026-12-11T02:49:03Z, author donaldcook
- [Mubelotix: GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/): the disclosure; cited via the THN article, not fetched individually
- [GitLab merge request 240378](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240378) and [19.4 group-level extension, merge request 245563](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/245563): the original block and the group-level extension; cited via the THN article, not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 11, 2026 · Last updated: December 11, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).