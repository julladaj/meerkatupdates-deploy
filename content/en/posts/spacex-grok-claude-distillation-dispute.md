---
title: "The New York Times reports that SpaceX engineers covertly used Anthropic's Claude models to train Grok through distillation for more than a year, that access to Anthropic's models was disabled in November after Anthropic complained and projects involving hundreds of workers were shut down, and that Elon Musk disputes the account, saying he cut Anthropic off himself over a dispute about tainted data"
date: 2026-12-31T07:00:00+07:00
lastmod: 2026-12-31T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["SpaceX", "Tesla", "Anthropic", "Claude", "Grok", "xAI", "Elon Musk", "distillation", "terms of service", "AI training"]
description: "The New York Times reported, citing current and former employees and internal documents, that SpaceX engineers covertly used Anthropic's Claude models to train Grok through distillation for more than a year - a practice prohibited by Anthropic's terms of service - that senior Anthropic executives complained to SpaceX leaders in November, after which access to Anthropic's models was disabled effective immediately, projects involving hundreds of workers training Grok on Anthropic's AI were shut down, and Anthropic obtained the right to audit SpaceX's model use; Elon Musk disputed the report on X, saying he cut Anthropic off himself over a dispute about tainted data and calling the reported use of Anthropic coding examples microscopic next to the roughly 130 trillion tokens Grok trains on."
summary: "The New York Times reported that SpaceX engineers used Anthropic's Claude models to train Grok through distillation for more than a year, citing current and former employees and internal documents; after senior Anthropic executives complained in November, access to Anthropic's models was disabled effective immediately, projects involving hundreds of workers were shut down, and Anthropic obtained the right to audit SpaceX's model use, while Elon Musk disputed the report on X, saying he cut Anthropic off himself over a dispute about tainted data and calling the reported use microscopic next to the roughly 130 trillion tokens Grok trains on. The dispute sits alongside a compute relationship worth up to $120.5 billion through 2029, under which Anthropic rents computing capacity from SpaceX's AI business."
images: ["images/spacex-grok-claude-distillation-dispute-480.webp", "images/spacex-grok-claude-distillation-dispute-800.webp", "images/spacex-grok-claude-distillation-dispute-900.webp"]
image_credit:
  description: "News photo from finance.yahoo.com: original image from the source article page (Reuters photo)"
  credit: "Original image: finance.yahoo.com (photo: Reuters); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with Reuters"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original image; image content unaltered"
  source: "https://finance.yahoo.com/news/spacex-covertly-used-anthropic-ai-165400475.html"
---

The New York Times reported on December 30, 2026, that engineers at Elon Musk's SpaceX covertly used Anthropic's artificial intelligence models to train the company's Grok chatbot, relying on distillation - using one AI model's answers to train another - a widespread practice prohibited by the terms of service at Anthropic and most other companies. Following complaints from senior Anthropic leaders, SpaceX and Tesla staff were told in November that access to Anthropic's models was disabled effective immediately, and projects involving hundreds of workers training Grok on Anthropic's AI were shut down, according to the report. Elon Musk disputed the characterization on X the same day, saying he had cut Anthropic off himself over a dispute about tainted data.

## The report

The Times cited current and former employees and internal documents. Five people familiar with the work said SpaceX engineers and data-labeling workers compared Grok's responses with answers from Anthropic models, and three said Anthropic-generated answers were sometimes fed directly into Grok's training work, according to a detailed account of the report. One coding project aimed to gather 1 million step-by-step examples of Anthropic's AI completing programming tasks, totaling roughly half a trillion tokens; the project stopped after collecting about 100,000 examples, and the full planned collection could have cost millions of dollars at Anthropic's standard prices.

The reported work was not the first clash between the two companies. In January, Tony Wu, a co-founder of SpaceX's AI division, told engineers in an internal memo that Anthropic had cut off access; employees subsequently used personal accounts and, after those were blocked, third-party services including Blackbox AI, the report added. Relations improved in April, when SpaceX agreed to lease computing capacity to Anthropic and many SpaceX engineers regained access to its models. That same month, during his trial against OpenAI, Musk testified that it was standard practice to use other AIs to validate your AI when asked why he had used OpenAI to train xAI, and that his AI company had partly used distillation on OpenAI models to train Grok.

## The November cutoff

In November, senior Anthropic executives complained to SpaceX leaders after learning the extent of the activity, and SpaceX then disabled employees' access to Anthropic's models. An internal message reviewed by the Times said access to Anthropic models was disabled effective immediately and per executive leadership; hundreds of data-labeling workers were told to stop using outside AI models. Reuters reported that projects involving hundreds of workers training Grok on Anthropic's AI were shut down, and that shares of SpaceX fell more than 3% in morning trading on the news.

Tesla employees also lost access to Anthropic's technology around the same time. Tesla's access returned within days, and some SpaceX engineers outside the Grok training work subsequently regained access, while staff working on Grok training remained cut off, according to the report. Some Tesla engineers were spending thousands of dollars a week on Anthropic models, according to an internal dashboard the Times reviewed. Anthropic also obtained the right to audit SpaceX's model use, one person told the newspaper.

## Grok Bot and the product side

