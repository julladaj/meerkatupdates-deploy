---
title: "Apache Traffic Server fixes 39 security flaws, two carrying the maximum CVSS 3.1 score of 10.0"
date: 2026-12-18T18:13:35+07:00
lastmod: 2026-12-18T18:13:35+07:00
draft: false
images: ["images/apache-traffic-server-39-flaws-patch-480.webp", "images/apache-traffic-server-39-flaws-patch-800.webp", "images/apache-traffic-server-39-flaws-patch-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html"
categories: ["Technology"]
tags: ["Apache Traffic Server", "request smuggling", "CVE-2026-150577", "CVE-2026-150543", "CVE-2026-150536", "patch management", "open source", "caching proxy"]
description: "The Apache Software Foundation has fixed 39 security flaws in Apache Traffic Server, the open-source caching proxy that sits in front of websites and content delivery networks. The fixes are in versions 9.2.17 and 10.2.2, released Tuesday, and two flaws carry the maximum CVSS 3.1 score of 10.0, though the project rates both as Important and they drop to 7.8 under CVSS 4.0. No exploitation of any of the 39 has been reported."
summary: "The three headline flaws are two request-smuggling bugs and one access-rule bug: CVE-2026-150577 (duplicated chunked headers, 10.0), CVE-2026-150543 (remap ACLs fail open, 10.0) and CVE-2026-150536 (header-name hash collisions, 9.3, affecting every 9.x and 10.x release up to 10.2.1). Apache rates 5 of the 39 Important, 33 Moderate and 1 Low; Canada's Centre for Cyber Security urged patching on Thursday, and no exploitation has been reported as of Friday."
---

The Apache Software Foundation has fixed 39 security flaws in Apache Traffic Server, the open-source caching proxy that sits in front of websites and content delivery networks. The fixes are in versions 9.2.17 and 10.2.2, released Tuesday, and two of the flaws carry the maximum CVSS 3.1 base score of 10.0, though the project itself rates both as Important and they drop to 7.8 under CVSS 4.0. No exploitation of any of the 39 has been reported so far.

## What Traffic Server is and why these flaws matter

Traffic Server is a caching proxy: it sits between visitors and the servers or content delivery networks behind them, forwards requests, and stores copies of responses so repeat requests are served faster. That position makes it a gatekeeper, and flaws that confuse the proxy about where one request ends and the next begins (called request smuggling) are especially sensitive, because whatever inspected the traffic earlier may see a single request while the hidden ones reach the systems behind the proxy unchecked.

## The three headline flaws

CVE-2026-150577 (CVSS 3.1: 10.0, CVSS 4.0: 7.8) makes the proxy treat a request with two Transfer-Encoding: chunked header lines as having no body, according to the project's security advisory. The proxy then reads that body as more requests on the same connection. It affects releases from 9.2.15 and 10.1.4 onward, through 10.2.1, and was reported by Masaori Koshiba. Security firm Corgea says the flaw is a regression from an April hardening change that first shipped in July's security release, which fixed 34 flaws of its own, six of them request smuggling; this week's fix updates the same check to reject a chunked value repeated across duplicate header lines.

CVE-2026-150543 (CVSS 3.1: 10.0, CVSS 4.0: 7.8) makes IP-based remap access-control rules fail open, but only on releases 10.2.0 and 10.2.1: on those releases the proxy skips the rules when the proxy.config.acl.subjects setting selects PLUGIN and no plugin has supplied a verified client address, leaving the resources those rules protect reachable. Omkhar Arasaratnam and Abraxas Labs reported it.

CVE-2026-150536 (CVSS 3.1: 9.3, CVSS 4.0: 9.2) is the second smuggling flaw, and it affects far more releases: every 9.x and 10.x release up to and including 10.2.1. Traffic Server identifies well-known headers by a hash of the name plus its length, without comparing the name itself, so a crafted name that collides with a real header is treated as that header. The corrective commit now checks the bytes of the name. Reporters include Alex Williams of Pellera Technologies, VulnCheck (coordinator), Irregular and Gabriele Bressan.

## The rest of the batch

Apache rates 5 of the 39 Important, 33 Moderate and 1 Low, and eight reach a critical-range score of 9.0 or higher under at least one of the two CVSS versions. The Moderate list spans memory-safety bugs in optional plugins (lua, wasm, ESI, mp4, ja4 fingerprint, stale response, rate limit), log-injection issues, cache-key collisions across hosts, a TLS verification fallback that accepts a Common Name match, and several crashers. A fourth Important-rated bug, CVE-2026-150582 (CVSS 3.1: 8.6), lets clients bypass ip_allow method restrictions, for example by sending a denied method in lower case; it was reported by Abraxas Labs and the Vulness Security Team.

## What to do

Users on 9.x should move to 9.2.17, and users on both 10.1.x and 10.2.x to 10.2.2, the advisory's per-branch instructions say; no new 10.1.x build shipped with this batch. Both builds are on the project's download page. Canada's Centre for Cyber Security urged administrators to apply the updates in patch advisory AV26-1280 on Thursday.

For deployments that cannot update yet, Corgea suggests removing unneeded optional plugins and rejecting requests that carry more than one Transfer-Encoding line or repeat the chunked value at a front-end proxy or web application firewall. No similar edge rule reliably blocks the header-collision flaw, the firm says.

## Caveats

No exploitation of any of the 39 flaws has been reported. None of the three highest-scored flaws appeared in CISA's Known Exploited Vulnerabilities catalog as of Friday, and a check Corgea ran on Thursday found no exploit code, no exploitation reports and no KEV entries for any of the 39. The 10.0 scores belong to CVSS 3.1; under CVSS 4.0 both drop to 7.8, and the project's own Important rating is the operative severity for default configurations. Two of the 39, CVE-2026-150542 and CVE-2026-150548, already had fixes in the earlier 10.2.1 release; the first of the pair now also gets its 9.x fix in 9.2.17. Traffic Server's HTTP handling has drawn attention this year: in August, PortSwigger research exposed a separate desync zero-day in the proxy, which the researchers said was patched.

## Sources

- [Apache Traffic Server security advisory: December 2026 CVE Release](https://trafficserver.apache.org/security-2026-12.html): fetched in full; primary source, including all 39 CVE descriptions, Apache severity ratings, CVSS 3.1 and 4.0 scores, affected release ranges, fixed versions and reporter credits
- [The Hacker News: Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0](https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html): fetched in full; December 18, 2026 report, including the Corgea regression analysis and mitigation advice
- [Canadian Centre for Cyber Security: Apache Software Foundation security advisory AV26-1280](https://www.cyber.gc.ca/en/alerts-advisories/apache-software-foundation-security-advisory-av26-1280): fetched in full; patch advisory dated December 17, 2026, covering Apache Traffic Server prior to or equal to 10.2.1, linking the Apache security mailing list thread
- [Corgea technical analysis: Apache Traffic Server December 2026 request smuggling, 39 CVEs](https://corgea.com/research/apache-traffic-server-december-2026-request-smuggling-39-cves): verified via the index; regression analysis, no-exploit check and edge-rule mitigation advice
- [CVE-2026-150577 record](https://www.cve.org/CVERecord?id=CVE-2026-150577) and the other CVE records linked from the advisory: verified via the index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).