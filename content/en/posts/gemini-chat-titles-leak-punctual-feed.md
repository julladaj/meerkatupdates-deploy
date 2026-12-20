---
title: "Security researcher Paul Koeck says Google's Gemini app leaked the auto-generated chat titles of other users, together with stable pseudonymous user IDs, to anyone who subscribed to its Punctual notification feed - including browsers with no Google account signed in - a flaw he reported on September 7, 2026, that Google fixed on November 19 and rewarded with $31,337, as detailed in his December 19 write-up that reached the Hacker News front page on December 20 with 226 points"
date: 2026-12-19T07:00:00+07:00
lastmod: 2026-12-19T07:00:00+07:00
draft: false
categories: ["AI"]
tags: ["Paul Koeck", "Google", "Gemini", "Punctual", "IDOR", "chat titles", "bug bounty", "data leak", "privacy", "Hacker News", "AI security", "Vienna"]
description: "A security researcher based in Vienna, Paul Koeck, has published a detailed write-up showing that Google's Gemini AI chat app exposed the titles of other users' chats, along with stable pseudonymous identifiers, through its Punctual task-update notification feed: by removing the account filter from a subscription request, Koeck says he received updates for chats that were not his, and the same feed worked with no cookies and no OAuth token while signed out; the events carried the auto-generated chat titles while tasks were still running, chat and turn IDs and timestamps, but not full prompts or replies; Google accepted his report on September 10, 2026, marked it fixed on November 19, and confirmed a $31,337 reward on December 3; Koeck's December 19 write-up reached 226 points on Hacker News on December 20"
summary: "Security researcher Paul Koeck says he obtained a live feed of everyone's Gemini chat titles: while testing Google's AI chat app for insecure direct object references, or IDOR, he found that Gemini's Punctual notification service streamed task updates to any client that subscribed, without checking who was asking. Removing the user-ID filter from his watch request opened the feed to chats that were not his, and repeating the test signed out - no cookies, no OAuth token - returned the same feed, Koeck writes. Each event carried the chat title Gemini had generated from the user's prompt, often while the task was still marked in progress, along with chat and turn IDs, timestamps and a stable pseudonymous identifier that let an observer group several chats under the same user; the events did not contain full prompts or Gemini's replies, and Koeck says he only counted incoming events with a script without reading anyone's titles or opening their chats. The access check existed but missed this feed: private objects were rejected for signed-out clients, yet Gemini's per-user notifications carried the owner 'is_public', so the user ID in the event path selected events without making them private. Google accepted Koeck's report on September 10, 2026, marked the issue fixed on November 19 after 70 days, and his November 28 re-test showed the watch still accepted but with no conversation events arriving; his write-up adds that a proper regression test needs the chat owner's browser too, because from a signed-out browser a still-broken feed and a correctly silent one look identical. Google's Vulnerability Reward Program confirmed a $31,337 reward on December 3. The write-up, published December 19, reached the Hacker News front page on December 20 with 226 points at the time of this report, and was picked up by AI.info, Pivot News and other outlets, though Google has not commented publicly."
images: ["images/gemini-chat-titles-leak-punctual-feed-480.webp", "images/gemini-chat-titles-leak-punctual-feed-800.webp", "images/gemini-chat-titles-leak-punctual-feed-900.webp"]
image_credit:
  description: "News illustration from paul.koeck.dev: original image from the source article page"
  credit: "Original image: paul.koeck.dev (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with paul.koeck.dev"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://paul.koeck.dev/writeups/gemini-chat-titles"
---

A security researcher in Vienna says he obtained a live feed of everyone's Gemini chat titles: Google's AI chat app streamed the titles of other users' chats, along with stable pseudonymous user IDs, to any client that subscribed to its Punctual notification feed, including browsers with no Google account signed in. Paul Koeck reported the flaw to Google on September 7, 2026; the company accepted it three days later, marked it fixed on November 19 and confirmed a $31,337 reward on December 3, according to his write-up published December 19, which reached the front of Hacker News on December 20 with 226 points at the time of this report.

## How the leak worked

Koeck, a security researcher and developer, was running standard IDOR checks - tests for insecure direct object references, where a system hands over data because it trusts an identifier without checking who is asking - on gemini.google.com. Some things users ask Gemini to do take a while, and Google has a service called Punctual that streams updates back to the browser when a task finishes; the browser registers a subscription, which Google calls a watch, describing the updates it wants.

Every change on the feed has an object path, a list of typed values, and a watch can match only the beginning of that path. Koeck noticed that his own user ID appeared in the part of the path his browser was asking for, and wondered whether he saw only his own updates because those were the only ones he was allowed to see, or just the only ones his browser had asked for.

He left out the filter for his account. "The watch opened just fine. Then updates started coming in for chats that weren't mine," he writes. He tried the same thing signed out, with no cookies and no OAuth token: same feed. His proof of concept used four HTTP requests - opening a session, opening a WebChannel, registering the watch and reading the stream - and the session token and channel ID returned along the way established only that he was the same client across requests, while he was still signed out.