The relationship expanded beyond engineers using Claude at work. In October, Musk announced that Grok Bot would route tasks to outside models and APIs, including Claude, when they were better suited to the job; Claude soon became one of Grok Bot's main underlying models, requiring SpaceX to pay Anthropic whenever the assistant used it, according to a detailed account of the report. Less than a month after the announcement, Anthropic executives raised concerns that the arrangement could give SpaceX detailed records of Claude completing tasks, which could then help train SpaceX's own models.

In December, SpaceX tightened access to OpenAI models as well, warning employees that attempts to use either provider would be monitored and could lead to disciplinary action; OpenAI separately agreed to keep its models available in Grok Build, its coding tool, under stricter limits on how responses could be used, reversing an August plan to withdraw its models, according to the report. Anthropic has introduced new research restrictions with Claude Opus 5.6 and Sonnet 5.6, including a classifier in Opus that screens large language model pretraining work, and has separately reported a 90% to 99% reduction in extracted Claude reasoning data after introducing safeguards and account enforcement - figures that cover its defenses overall, not SpaceX specifically.

## Musk's response

Musk disputed the report in a post on X, accusing the Times of trading in half-truths and outright lies. "To be clear, they did not cut us off, I cut them off," he wrote, describing a dispute over what he called tainted data: he argued that using Anthropic, OpenAI or Google tools on SpaceX or Tesla data does not give those companies ownership of it, comparing the use of AI tools to using other software for engineering work, which does not give the software provider ownership of a company's intellectual property.

Musk did not deny that Anthropic coding examples were used, but called the amount microscopic and irrelevant next to the roughly 130 trillion tokens he said are used to train Grok. He said the dispute with Anthropic was resolved rapidly in a common sense way and that he had restored access within a few days - while the Times reported that SpaceX staff working on Grok training remained cut off. Musk also said Tesla had signed a long-term usage agreement with Anthropic last week and called the relationship between the companies very positive.

## The compute relationship

The dispute sits alongside a much larger infrastructure relationship: Anthropic buys computing capacity from SpaceX's AI business, putting the Claude developer on both sides of a commercial relationship with a direct rival. In May, Anthropic said it reached a deal to use the full computing power of SpaceX's Colossus 1 facility in Memphis, Tennessee, which houses more than 220,000 Nvidia processors, to add 300 megawatts of capacity and help meet surging demand for tools such as Claude Code.

Under agreements detailed in Anthropic's IPO filings, it could pay SpaceX up to $120.5 billion through 2029 for Nvidia-powered computing capacity, with monthly payments reaching approximately $3.1 billion once all capacity is delivered; the computing agreements' initial noncancelable periods end in January and March 2027, after which either company can terminate the respective agreement with 90 days' notice, according to the registration statement as reported. SpaceX's AI unit has struggled to match its rivals' adoption and generates most of its revenue by renting out data-center capacity to competitors, including Anthropic and Google.

The Times also disclosed that it has sued OpenAI and SpaceX's AI unit over alleged copyright infringement; OpenAI has denied the claim, while SpaceX has not commented.

## Caveats

The primary source, the New York Times report of December 30, 2026, is paywalled and was not fetched for this article (the page returned HTTP 403); its contents are verified here through Reuters, whose two reports were fetched in full, and a detailed carrier account that was fetched in full. Several details - the one-million-example coding project, the wording of the November memo, the audit right, the Grok Bot arrangement and the December developments around OpenAI access - rest on that carrier's account of the Times report rather than on a fetched primary. Reuters' two reports differ on Anthropic's share movement (one says Anthropic edged lower, the other about 1% higher), so this article cites only the figure both share, the fall of more than 3% in SpaceX shares. Anthropic did not respond to a Reuters request for comment; SpaceX and Tesla did not respond to the Times' requests. Musk's account of the cutoff (he cut Anthropic off over tainted data) differs in framing from the Times' account (SpaceX disabled access after Anthropic complained); both are reported as their respective statements. This article is published on December 31, 2026 (ICT).

## Sources

- [The New York Times: report on SpaceX engineers using Anthropic models to train Grok (December 30, 2026)](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html): the primary source - paywalled, not fetched (HTTP 403); cited via the corroborating carriers below
- [Reuters: "SpaceX covertly used Anthropic AI to train Grok, New York Times reports" (December 30, 2026)](https://finance.yahoo.com/news/spacex-covertly-used-anthropic-ai-165400475.html): fetched in full - the distillation finding, the November cutoff and project shutdowns, the January workarounds, the share movement, the Colossus 1 deal and the $120.5 billion IPO-filing figure
- [Reuters: "Musk says he cut off Anthropic at SpaceX, Tesla over 'tainted data' dispute" (December 30, 2026)](https://d2233.cms.socastsrm.com/2026/12/30/spacex-covertly-used-anthropic-ai-to-train-grok-new-york-times-reports): fetched in full - Musk's X post, the tainted-data argument, the 130-trillion-token comparison, the Tesla agreement and the trial testimony
- [tao.media: "Elon Musk Disputes Report on Grok Training, Says He Cut Off Anthropic Access Himself" (December 30, 2026)](https://www.tao.media/anthropic-cuts-off-spacex-and-tesla-access-after-detecting-illicit-model-distillation): fetched in full - the detailed account of the Times report (the example-count project, the memo wording, the audit right, the Grok Bot arrangement, the December developments, the compute-agreement details)

Corroborating coverage at headline level was also checked at i10x.ai, Notebookcheck, Quartz and The Herald Business (snippet-level; not linked).

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 31, 2026 · Last updated: December 31, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).