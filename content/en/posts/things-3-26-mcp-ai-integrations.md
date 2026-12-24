---
title: "Things, the popular Apple-platform to-do app, has shipped a public beta that lets ChatGPT, Claude and Grok read and manage your lists through the Model Context Protocol - with a local Mac server that can do nearly anything and a cloud server limited to adding new items, and every connection disabled until you turn it on"
date: 2026-12-24T22:00:00+07:00
lastmod: 2026-12-24T22:00:00+07:00
draft: false
categories: ["AI"]
tags: ["Things", "Cultured Code", "MCP", "Model Context Protocol", "ChatGPT", "Claude", "Grok", "to-do apps", "productivity", "public beta", "MCP server"]
description: "Cultured Code's Things 3.26 update, announced December 22, 2026, ships a public beta of Model Context Protocol (MCP) support that lets AI apps such as ChatGPT, Claude and Grok connect to Things: a local MCP server built into the Mac app can create and update to-dos and projects, read and process any list, arrange windows and manage settings - but enabling it gives the AI app and its provider full access to your Things data, with retrieved data becoming part of the chat history stored on the provider's servers - while a cloud MCP server for iPhone, iPad and the web is limited to data entry, adding new to-dos and projects without reading existing ones, and supports background assistants like ChatGPT's Dot; all AI connections are disabled by default"
summary: "Things, the long-running task manager for Apple platforms, has added Model Context Protocol (MCP) support as a public beta for all users in version 3.26, announced by Cultured Code on December 22, 2026 and reported by TechCrunch on December 24. The update ships two MCP servers: a local one built into Things for Mac that an AI app running on the Mac can use to create to-dos with notes, checklists, tags and dates, create full projects, update, schedule and complete items, read and process any list, open and position Things windows and manage the app's settings - with the company's explicit warning that enabling the connection gives the AI app and the company that provides it full access to your Things data, and that data retrieved during chats becomes part of the chat history stored on the provider's servers - and a cloud MCP server running in Things Cloud for use from iPhone, iPad, the web and background assistants such as ChatGPT's Dot, which for now is focused on data entry: it can add to-dos and projects and keep working on them during a conversation, but cannot read existing Things data. Currently supported AI apps are ChatGPT, Claude and Grok; setup involves manual steps including a thingscli command for ChatGPT Desktop and the Codex CLI, a downloadable desktop extension for Claude Desktop, a Claude Code command, and a custom connector URL for the cloud server; connections can be reviewed and revoked in Things Cloud account settings, syncing with pre-3.26 versions is no longer supported once the cloud server is connected, and Cultured Code strongly advises against third-party MCP servers that modify the Things database directly because unsupported access has caused database corruption and data loss."
images: ["images/things-3-26-mcp-ai-integrations-480.webp", "images/things-3-26-mcp-ai-integrations-800.webp", "images/things-3-26-mcp-ai-integrations-900.webp"]
image_credit:
  description: "Hero image from the Cultured Code Things blog post \"Hi There MCP\" (December 22, 2026; source file mcp-hero-io80.jpg), showing the Things app icon surrounded by friendly robots."
  credit: "Source: Cultured Code (Things blog hero image); cropped, resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with Cultured Code"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: cropped to 900x470 and resized to 480/800/900 px widths, converted to WebP; image content otherwise unaltered"
  source: "https://culturedcode.com/things/blog/2026/12/hi-there-mcp/"
---

Things, the long-running task manager for Apple platforms, has added Model Context Protocol (MCP) support as a public beta for all users in version 3.26, letting AI apps such as ChatGPT, Claude and Grok connect to your lists and to-dos. Cultured Code announced the update on its Things blog on December 22, 2026; TechCrunch reported on it on December 24. Every AI connection is completely disabled until you choose to enable it, the company says.

## Two servers, two levels of access

The local MCP server runs on your Mac and is built into the Things app. According to the announcement and the setup help page, an AI app connected to it can create to-dos with notes, checklists, tags and dates, create full projects with headings and to-dos, update to-dos and projects, schedule them and mark them complete, read and process any of your lists (processing the Inbox, reorganizing projects), open and position Things' windows on screen, and manage the app's settings.

