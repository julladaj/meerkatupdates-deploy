---
title: "Google has removed a Google Cloud blog post that said AI search engines mean far fewer people click through to see the source, and apologized for an editorial lapse, saying the post was written for a specific AI agent crawling use case but was framed too broadly and did not reflect Google Search's official guidance"
date: 2026-12-22T03:14:47+07:00
lastmod: 2026-12-22T03:14:47+07:00
draft: false
categories: ["AI"]
tags: ["Google", "Google Cloud", "Cloud CDN", "AI search", "AI Overviews", "AI Mode", "web traffic", "publishers", "SEO", "llms.txt", "Penske Media", "Search Engine Roundtable", "TechCrunch"]
description: "Google removed a Google Cloud blog post published on December 15, 2026 that said AI answer engines ingest page content directly and that far fewer people click through to see the source, and a Google spokesperson told TechCrunch the post was framed too broadly and did not reflect Google Search's guidance; the deleted post was a marketing pitch for serving pre-rendered Markdown to AI crawlers from the edge, and it put Google's Cloud division on record with a click-decline premise its Search side has publicly disputed."
summary: "Google deleted a Google Cloud blog post, 'Is your website AI-crawler ready? How to optimize content so bots can read it,' published December 15, 2026 by Vinod Muralidhar, group product manager for Cloud CDN, and Mike Hansen, enterprise customer engineer, after Search Engine Roundtable reported it on December 20, and a Google spokesperson told TechCrunch the post was written by the Cloud Networking team for customers focused on specific AI agent crawling use cases but was framed too broadly and did not reflect Google Search's guidance, saying 'we're sorry for the editorial lapse.' The archived post said the twenty-five-year contract between websites and crawlers is breaking because AI answer engines ingest page content directly, summarize it and hand the user one answer, so far fewer people click through to see the source, and it pitched Google Cloud Load Balancing, Service Extensions, Cloud CDN and Cloud Storage for serving pre-rendered Markdown versions of pages to identified AI crawlers from the edge, with an llms.txt index and an open-source Terraform module called the AI Content Optimizer. The post also noted that Google-Extended is a robots.txt control token rather than a separate crawler, that Google AI features including AI Overviews draw on the same Googlebot crawl, and that there is no public evidence yet that a Markdown version changes how often AI answers cite a page. The episode highlights a disconnect: Google's Search side has dismissed research showing AI answers hurt traffic, disputing Pew Research Center's methodology in July 2025 and having its head of Search call organic click volume relatively stable year-over-year in August 2025, while Google admitted in its third-quarter earnings call in October 2026 that Search ad revenue growth was slowing; meanwhile the Cloud division marketed a product built on the premise that the decline in clicks is real. Publisher Penske Media Corporation sued Google in September 2025 arguing it could not keep its content out of AI Overviews without leaving Search, a case built on the idea that exchanging access for traffic was the fundamental bargain of the open web; Judge Amit Mehta dismissed the case on September 30, 2026, ruling that no crawl-for-traffic contract exists, and Penske is appealing."
images: ["images/google-editorial-lapse-ai-search-clicks-480.webp", "images/google-editorial-lapse-ai-search-clicks-800.webp", "images/google-editorial-lapse-ai-search-clicks-900.webp"]
image_credit:
  description: "News illustration from techcrunch.com: original image from the source article page"
  credit: "Original image: techcrunch.com; modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with techcrunch.com"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/"
---

Google has removed a Google Cloud blog post published on December 15, 2026 that said AI search engines mean far fewer people click through to see the source, and apologized for what it called an editorial lapse. A Google spokesperson told TechCrunch the post "was written by our Cloud Networking team for customers focused on specific AI agent crawling use cases, but it was framed too broadly and didn't reflect Google Search's guidance," adding: "We removed the post to avoid confusion, and we're sorry for the editorial lapse."

## What the post said

The post, titled "Is your website AI-crawler ready? How to optimize content so bots can read it," was written by Vinod Muralidhar, group product manager for Cloud CDN, and Mike Hansen, enterprise customer engineer. It opened by describing the arrangement between websites and crawlers as a twenty-five-year contract: "a bot indexes your HTML, ranks it against competitors, and hands a human ten blue links to click. That was SEO." Then: "That contract is breaking. AI answer engines, the LLM-powered assistants and search experiences now mediating a growing share of how people find information, don't crawl to build an index of links. They ingest page content directly, summarize it, and hand the user one answer. Far fewer people click through to see the source. If those crawlers can't parse your page, your product or your content doesn't make it into the response. There's no ranking penalty to notice. You're just absent."

