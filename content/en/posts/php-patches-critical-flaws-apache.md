---
title: "PHP patches 15 flaws across supported versions, five critical, including command-execution bugs alive in its Apache module since 2003 and 2005"
date: 2026-12-18T03:00:00+07:00
lastmod: 2026-12-18T03:00:00+07:00
images: ["images/php-patches-critical-flaws-apache-480.webp", "images/php-patches-critical-flaws-apache-800.webp", "images/php-patches-critical-flaws-apache-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"PHP patches 15 flaws across supported versions, five critical, including command-execution bugs alive in its Apache module since 2003 and 2005\" (source file php-rces.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html"
categories: ["Technology"]
tags: ["PHP", "vulnerabilities", "Apache", "mod_php", "RCE", "SQL injection", "CVE-2026-151070", "CVE-2026-150630", "CVE-2026-151113", "CVE-2026-150691", "CVE-2026-128988"]
description: "The PHP development team fixed 15 security flaws across all supported versions on December 17, 2026, five rated critical. Two have been part of PHP's Apache module since 2003 and 2005, and command execution has been demonstrated through both. Fixes are in PHP 8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1; the critical issues require non-default configuration or uncommon setups, and no attacks are reported."
summary: "PHP's December 17 security release fixes 15 flaws, five critical, in every supported branch (8.2.37, 8.3.38, 8.4.29, 8.5.14, 8.6.1). Two Apache-module bugs date to 2003 and 2005 and allow unauthenticated crashes, with command execution demonstrated. Five of the 15 bug reports were submitted with AI assistance. This is the third consecutive month of critical PHP fixes; PHP 8.2 security support ends December 31."
---

The PHP development team has fixed 15 security flaws across all supported versions of the language, five of them rated critical, according to advisories published December 17, 2026. Two of the five have been part of PHP's Apache module since 2003 and 2005; where a server's setup allows it, each lets an attacker without an account crash a worker process, and command execution has been demonstrated through both.

The fixes are in PHP 8.2.37, 8.3.38, 8.4.29, 8.5.14, and 8.6.1. "The issues rated CRITICAL require either non-default configuration or uncommon setups," the security team said, and none of the advisories report attacks using the flaws.

## The five critical flaws

- **CVE-2026-151070** (CVSS 9.3): SQL command injection. Bytes that are not valid gb18030 can break out of strings escaped with mysqli_real_escape_string(), PDO::quote(), or PDO_MySQL's default emulated prepared statements, and the rest of the input runs as SQL. Only connections using the gb18030 character set are affected; server-side prepared statements and utf8mb4 connections are not. The flaw has been present since 2014 and was found by code inspection rather than in an attack.
- **CVE-2026-150630** (CVSS 9.2): a use-after-free in the Apache module that corrupts memory when a script pulled in through virtual() or server-side includes is cut off mid-run, for example by a fatal error or a closed connection. Command execution was demonstrated in a controlled application with standard memory protections enabled; the code dates to a 2003 release.
- **CVE-2026-151113** (CVSS 9.2): a use-after-free that lets Apache start a second PHP request inside one that is still running, which frees memory the original request keeps using. The bug was introduced in code released in 2005. "A complete remote exploit is considered feasible," the advisory says, though the demonstrated approach still needs a way around address randomization, the protection that shuffles where code sits in memory.
- **CVE-2026-150691** (CVSS 9.2): leaves stale pointers in OPcache's shared memory when a PHP process is killed mid-compilation, and other workers that follow them crash until PHP restarts. The JIT is off by default; an attacker cannot directly cause the termination, and command execution was not demonstrated.
- **CVE-2026-128988** (CVSS 9.2): operating-system command injection in the escaping functions that applications use to make user input safe for a shell. Where PHP or the system shell uses a legacy multibyte locale such as GBK, Big5, or Shift_JIS, characters the shell treats as commands can hide within multibyte characters and bypass escaping; the exposed paths include escapeshellcmd() and the additional-parameters argument of mail(). The flawed code shipped in 2008, in the fix for an earlier escaping flaw, CVE-2008-2051.

Both Apache bugs affect only servers that run PHP within the Apache worker process, the setup known as mod_php. PHP-FPM and PHP-CGI do not use the affected request handling.

## The rest of the batch

Three high-severity bugs follow: a disk-filling flaw that can exhaust disk space or inodes with repeated requests (CVE-2024-8928, CVSS 8.7), a shell-escaping hang that can take down every worker thread in thread-safe builds using the same legacy locales (CVE-2026-150185, 8.7), and a resource-exhaustion flaw that can keep a PHP worker at full CPU load for a long time or push it to the hard memory limit (CVE-2026-150739, 8.2). Seven moderate issues complete the set, among them a cross-site scripting bug in PHP-FPM's sample status page; the upgrade does not replace a copy of that status.html page placed in a document root, which must be updated by hand.

Five of the 15 reports, including those for the Apache redirect flaw and the SQL injection flaw, carry GitHub's label indicating they were submitted with AI assistance.

## What to do

Administrators who cannot update yet have a narrower measure for each flaw: switch Apache error pages to built-in or static responses instead of PHP-backed ones, avoid virtual() and server-side includes while PHP is running, keep PHP and the shell on a C or UTF-8 locale, move MySQL connections to utf8mb4 or server-side prepared statements, and leave the JIT off. Updating remains the full fix.

PHP 8.2 ends security support on December 31, 2026, so users should plan to migrate to a newer branch; versions that have already ended support remain affected, with no fix from the project. This is the third month in a row with critical PHP fixes: the emergency PHP2Shell patches on October 21 fixed two flaws that were added to CISA's Known Exploited Vulnerabilities catalog on October 26, and the November security release followed. None of today's five flaws appears in that catalog. PHP is the server-side language on 67.3% of websites where it is known, according to W3Techs, and each critical flaw's conditions narrow the practical exposure.

## Sources

- [The Hacker News: PHP Patches 5 Critical Flaws, Including Decades-Old Command Execution Bugs in Its Apache Module (Ravie Lakshmanan, December 17, 2026)](https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html): fetched and verified in full; the reporting base for this article, including all CVE numbers, scores, and quotes
- [The Hacker News: To Me, My PHP Admins! Get Ready for a Critical Security Release Coming December 17 (December 17, 2026)](https://thehackernews.com/2026/12/to-me-my-php-admins-get-ready-for.html): pre-announcement of the same release; linked, not fetched individually
- PHP security advisories on GitHub (GHSA) linked from the report for each of the five critical flaws: not fetched individually
- [PHP release announcement](https://www.php.net/archive/2026.php#2026-12-17-1) and [supported-versions schedule](https://www.php.net/supported-versions.php): linked from the report; not fetched

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).