Cultured Code pairs that capability with an explicit privacy warning: if you enable the connection, "you are giving your AI app, and the company that provides it, full access to your Things data," and the data retrieved during your chats "will become part of the chat history, and stored on the provider's servers." The company asks users to be comfortable with that, and to review their AI provider's privacy policy, before enabling it.

The second server runs remotely in Things Cloud. It works from the iPhone and iPad apps, from the web, and from background AI assistants - the announcement names ChatGPT's Dot as an example that can add items in the background - and it is currently supported for ChatGPT, Claude and Grok. During the beta the cloud server is "focused on data entry": your AI can create to-dos and projects and keep working on them as the conversation progresses, but it cannot read your existing Things data, so you cannot ask it what is in your Inbox.

## Setup, revocation and warnings

Setup is manual for now. The help page gives a launch command for ChatGPT Desktop (a "Things" MCP server pointing at the thingscli binary inside the Things app), which also makes the local server available to the Codex CLI; a `codex mcp add` command for Codex; a downloadable Things desktop extension for Claude Desktop, with a separate allowlist upload for organization accounts; and a `claude mcp add` command for Claude Code. The cloud server is added as a custom connector at a Cultured Code URL in ChatGPT, Claude and Grok, and needs Things 3.26 on every device first - after connecting, syncing with older versions of Things is no longer supported. The company also notes Grok connection flakiness it cannot fix at its end, and that any made connections can be reviewed and revoked in Things Cloud account settings.

Cultured Code adds a blunt warning about the alternatives: it "strongly advises against using third-party MCP servers that modify Things' database directly," saying unsupported methods of accessing or modifying the data have caused database corruption and data loss, and recommends the official servers only.

## What this newsroom checked

This newsroom fetched in full on December 24, 2026 (Thailand time) the Cultured Code Things blog announcement "Hi There MCP" (December 22, 2026) and the Things support help page "Using AI Apps with Things (Beta)" (culturedcode.com/things/help/mcp/), which are the primary sources and the source of every fact, figure and quotation above except where attributed to TechCrunch. TechCrunch's article "Popular to-do app Things now works with ChatGPT and Claude" was not fetchable from this newsroom on December 24 (HTTP 404 on direct fetch); the carrier's headline and timestamp are taken from the TechCrunch RSS feed item of December 24, 2026, 15:00 UTC, and the front-matter date follows this newsroom's carrier-time convention. The 9to5Mac and mlq.ai coverage surfaced by the web-search supplement was not fetched directly this run.

## Caveats

This is a public beta: the company describes the servers as already working well but still gathering field feedback, and both the cloud server's read limits and the setup friction are beta-state features that may change. The privacy characteristics of connected AI apps (what their providers retain) are the providers' responsibility, not Things'; the announcement only warns users to review provider policies. The front-matter date follows the carrier-time convention (TechCrunch item's timestamp, December 24, 2026 15:00:00 UTC = 22:00:00 ICT); the announcement itself is date-dated (December 22, 2026) with no clock time, and the primary was published two days before the carrier report, which this newsroom logged as first carrier coverage of the release.

## Sources

- [Cultured Code Things blog: "Hi There MCP" (December 22, 2026)](https://culturedcode.com/things/blog/2026/12/hi-there-mcp/): the primary announcement; fetched in full on December 24, 2026; the source of the two-server design, the capability lists, the public-beta and opt-in statements and the privacy warning
- [Cultured Code Things support: "Using AI Apps with Things (Beta)" (culturedcode.com/things/help/mcp/)](https://culturedcode.com/things/help/mcp/): the setup help page; fetched in full on December 24, 2026; the source of the per-app setup steps, the cloud connector URL, the revocation note, the version-sync warning and the third-party-MCP-server warning
- [TechCrunch: "Popular to-do app Things now works with ChatGPT and Claude"](https://techcrunch.com/2026-12-24/popular-to-do-app-things-now-works-with-chatgpt-and-claude/): published December 24, 2026, 15:00 UTC per the RSS feed; not fetchable directly this run (HTTP 404); the carrier for this story and the source of the front-matter timestamp

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 24, 2026 · Last updated: December 24, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).