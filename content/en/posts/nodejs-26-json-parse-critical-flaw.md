---
title: "Critical Node.js 26 JSON.parse flaw could allow unauthenticated remote code execution, fixed in 26.15.1"
date: 2026-12-18T04:00:00+07:00
lastmod: 2026-12-18T04:00:00+07:00
images: ["images/nodejs-26-json-parse-critical-flaw-480.webp", "images/nodejs-26-json-parse-critical-flaw-800.webp", "images/nodejs-26-json-parse-critical-flaw-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Critical Node.js 26 JSON.parse flaw could allow unauthenticated remote code execution, fixed in 26.15.1\" (source file nodejs-rce.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html"
categories: ["Technology"]
tags: ["Node.js", "JavaScript", "vulnerabilities", "V8", "JSON.parse", "CVE-2026-143945", "use-after-free", "RCE"]
description: "A critical memory-corruption flaw in the JSON.parse() function built into Node.js 26 (CVE-2026-143945, CVSS 9.8) lets a remote attacker crash an application without logging in, and a privately reported exploit reproduced by the project's security team ran code on the server. Every 26.x release before 26.15.1 is affected; Node.js 22 and 24 are not. The fix is a backport of an upstream V8 change committed on October 1."
summary: "Node.js has published a security advisory for CVE-2026-143945 (CVSS 9.8), a critical memory-corruption bug in JSON.parse() on Node.js 26, triggered by deeply nested malformed JSON. The process throws the expected error but keeps running with corrupted memory; one reproduced exploit achieved remote code execution under specific conditions. Upgrade to 26.15.1 and restart. The report is credited to a researcher working with Claude and Anthropic Research, continuing a run of AI-assisted security findings in Node.js."
---

A critical flaw in the JSON.parse() function built into Node.js 26 lets a remote attacker who can send JSON to an application crash it, no login needed. One privately reported exploit, reproduced by the Node.js project's security team, went further and ran code on the server. The project disclosed the flaw on December 16 and urges everyone on the 26 line to upgrade to version 26.15.1 and restart their services. Node.js 22 and 24 are not affected.

The flaw, tracked as CVE-2026-143945, is a memory corruption bug in V8 14.6, the engine that runs JavaScript inside Node.js 26. That puts it in the runtime itself, not in an npm package or in an application's own code. The OpenJS Foundation, which assigned the CVE, scores the flaw 9.8 out of 10.

## What goes wrong

The trigger is certain deeply nested, malformed JSON documents. JSON.parse() rejects them with the expected SyntaxError, but the process keeps running with corrupted memory. Catching the error does not undo the damage, and a framework's standard JSON body parser does not block it either: the parser's error paths exit without cleaning up their internal state, so memory that is still in use is freed and then reused, a class of bug known as a use-after-free.

The code-execution result rests on one demonstration. The reported exploit ran against an official 26.15.0 binary serving a minimal HTTP application, and it needed three things: an endpoint that echoes data back, that exact binary, and a direct path to the application with no reverse proxy in between. In the security team's test, nginx in front stopped it. Where those conditions are missing, an attacker can still crash the process, and other ways to exploit the same memory corruption may exist.

Every 26.x release before 26.15.1 is affected, according to the security advisory. That includes 26.15.0, which arrived in last week's earlier security release carrying fixes for 17 other flaws. Node.js 27 alpha builds up to and including 27.0.0-alpha.0.3.0 are affected; the fix is in 27.0.0-alpha.0.4.0. Node.js 22 and 24 ship older V8 versions without the affected code and need no action.

## No sign of attacks, and an AI footnote

There is no public sign of attacks. The exploit was reported to the project in a private report, and the flaw was not in CISA's Known Exploited Vulnerabilities catalog at the time of reporting. The advisory credits the report to Tyler Nighswander, working with Claude and Anthropic Research; it does not specify which part the researcher played and which the AI did. The pairing is not new: November's Node.js security fixes included five previous AI-assisted findings, reported by Chris Rohlf with the same collaborators. It is also the second flaw this quarter in code Node.js bundles that the project says could allow remote code execution; the first, a Brotli decoder flaw, was fixed in October and affected every supported line.

The repair existed well before the disclosure. The V8 team committed the upstream fix on October 1, and 26.15.1 backports it. The bug was also in public view: a developer's public bug report from November 6 showed that after a caught JSON.parse() failure on input nested about 10,000 arrays deep, later operations on the same string went wrong and the process crashed. A maintainer has since closed the report, pointing to the fixed releases.

One timing question remains. The advisory says "the fix shipped in Node.js 26.15.1, a regular release, on December 12th," with the full security impact confirmed only after that release was prepared, which is why the notice came after the release. The Hacker News, however, notes that the release notes, the download index, and the GitHub release all date 26.15.1 to December 16. The project also apologised for publishing a critical patch on a Thursday or Friday, close to the holidays, rather than waiting for a more convenient date.

## What to do

Check the version with `node --version` where services actually run. Any v26.x below 26.15.1 needs an upgrade, followed by a restart of every Node.js process, including containers built from older base images. Upgrading is the project's only fix, and the advisory offers no interim option for teams that cannot move yet. A developer who first reported the bug in public said they worked around it by checking the nesting depth of incoming data before calling JSON.parse(), a check that guards only the known trigger and that the project has not approved.

## Sources

- [Node.js security advisory: "Node.js 26.15.1 fixes a critical vulnerability in JSON.parse" (December 17, 2026)](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability): fetched and verified in full; the primary source, including version lists, RCE conditions, the credit line, and the December 12 date
- [The Hacker News: Critical Node.js 26 JSON.parse Flaw Could Allow Unauthenticated Remote Code Execution (Swati Khandelwal, December 17, 2026)](https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html): fetched and verified in full; adds the CVE record score, the November 6 public report, and the 26.15.1 release-dating discrepancy
- [CVE record for CVE-2026-143945](https://www.cve.org/CVERecord?id=CVE-2026-143945), [public bug report nodejs/node#67287](https://github.com/nodejs/node/issues/67287), [upstream V8 fix commit](https://chromium.googlesource.com/v8/v8/+/c00d450dc6098c50b94569ec8ae8a5c0ca77cb7f), and [release notes for 26.15.1](https://nodejs.org/en/blog/release/v26.15.1): linked from the report; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).