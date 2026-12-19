---
title: "Cloudflare Radar's 2026 Year in Review: bots sent about three in five web page requests, and Claude overtook ChatGPT among AI agents"
date: 2026-12-18T11:00:00+07:00
lastmod: 2026-12-18T11:00:00+07:00
images: ["images/cloudflare-radar-2026-year-in-review-480.webp", "images/cloudflare-radar-2026-year-in-review-800.webp", "images/cloudflare-radar-2026-year-in-review-900.webp"]
image_credit:
  description: "News illustration from blog.cloudflare.com: original image from the source article page"
  credit: "Original image: blog.cloudflare.com (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with blog.cloudflare.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://blog.cloudflare.com/radar-2026-year-in-review/"
categories: ["Technology"]
tags: ["Cloudflare", "Cloudflare Radar", "bots", "AI agents", "internet traffic", "post-quantum encryption", "Starlink", "GTA VI"]
description: "Cloudflare published its 2026 Radar Year in Review on December 16, 2026: throughout the year, about 60% of HTML requests across Cloudflare's network came from bots, automated requests grew 94% while human requests grew 27% on sites with steady traffic, and Anthropic's Claude overtook ChatGPT in September to average 50% of AI agent requests in the fourth quarter. The report also tracks the World Cup final, a total solar eclipse, the GTA VI midnight launch and the year's internet outages."
summary: "Search crawlers tripled their share of verified bot traffic to about 19% of verified bot requests by November, with AI training crawlers close behind at about 18%, and Google's share of verified bot traffic fell from 37% in January to 26% in November as Meta and Anthropic sent more. Elsewhere, Starlink became a top-five provider in 114 countries, three in four outages came from power grid failures, war or government orders, and 73% of human HTTPS connections to Cloudflare are now protected by post-quantum encryption."
---

Cloudflare has published its annual Radar Year in Review for 2026, and the headline finding is that the internet is now mostly bots. Throughout the year, about 60% of requests for HTML content, the pages websites serve to browsers, across Cloudflare's network came from bots, according to the blog post "A year in milliseconds: 2026 Radar Year in Review", published on December 16, 2026, with the full interactive report at radar.cloudflare.com.

## Bots are the majority now

The shift does not mean people are using the internet less. On a fixed set of websites with steady traffic, human requests for all content types grew 27% over the year while automated requests grew 94%, so bots became the majority because their ranks grew faster, not because people went away, in the report's words. The report page puts the bot share precisely: 59.8% of HTML requests in the seven days to December 10, 2026.

Looking only at verified bots, crawlers and agents that identify themselves, Google still sends the most traffic, but its share fell from 37% in January to 26% in November as request volume rose from operators such as Meta and Anthropic. Grouping crawlers by purpose, search crawlers tripled their share of verified bot traffic over the year and made up about 19% of verified bot requests by November, with AI training crawlers close behind at about 18%. AI training crawlers began out-crawling Googlebot in February, and in 2026 crawling for AI training became a close rival to search crawling, which for decades was the main way automated traffic and the open web fed each other.

The clearest AI-agent result is a change of leadership. Within requests from AI agents that act on behalf of people, Anthropic's Claude overtook ChatGPT in September and ended the year averaging 50% of AI agent requests in the fourth quarter; the report page gives the quarterly figures as 50.2% for Claude against 21.5% for ChatGPT.

## The year measured in traffic

The report also reads the year's big moments off network data. During the July 19 FIFA World Cup final between Spain and Argentina, 4% of the world's human traffic moved above ordinary-day levels across the tournament's 48 participating countries, more than three times any other event, and in 44 of those 48 countries traffic rose at halftime. The U.S. midterm elections on November 4 drove the year's biggest surge in news reading, with traffic to news sites rising 95% above normal, and the Iran war accounted for six of the ten biggest news moments.

On August 12, a total solar eclipse crossing Iceland, Spain and Portugal made internet traffic drop by as much as 47% in Iceland, 36% in Spain and 29% in Portugal as people looked up. Thailand appears in the elections data too: news lookups through Cloudflare's 1.1.1.1 resolver jumped 1,653% as people awaited the results of the February 8 parliamentary election, the largest election attention spike the report measured.

