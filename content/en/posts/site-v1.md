---
title: "Version one of the site is live"
date: 2026-12-17T07:30:00+07:00
categories: ["Technology"]
tags: ["site", "launch"]
images: ["images/site.png"]
description: "Meerkat Updates version 1 ships with two languages, per-language and per-category RSS feeds, a sitemap, and automatic WebP images."
summary: "The site is live in its first version: two languages, RSS per language and category, a sitemap, and automatically resized WebP images."
image_credit:
  description: "Layered brown dune hills under a rising sun, the site's mock illustration standing in for a real photo."
  credit: "Meerkat Updates newsroom (original site illustration), licensed CC BY 4.0"
  terms: "Used under the licence named in the credit; brand names, logos and product names shown belong to their owners and identify them in a news context only, with no endorsement or affiliation."
  made: "Resized and converted to WebP with the site's pipeline; the shapes and colours of the original artwork are left unaltered."
  source: "https://meerkatupdates.com/"
---

Today Meerkat Updates officially goes live in its first version. Here is what is in it.

## What you get in version one

- Two languages: Thai as the primary language, with English at `/en/`
- RSS feeds per language (`/index.xml`, `/en/index.xml`) and per category (`/categories/<category>/index.xml`)
- A `sitemap.xml` and a `robots.txt` for search engines
- Images converted to WebP and served at the right size for each device automatically (responsive `srcset`)
- Static pages that load fast, with no JavaScript required

## The technology behind it

The site is built with Hugo and published as plain static files, served by nginx on an Ubuntu server. There is no database and no runtime to maintain, so pages load fast and use very few server resources.

## What's next

We will publish new articles regularly and prepare more features as they are ready. If there is a topic you'd like to read about here, tell us.