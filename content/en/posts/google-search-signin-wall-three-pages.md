---
title: "Google now forces signed-out desktop users to sign in after three pages of search results, confirming an anti-scraping measure"
date: 2026-12-17T03:48:00+07:00
lastmod: 2026-12-17T03:48:00+07:00
categories: ["Technology"]
tags: ["Google Search", "sign-in wall", "web scraping", "SEO", "privacy", "Rajan Patel", "Brian Fung", "Search Engine Roundtable", "Android Authority", "The Verge"]
description: "Since about 00:25 UTC on December 16, 2026, Google Search shows signed-out desktop users only the first three pages of results, roughly 30 links, and asks them to sign in to verify they are a human before page four; Google confirmed to Android Authority on December 17 that the limit is real and aimed at spam and abuse, including automated scraping, while SEO tools that track ranks beyond position 30 broke."
summary: "Google Search has started requiring people who are not signed in to log in to see results past page three, about 30 links per query. The change, first reported by Search Engine Roundtable on December 16, replaces page four and beyond for signed-out desktop users with a page titled Sign in to continue that says Sign in to verify you're a human and see more results. Google confirmed to Android Authority on December 17 that the limit is in place and explained it as a measure against spam and abuse, including automated scraping; spokesperson Brian Fung told The Verge the company regularly takes steps to protect its services. Measurements by AccuRanker and Nightwatch put the switch-on at about 00:25 UTC on December 16 and show the wall keys on the result offset rather than the number of requests: result 31 and beyond is refused even as the very first request of a fresh session, in every country Nightwatch tested, for desktop and for its phone-emulating crawlers alike, while human browsing on mobile phones appeared unaffected in testing by The Verge, Android Authority and Search Engine Roundtable. SEO tools broke: Semrush, Accuranker and Keyword.com had reported access problems from December 16, AccuRanker saw ranks 31 to 100 go stale before fixing its fetches with accounts on December 17, and Nightwatch measured desktop captures with 40 or more results falling from 76 percent of captures to about zero. Google has made no formal announcement and has not said whether the limit is permanent; Google executive Rajan Patel suggested that one user's report of being walled immediately after searching might be unintended behavior or a test."
images: ["images/google-search-signin-wall-three-pages-480.webp", "images/google-search-signin-wall-three-pages-800.webp", "images/google-search-signin-wall-three-pages-900.webp"]
image_credit:
  description: "News illustration from theverge.com: original image from the source article page"
  credit: "Original image: The Verge (article-page illustration on theverge.com); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with The Verge"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://www.theverge.com/tech/1057988/google-is-limiting-search-results-for-users-who-arent-signed-in"
---

Google Search has started requiring people who are not signed in to log in to their Google accounts before they can see search results past page three, roughly 30 links per query. Signed-out desktop users who click through to page four now get a page titled "Sign in to continue" that says "Sign in to verify you're a human and see more results." Search Engine Roundtable first reported the change on December 16, 2026, and Google confirmed to Android Authority the next day that the limit is real.

## What the wall does

The change appears to have switched on at about 00:25 UTC on December 16, according to measurements by AccuRanker and the SEO firm Nightwatch, which pinned the switch-on to within one of their 15-minute buckets; Nightwatch describes it as landing on the evening of December 15 US time. The first pages still load: pages one to three return results as usual, and the prompt appears when a signed-out user asks for page four or edits the URL to request results from position 31 onward.

The wall keys on which results you ask for, not on how many pages you have already seen. Nightwatch, which ran dozens to hundreds of controlled searches per variant from a dedicated test machine, found that asking for position 31 as the first extra page, skipping pages two and three, was walled 179 times out of 179, and that asking for position 41 first was walled 204 times out of 204; opening position 31 as the very first request of a brand-new session returned the sign-in page every time. One rank-tracking vendor cited by Search Engine Journal narrowed the line further: a page covering results 21 to 30 loads, but a page covering 22 to 31 is refused. In other words, caching the first three pages and fetching page four later from another network cannot work: there is no fresh state in which a signed-out request for result 31 is allowed.

The wall also has two shapes depending on context. A fresh session that asks for position 31 gets an HTTP 200 response with a normal-looking page that contains zero results, titled "Sign in to continue - Google Search" and localized into the visitor's language; Nightwatch dumped 139 of these pages and all 139 were the sign-in page. A session that already loaded pages one to three and then asks for position 31 instead gets redirected to Google's /sorry/ interstitial, the same endpoint Google uses for unusual-traffic blocks. The status code matters for tools: an HTTP 200 with no results looks like an empty search unless the tool checks the page title or body.

For people browsing on phones, mobile search appeared unaffected: The Verge, Android Authority and Search Engine Roundtable each tested and found the limit on desktop browsers only, in Chrome and Firefox, across incognito mode, guest mode and accounts signed out but not deleted. Nightwatch's automated collection, which emulates phones, lost depth at the same minute as its desktop fleet: desktop captures with 40 or more results fell from 76 percent of captures to about zero, mobile captures from 70 percent to 0.1 percent, and the average desktop capture dropped from 42 results to 27. Whatever Google applies to automated mobile traffic, Nightwatch concludes, is at least as strict as on desktop. The behavior appears global: SerpApi, which operates a Google search API, reports seeing the same wall in every region and language it collects.

