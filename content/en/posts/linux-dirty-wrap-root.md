---
title: "A new Linux exploit called Dirty Wrap lets unprivileged users gain root across major distributions, and the proof-of-concept code is public"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/linux-dirty-wrap-root-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"A new Linux exploit called Dirty Wrap lets unprivileged users gain root across major distributions, and the proof-of-concept code is public\" (source file dirty-linux.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html"
categories: ["Technology"]
tags: ["Linux", "kernel", "kTLS", "CVE-2026-145930", "Dirty Wrap", "privilege escalation", "page cache", "Docker", "container escape"]
description: "A newly disclosed Linux kernel flaw called Dirty Wrap lets an unprivileged local user gain root on affected systems, and security researcher Juan Agustin Niccolini also reported using it to escape from Docker containers to the host under certain conditions. Tracked as CVE-2026-145930, the bug sits in kTLS, the part of the kernel that handles TLS encryption for programs, and its vulnerable code dates back to December 2018. Fixes reached all supported stable kernels this week, and a public exploit is available."
summary: "Niccolini reported that the exploit gained root on six major Linux distribution families in their default configurations, including Ubuntu, Debian, Red Hat Enterprise Linux, and Fedora, and he put the container risk at host root at most and lateral movement between containers at least. The bug lets a program that can only read a file make the kernel overwrite that file's page cache, the shared in-memory copy, so overwriting the cached copy of /bin/su turns the next use of su into a root shell; the change is memory-only and a reboot restores the original. A related 2024 flaw in the same kTLS code was patched in a way that left the deeper problem in place. Niccolini wrote the fix and has said he found the bug during an audit helped by a large language model."
---

A newly disclosed Linux kernel flaw, called Dirty Wrap, lets an unprivileged local user gain root on affected systems. Security researcher Juan Agustin Niccolini, who released the exploit, also used it to escape from Docker containers to the host under certain conditions. The flaw is tracked as CVE-2026-145930 and sits in kTLS, the part of the kernel that handles TLS encryption for programs; its vulnerable code dates to December 2018. The kernel project published the CVE after fixes reached all supported stable kernels this week, and a public exploit is now available.

## How Dirty Wrap works

Reaching root this way needs an attacker who can already run code on the machine, so it is not a remote attack. The bug matters most where people who are not fully trusted can run code: shared servers, build runners, and the hosts behind containers and Kubernetes nodes. No attacks using it have been reported in public sources as of publication.

Niccolini reported that the exploit gained root on six major Linux distribution families in their default configurations, including Ubuntu, Debian, Red Hat Enterprise Linux, and Fedora. He put the container risk at "host root at most, lateral movement between containers at least." The escape worked only where the host had already loaded the kTLS module; he reported as host root from a default Docker container with no added permissions on Ubuntu 22.04 and 24.04.

kTLS lets a program hand its TLS encryption to the kernel. According to Niccolini's technical analysis, the flaw lets a program that can only read a file make the kernel overwrite that file's page cache, the shared in-memory copy every program reads and runs from. Writing over the cached copy of /bin/su, which runs as root, turns the next use of su into a root shell. The change is memory-only: the file on disk is untouched, a reboot or cleared cache restores the original su, and disk-based integrity checks will not see it.

A related problem in the same kTLS code, CVE-2024-0646, fixed in January 2024, was patched in a way that left the deeper flaw in place. Public kernel patches were posted starting October 30, so the bug had not stayed hidden for eight years. Niccolini wrote the fix; Kyle Zeng and Eddy Tsalolikhin independently reported the bug, and he has said he found it during an audit helped by a large language model.

## Patching and mitigation

The fix shipped in stable releases this week: 6.1.195, 6.6.165, 6.12.122, 6.18.68, and 7.3.9 on December 14, with the mainline fix in 7.4-rc6 on December 6. The CVE record lists every kernel from 4.20 up to the fixed versions as affected, though exposure also depends on a machine's build and backported code; RHEL 8.10 ships a 4.18 kernel with the code backported, and the exploit works on it.

The Debian tracker shows the fix in the unstable branch and a trixie security update, while bookworm packages are still marked vulnerable as of publication. Red Hat rates the flaw Important with a preliminary score of 7.8 and had not listed fixed packages when reporting was published; Ubuntu had not yet published a CVE page.

Until a fixed kernel is in place, the researcher's advice is to stop the kTLS module from loading with a configuration entry, then unload it. A blacklist alone is not enough, because the bonding module pulls the module in, and limiting unprivileged user namespaces does not help on hosts that load kTLS on their own. The block also disables kernel TLS for programs that rely on it, so patching is the better fix where available.

## Sources

- [The Hacker News: New Linux 'Dirty Wrap' Exploit Lets Unprivileged Users Gain Root Across Major Distributions (Swati Khandelwal, December 16, 2026)](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html): fetched and verified in full; the reporting source, including the fixed-version table, the distribution patch status, and the mitigation commands
- [Dirty Wrap technical analysis by Juan Agustin Niccolini (agus.red, disclosed December 16, 2026)](https://agus.red/DirtyWrap): fetched and verified in full; the primary source, including the mechanism, the tested distribution matrix, the fix timeline, and the credits
- [oss-sec disclosure: CVE-2026-145930 "Dirty Wrap": Linux privilege escalation on every kernel from v4.20 (2018) to v7.4-rc6 (Juan Agustin Niccolini, December 16, 2026)](https://seclists.org/oss-sec/2026/q4/1214): fetched and verified in full; the primary public announcement, including the impact summary and the mitigation notes
- [Kernel fix commit 80a141905909](https://github.com/torvalds/linux/commit/80a141905909ae1f46938180e7fb8c7291363c9a), [CVE-2026-145930 record](https://www.cve.org/CVERecord?id=CVE-2026-145930), [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-145930), and [linux-cve-announce notice](https://lore.kernel.org/linux-cve-announce/2026121619-CVE-2026-145930-41d3@gregkh/): linked from the sources; not fetched individually

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels: [devilpooh@gmail.com](mailto:devilpooh@gmail.com).