## What the feed carried

The events did not contain full prompts or Gemini's replies, and Koeck says the feed did not let him pull up anyone's entire chat history. But the chat title Gemini generated from a user's prompt arrived in the event path, often while the task was still marked in progress, and the first value in the path was a stable pseudonymous identifier that did not change across a user's chats - enough, Koeck writes, to associate several chats with the same person. The events also carried chat and turn IDs, a version, flags for direct delivery and replay, and timestamps for when the database committed the write and when a tailer picked it up.

Koeck used a script to count incoming events rather than reading them, and says he did not read through anyone else's titles or open their chats.

## The access check that missed this feed

Punctual does have an ownership model: when Koeck asked for private objects while signed out, the requests were rejected with an unauthenticated error and no stream came back. A topic with a typo in it and a made-up user ID were both accepted but returned nothing. The affected Gemini feed, however, was accepted and returned chat titles and IDs across accounts, because Gemini's per-user notifications had their owner set to "is_public". The user ID inside the event path selected which events a watch received; it did not make the events private.

## The fix, and a caveat Koeck raises

Google marked the issue as fixed on November 19, 70 days after it filed the bug. On November 28 Koeck ran his original test again, still signed out: Punctual still accepted the watch, but no conversation events came through, and the other Gemini topics he had reported stayed quiet. He does not know what Google changed internally, and his write-up raises a testing caveat: from a signed-out browser, a feed that is still leaking to everyone and one that is correctly silent look identical, because neither shows events to the person testing - a proper regression test needs one more browser open, the chat owner's.

## The disclosure timeline

Koeck reported the leak on September 7, 2026; Google accepted the report and filed a bug with the product team on September 10, three days later; the issue was marked fixed on November 19, 70 days later; Koeck confirmed the fix with his original test on November 28; Google's Vulnerability Reward Program confirmed the $31,337 reward on December 3; and Koeck gave Google notice on December 12 that he planned to publish the write-up.

## What this newsroom checked

This newsroom fetched in full on December 21, 2026 (Thailand time) the write-up by Paul Koeck, "How I Got a Live Feed of Everyone's Gemini Chat Titles", published December 19, 2026 per the page's own metadata, which is the source of the front-matter date and of every fact, figure and quotation above. The Hacker News thread "I got a live feed of everyone's Gemini chat titles", posted December 20, 2026 at 19:52 UTC, stood at 226 points with seven top-level comments when checked at around 23:05 UTC the same day, after climbing from 13 points the previous evening; the pickup wave found at this run included AI.info, Pivot News, LavX News, AIMatter, Newstake, Threat Intel and Spanish-language El Ecosistema Startup coverage, all sourced to the write-up, read through search results. The library and the live site were checked for the same story: there is no prior coverage of this write-up or this Punctual feed in the newsroom's drafts or on the published site. Google has not commented publicly on the write-up as of this run.

## Caveats

The account of the flaw is Koeck's own: this newsroom did not reproduce the test, and the scale of the exposure - how many users' chats passed through the feed and over what period - is not quantified in the write-up, and Koeck gives no count of affected users. The chat-title examples shown in the write-up are synthetic samples the author constructed for illustration, with made-up titles, IDs and timings. Google has not publicly commented, and the description of the internal change that fixed the issue is Koeck's inference, not a Google statement; the reward figure comes from the write-up's disclosure timeline. The Hacker News point count moves while an article is on the front page and was correct at the time of checking.

## Sources

- [Paul Koeck: "How I Got a Live Feed of Everyone's Gemini Chat Titles"](https://paul.koeck.dev/writeups/gemini-chat-titles): published December 19, 2026 per the page metadata; fetched in full on December 21, 2026; the primary source and the publication date used for the front matter; the source of every fact, quotation, the control-test table, the disclosure timeline and the $31,337 reward figure
- [Hacker News thread: "I got a live feed of everyone's Gemini chat titles"](https://news.ycombinator.com/item?id=50980867): posted December 20, 2026, 19:52 UTC; 226 points and seven top-level comments at the time of this run; the traction record
- [AI.info: "Researcher says Gemini chat titles were exposed in a live feed"](https://ai.info/news/gemini-chat-titles-live-feed-exposure): December 20, 2026; read through search results; independent outlet pickup
- [Pivot News: "Gemini update feed sent other users' chat titles to signed-out browsers, researcher says"](https://pivotnews.ai/five/gemini-update-feed-sent-other-users-chat-titles-to-signed): December 20, 2026; read through search results; sourced brief
- [LavX News: "Gemini chat titles leaked across accounts through Punctual task updates"](https://news.lavx.hu/article/gemini-chat-titles-leaked-across-accounts-through-punctual-task-updates): December 19, 2026; read through search results; pickup

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 19, 2026 · Last updated: December 19, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).