The post was largely a marketing pitch. It listed three failure modes for site owners (JavaScript single-page apps that render empty for crawlers, no control over what AI fetchers extract, and bot traffic that costs money to serve), then proposed publishing a pre-rendered Markdown version of each page, an llms.txt index at the domain root, and a generate-identify-deliver pattern using Google Cloud Load Balancing, Service Extensions, Cloud CDN and Cloud Storage to serve that Markdown to identified AI crawlers from the edge. As a size example it compared a template-heavy product page of about 150 KB as HTML with roughly 2 KB as clean Markdown, and it pointed to an open-source Terraform module, the AI Content Optimizer, that implements the pattern.

The post also carried caveats of its own: Google-Extended is a robots.txt control token rather than a separate crawler, Google's AI features including AI Overviews draw on the same Googlebot crawl, and "there's no public evidence yet that a Markdown version changes how often AI answers cite a page," with the case for the pattern resting on controlling how content is represented and on bot-traffic costs rather than on citations.

## How it was found, and taken down

Search Engine Roundtable was the first to report the post, on December 20, 2026, publishing a highlighted screenshot "in case Google pulls it down" and noting that the post "outright says that 'Far fewer people click through to see the source' with AI search features and AI search engines" and that Google "wrote that the 'contract is breaking' with Google and websites." Google then removed the post; an archived copy captured on December 21, 2026 preserves it, and Search Engine Roundtable updated its report with the takedown and with Google's statement to TechCrunch.

## Google's response, and the disconnect

The spokesperson's statement drew a line between the two halves of the company. On the Search side, Google has spent over a year disputing research that AI answers are hurting web traffic: in July 2025 it disputed the methodology of a Pew Research Center study that found users were less likely to click links when searches included AI Overviews, and in August 2025 Google's vice president and head of Search, Liz Reid, said total organic click volume from Google Search to websites had been "relatively stable year-over-year." Google has also pointed out that clicks coming from AI features are of higher value.

On the other hand, in its third-quarter earnings call in October 2026 Google admitted its Search ad revenue growth was slowing, raising the possibility that AI answers are also leading to fewer clicks on traditional search ads, and said it would scale ads in AI Overviews and AI Mode to more users and queries and bring those ads to international markets. TechCrunch read the deleted post as highlighting that disconnect: the Search side downplaying the extent to which AI answers hurt traffic, while the Cloud division marketed a product built on the premise that the decline in clicks is real, saying "the contract between websites and crawlers was simple" and that it's now "breaking."

## The court case context

The post's choice of words landed in the middle of an existing legal fight. Publisher Penske Media Corporation sued Google in September 2025, alleging that Google used its monopoly power to force publishers to accept AI use of their content and saying it couldn't keep its content out of AI Overviews without leaving Google Search entirely; Penske's case was built on the idea that exchanging access for traffic was the "fundamental bargain" of the open web. Judge Amit Mehta dismissed the case on September 30, 2026, ruling that no crawl-for-traffic contract exists, and Penske is appealing the decision. TechCrunch noted that, given the ruling, the Google Cloud blog's choice of words about a "contract" that's "breaking" is a bad look for the tech giant.

## Caveats

- The post is no longer on Google's site. Its text, its authors and its December 15, 2026 date come from the Wayback Machine snapshot of December 21, 2026 and from Search Engine Roundtable's reporting, both fetched in full for this article; the archived copy is the only full text located.
- The statement is a Google spokesperson's comment to TechCrunch, relayed by Search Engine Roundtable; no statement on Google's own channels was located for this article.
- The post was a marketing pitch for Google Cloud services. The click-decline line was the setup for that pitch, not a research finding published by Google, and the post itself states there is no public evidence yet that a Markdown version changes how often AI answers cite a page.
- The front-matter date follows the carrier report's publication timestamp (TechCrunch, December 21, 2026, 20:14 UTC / December 22, 03:14 in Bangkok). The deleted post carries the December 15, 2026 date and Search Engine Roundtable first reported it on December 20, 2026.
- The Penske dismissal details are as reported by TechCrunch, with links to the court record and to Reuters; the ruling itself was not fetched directly for this article.

## Sources

- [TechCrunch: "Google blames 'editorial lapse' for deleted blog post on AI search and traffic declines"](https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/): Sarah Perez, TechCrunch, December 21, 2026 (20:14 UTC per the feed); fetched in full; the carrier report and the source of the Google spokesperson statement
- [Google Cloud blog (removed): "Is your website AI-crawler ready? How to optimize content so bots can read it"](https://web.archive.org/web/20261221010113/https://cloud.google.com/blog/products/networking/make-your-website-ai-crawler-ready-with-cloud-cdn): Vinod Muralidhar and Mike Hansen, Google Cloud, December 15, 2026; the removed post, fetched in full via the Wayback Machine snapshot of December 21, 2026
- [Search Engine Roundtable: "Google Confirms: Far Fewer People Click Through To See The Source"](https://www.seroundtable.com/google-far-fewer-people-click-through-to-see-the-source-42804.html): Barry Schwartz, Search Engine Roundtable, December 20, 2026; fetched in full; the first report of the post, with the screenshot, the takedown update and the relay of Google's statement

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).