## Google's answer

Google has not made a formal announcement, but it confirmed the change to Android Authority on December 17, 2026, explaining that the sign-in requirement is meant to combat spam and abuse, including automated scraping. Spokesperson Brian Fung told The Verge: "We regularly take steps to protect our services from spam and abuse." The sign-in prompt's wording, that users need to "verify you're a human," points at the same target: the limit is widely read as an attempt to keep web scrapers from mass-collecting Google's results.

Google executive Rajan Patel weighed in on an edge case: at least one user reported hitting the login prompt immediately after pressing search, without seeing any results at all, and Patel suggested this might be unintended behavior or a test. Google has not said whether the limit is permanent or whether it applies to every market for human users, and it has not described any plans for further restrictions.

## Who it hurts

The immediate casualties are search-engine-optimization tools that track how websites and keywords rank. Semrush, Accuranker and Keyword.com reported access problems starting December 16, The Verge reported. AccuRanker explained that a tool reading Google signed out now sees the top 30 results and nothing past them, so positions 31 to 100 copied from earlier fetches get older each day; the company fixed its fetches for pages four and later on December 17 by switching to account-based collection. Nightwatch warns that any metric counting keywords in the top 100 will drift unless the tool marks which numbers are fresh, because its collectors now record an anti-bot wall at position 31 on every affected job. SerpApi, which charges per result page fetched, says the top 30 are unaffected, deeper requests stop at position 30, and customers are not charged for pages it cannot fetch.

There is a privacy angle too. Google Search is one of the few major services that still works without an account, and the wall means people who search signed out, in incognito windows or with paused accounts, to keep their searches untracked now face a login prompt before they can see deeper results.

The timing landed in the middle of Google's December 2026 core update, which Google released on December 2. Nightwatch, which tracks search-result volatility, thinks the connection is a coincidence: a core update reorders results, it does not put a login page in front of them.

## Caveats

Google has made no formal announcement; the confirmation rests on Google's statements to Android Authority and The Verge as reported by those outlets, and the quotes are as they reported them. The 00:25 UTC switch-on time, the start=30 offset mechanism, the two response shapes and the capture-collapse figures are AccuRanker's and Nightwatch's measurements, not Google's disclosures; Nightwatch's mobile figures come from its own phone-emulating crawler fleet, not from human browsing. The claim that the wall is global is based on SerpApi's and Nightwatch's collection coverage. Whether the limit applies to all human users in all markets remains unconfirmed by Google.

## Sources

- [Search Engine Roundtable: Google Search Now Forcing Login After 30 Results](https://www.seroundtable.com/google-search-login-30-results-42783.html): first report; fetched in full; Barry Schwartz; page metadata datePublished 2026-12-16T15:48:00-05:00; the timestamp used for the front matter
- [Android Authority: Google Search now forces you to log in after 3 pages of results (Update: Google confirms)](https://www.androidauthority.com/google-search-require-login-3747502/): Hadlee Simons; December 17, 2026; carries Google's confirmation and the spam-and-abuse explanation; fetched in full
- [The Verge: Google is limiting Search results for users who aren't signed in](https://www.theverge.com/tech/1057988/google-is-limiting-search-results-for-users-who-arent-signed-in): fetched in full; Jess Weatherbed; December 17, 2026, 11:26 UTC, updated December 18 with the Brian Fung statement; the SEO-tool breakage and the desktop-only finding for human browsing
- [Engadget: Google restricts how many Search results logged-out users can see on desktop](https://www.engadget.com/2349157/google-restricts-how-many-search-results-logged-out-users-can-see-on-desktop/): Kris Holt; December 17, 2026; the sign-in prompt wording and Google's statement; via the search index, not fetched
- [Nightwatch: Google Now Requires Sign-In Past Result 30: What We Measured and What It Breaks](https://nightwatch.io/blog/google-search-sign-in-wall/): Aljaž Fajmut; December 17, 2026; the offset-keyed mechanism, the two response shapes, the capture-collapse figures and the core-update timing analysis; fetched in full
- [AccuRanker: Page 4+ on Google Are No Longer Available without Login](https://www.accuranker.com/blog/google-sign-in-wall-page-4/): December 16, 2026, updated December 17; the 00:25 UTC switch-on and the fix; fetched in full
- [SerpApi: Google SERP Results Now Limited to 3 Pages Without Sign-In](https://serpapi.com/blog/google-serp-results-now-limited-to-3-pages-without-sign-in/): Josef Strzibny; December 18, 2026; the global-rollout observation and the billing note; fetched in full
- [Privacy Guides: Google Limits Search For Logged-Out Users](https://www.privacyguides.org/news/2026/12/18/google-limits-search-for-logged-out-users/): December 18, 2026; corroboration; via the search index, not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 17, 2026 · Last updated: December 17, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).