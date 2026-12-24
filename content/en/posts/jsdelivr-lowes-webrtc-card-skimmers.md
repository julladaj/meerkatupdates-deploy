---
title: "Hackers abused the jsDelivr CDN and a tampered Lowe's file to deploy payment card skimmers, and researchers say one campaign behind them is still running"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/jsdelivr-lowes-webrtc-card-skimmers-480.webp", "images/jsdelivr-lowes-webrtc-card-skimmers-800.webp", "images/jsdelivr-lowes-webrtc-card-skimmers-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Hackers abused the jsDelivr CDN and a tampered Lowe's file to deploy payment card skimmers, and researchers say one campaign behind them is still running\" (source file payment.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html"
categories: ["Technology"]
tags: ["jsDelivr", "WebRTC", "Magecart", "card skimming", "Lowe's", "GitHub", "CDN", "supply chain attack"]
description: "Researchers disclosed two infections of e-commerce payment pages in mid-December: a WebRTC-based card skimmer served through the genuine jsDelivr CDN, disguised as familiar JavaScript libraries, and a skimmer planted in a file hosted on Lowe's own CDN. Guardio, which reported a similar campaign on about 80 U.S. newspaper sites in November, says the activity is the work of one operator and is still running. How many shoppers' card data was stolen is unknown."
summary: "Reflectiz found a loader on eight websites that serves malicious JavaScript from the genuine jsDelivr domain under names like Vue, jQuery, and Bootstrap, then opens a WebRTC data channel on UDP port 40000 and runs code it receives with eval. On six of the eight sites the code entered the platform's own HTML, triggered by a footer image, before any checkout step. Separately, Report URI found that a JavaScript file on Lowe's CDN had been modified on December 15 to load a skimmer that collects card numbers, expiry dates, CVVs, and customer details and sends them over an encrypted WebRTC channel. Guardio's Yuval Barkan confirmed the same operator is behind both the Lowe's infection and the November PaperCut campaign, which he says has been active since at least November 10."
---

Two infections of e-commerce payment pages disclosed this month show attackers hiding card-stealing code in files and networks websites already trust. Reflectiz, a security firm, found a WebRTC-based skimmer loader on eight websites served from the genuine jsDelivr content delivery network, and Report URI found a JavaScript file on Lowe's own CDN modified to load a skimmer on lowes.com. Neither case has established how many customers' card data was taken.

## How the skimmers work

Reflectiz security researcher Or Sahar said the loader "serves malicious JavaScript from the genuine jsDelivr CDN, disguised as Vue, jQuery and Bootstrap" and "opens a WebRTC data channel on UDP port 40000 and runs code it receives with eval." WebRTC is the technology browsers use for video calls; using it for theft keeps stolen data out of ordinary web logs.

The activity mirrors a campaign called PaperCut that Guardio reported late last month: about 80 U.S. newspaper websites, including the Boston Herald and the Denver Post, were targeted through a shared checkout form hosted by the payment processor Payway. The November campaign involved a single-line change to the card form: a script tag pointing to a 12 KB JavaScript file, "jQuery.1.3.1.js," on GitHub and delivered via jsDelivr. The payload is a remote-control loader running a skimmer that steals card numbers, expiry dates, Card Verification Value (CVV) numbers, and contact details; it poses as a "chat SDK" to evade detection.

Both loaders use a WebRTC data channel on UDP port 40000 and execute code from a remote server. The main difference: the latest activity injects the code on the platform's own HTML on six of eight sites, so the script loads when a contact image in the site's footer loads; visitors did not have to click anything. Six regional sites used six different images, all pointing to the same 12,099-byte script. The GitHub accounts used to stage the payloads have since been removed, though jsDelivr has not taken down the files. Public jsDelivr statistics show 240,383 requests in 30 days across nine files, though unclear how many shoppers were exposed.

## Lowe's, and a campaign that is still running

Yuval Barkan, Guardio's Vice President of Research and Innovation, confirmed the latest activity is the work of the same operator behind PaperCut, and that the campaign is larger than previously thought. The same loader has been found on more payment pages, served from two GitHub accounts that are still online. "As of today, three loader files are still being served," Barkan said. "My conclusion so far is that PaperCut was one deployment in a single ongoing campaign against third-party payment pages, active since at least November 10 and still running."

Report URI disclosed that a JavaScript file on Lowe's own CDN, "react@18.3.1.js," was modified on December 15, 2026 to load a payment card skimmer on lowes.com and use an encrypted WebRTC data channel to transmit stolen data instead of a conventional HTTP request. The modification uses a loader, "mh-vendors-1.a9062d7.js," on an external domain, "topadi[.]com," to fetch the skimmer, "64875_18756252.js," over the same WebRTC channel; the domain returns the script only when the request comes from a Lowe's page.

Scott Helme of Report URI said the skimmer was designed to capture card numbers, expiry dates, and CVVs, along with customers' names, addresses, phone numbers, and email addresses. The malicious file appears to have been in circulation for about nine and a half hours before it was restored; some CDN edge servers kept serving the compromised version for hours afterwards. How the attackers modified the file has not been identified, and it is unknown how many customers have been affected.

## Sources

- [The Hacker News: Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers (Ravie Lakshmanan, December 17, 2026)](https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html): fetched and verified in full; the reporting source that ties the Reflectiz and Report URI disclosures together, and includes the Guardio comment and the December 17 UserWay update
- [Reflectiz: Hackers Abuse GitHub and jsDelivr in New Wave of WebRTC Card-Skimming Attacks (Or Sahar, December 16, 2026)](https://www.reflectiz.com/blog/webrtc-skimmer-github-jsdelivr/): fetched and verified in full; the primary source for the jsDelivr findings, including the loader mechanics, the footer-image trigger, and the removal of the five GitHub accounts
- [Report URI: Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer (Scott Helme, December 16, 2026)](https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/): fetched and verified in full; the primary source for the Lowe's infection, including the modification timeline, the WebRTC data exfiltration, and the test-card demonstration
- [Guardio Labs: PaperCut - 80 US newspaper websites, including the Boston Herald and Denver Post, served a credit card stealer (Yuval Barkan, November 22, 2026)](https://guard.io/labs/papercut---80-us-newspaper-websites-served-a-credit-card-stealer): fetched and verified in full; the primary source for the November campaign, including the Payway form entry point and the download statistics

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).