Gamers got their own section. When Grand Theft Auto VI unlocked on November 19, Cloudflare tracked the launch moving west across the planet one time zone at a time: in 13 of 24 time zones, lookups to Rockstar's online services peaked in the local midnight hour, climbing in the U.S. from 5.1 times a typical hour to 9.3 times at midnight Eastern time, with Australia's spike the largest of any big time zone at 11.2 times.

## Connections, outages and security

Starlink, SpaceX's satellite internet service, is now one of the five largest internet providers in 114 countries and territories, up from 84 at the start of the year, and the largest in 14, growing fastest where local wired networks are slowest. Of the year's 137 tracked outages, 102 resulted from power grid failures, war or government-directed shutdowns rather than from the networks themselves: grid and power-plant failures caused 30 outages across 23 countries, 24 of them nationwide, and government-ordered shutdowns accounted for 40, including the 110 days Iranians spent offline across two shutdown periods.

On security, seven in 10 IPv4 routes are now covered by a Route Origin Authorization, a signed record that says which networks may announce an address block, up from under six in 10 at the start of the year, and deployments of the newer ASPA standard grew roughly 50-fold, from under 100 to about 4,500, between October 2025 and October 2026. Post-quantum encryption, which protects connections against future quantum computers, now covers 73% of human HTTPS connections to Cloudflare, up from about 60% at the start of the year, and Cloudflare moved its goal of being fully post-quantum, including authentication, forward from 2029 to 2027.

## What developers chose

Behind the scenes, requests to Cloudflare's AI Gateway, a service developers use to route and monitor calls to AI models, show OpenAI providing the most popular models with 41% of requests, followed by Google at 29%. By single model, GPT-4o mini led the year at 7.0%, with Gemini 2.5 Flash-Lite and GPT-6 Luna close behind at 6.7% each, and three models, jev, gpt-6-luna and deepseek-v4-flash, each reached one million requests through the gateway within two days of launch.

## Caveats

Cloudflare sees traffic on its own customers' sites, not the whole internet, so its shares describe its network rather than the global web. The bot share counts HTML requests, while the growth figures use all content types on a fixed set of steady-traffic sites, and bot classification is Cloudflare's own. The report itself notes that a 50% agent share says nothing about total request volume, and that traffic share is not market share.

## Sources

- [Cloudflare Blog: A year in milliseconds: 2026 Radar Year in Review (December 16, 2026)](https://blog.cloudflare.com/radar-2026-year-in-review/): the primary source, fetched in full, including the year-at-a-glance list, the bots and AI agents section, the World Cup, elections, eclipse and GTA VI sections, the Starlink and outage sections and the routing and post-quantum security sections
- [Cloudflare Radar: 2026 Year in Review report](https://radar.cloudflare.com/year-in-review/2026): the full interactive report with per-section figures and methodology; key numbers (59.8% bot share, 18.5% search and 17.5% training crawler shares, 50.2% vs 21.5% agent shares, quarterly operator shares) verified via the search index
- [Cloudflare press release: Cloudflare Publishes Top Internet Trends for 2026 (December 16, 2026)](https://www.cloudflare.com/press/press-releases/2026/cloudflare-publishes-top-internet-trends-for-2026/): the company's own announcement, citing the 94% automated-traffic growth and the three-in-five bot share; verified via the search index
- [i10X: Cloudflare Radar 2026: Bots 60%, Claude Leads AI Agents (December 16, 2026)](https://i10x.ai/news/cloudflare-radar-2026-bots-60-percent-web-requests-claude-ai-agents): notes the caveats that Cloudflare sees only its own customers' sites and gives no absolute agent request counts; verified via the search index
- [The 64th: Cloudflare Radar 2026: Bots and AI Agents (December 18, 2026)](https://the64th.com/cloudflare-radar-2026-ai-agents/): notes the 60% figure is about HTML requests Cloudflare saw, not a claim about any individual's clicks; verified via the search index
- [mlllm.io: Cloudflare: Bots Account for 60% of Traffic, Claude Surpasses ChatGPT (December 16, 2026)](https://mlllm.io/news/4094-cloudflare-bots-account-for-60-of-traffic-claude-surpasses-chatgpt/): notes the report tracks traffic volumes, not model quality; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).