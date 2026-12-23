---
title: "Aurora Silicon releases the Aurora Beta, bringing Linux to Apple silicon Macs from M1 to M6 and the MacBook Neo alongside macOS"
date: 2026-12-22T07:00:00+07:00
lastmod: 2026-12-22T07:00:00+07:00
draft: false
images: ["images/aurora-silicon-linux-apple-silicon-beta-480.webp", "images/aurora-silicon-linux-apple-silicon-beta-800.webp", "images/aurora-silicon-linux-apple-silicon-beta-900.webp"]
image_credit:
  description: "News illustration from aurorasilicon.org: original image from the source article page"
  credit: "Original image: aurorasilicon.org (article-page illustration); modified by meerkatupdates only by resizing and cropping to the site layout; license: not stated by source, image copyright with aurorasilicon.org"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Resized and cropped from the source article's original illustration; image content unaltered"
  source: "https://aurorasilicon.org/blog/aurora-beta/"
categories: ["Technology"]
tags: ["Aurora Silicon", "Linux", "macOS", "Apple", "Asahi Linux", "Omarchy", "open source"]
description: "Aurora Silicon has released the Aurora Beta, an open beta that brings Linux to Apple silicon Macs from M1 to M6 and the MacBook Neo, running alongside macOS with a choice of six distributions."
summary: "The Aurora Silicon project has released the Aurora Beta, opening Linux to everyone on Apple silicon Macs with M1, M2, M3, M4, M5 and M6 chips and on the MacBook Neo. Aurora sits next to macOS so both can be kept, needs macOS 27.2 or later, and is built on the Asahi Linux project. It ships the project's own Vulkan 1.4 and OpenGL 4.6 drivers with hardware ray tracing on most M3-or-newer Macs, runs Steam, Proton and Windows games without a virtual machine, supports Touch ID, the Secure Enclave, the Neural Engine, Thunderbolt 5 at up to 80 Gb/s and deep sleep, and offers six distributions sharing one kernel: Omarchy, Fedora, Arch Linux ARM, Debian, NixOS and an Ubuntu-based edition."
---

The Aurora Silicon project has released the Aurora Beta, opening Linux to everyone on Apple silicon Macs. The beta runs on most Macs with M1, M2, M3, M4, M5 and M6 chips and on the MacBook Neo, and it sits next to macOS so you keep both. The announcement, posted on December 22, 2026 by project contributor Ryan Murray, says the only requirement is macOS 27.2 or later, and that Aurora is built on the Asahi Linux project, whose work it credits. The post reached the front of Hacker News the same day, in a thread that had grown to 734 points and 628 comments at the time of this report.

## What works

Aurora brings the project's own graphics drivers: Vulkan 1.4 and OpenGL 4.6, with hardware ray tracing and mesh shading on most Macs with M3 or newer chips. Games and x86 applications work through Steam, Proton and Windows games, sped up by the same processor features Rosetta uses, with no virtual machine needed. On the display side, the beta supports ProMotion and HDR on MacBook Pro screens and external monitors over USB-C, Thunderbolt and HDMI with sound, and the GNOME top bar wraps neatly around the notch or pill and the rounded corners, because Linux knows the exact shape of the screen.

Video is handled in hardware where the chip has it: decoding for H.264, HEVC, VP9 and AV1, plus hardware encoding and ProRes. The beta also supports real deep sleep on most Macs, with the post citing about 0.05 W for a MacBook Neo with the lid closed, and more sleep work to come. Sound and camera coverage includes speakers with the project's own protection, microphones, headphones, and the webcam with an on-screen privacy indicator.

System features carried over include Touch ID and the Secure Enclave on every Mac that has them, side by side with macOS, and Neural Engine support for on-device machine learning. Thunderbolt and USB4 work on every Mac that has them: docks, monitors, fast drives, a direct link between two Macs and even external graphics cards, with Thunderbolt 5 Macs running at up to 80 Gb/s. The everyday items are covered too: Wi-Fi, Bluetooth, USB, SD cards, charging, battery limits, keyboard backlight and the trackpad.

## Pick your Linux

Six distributions share one kernel, so the Mac's hardware works nearly the same whichever you choose. Omarchy is the flagship, made together with the Omarchy team, and runs the Hyprland tiling desktop. Fedora, Arch Linux ARM, Debian and NixOS each offer GNOME, KDE Plasma or minimal desktops, and the Ubuntu-based edition offers GNOME or minimal. The post notes that the Ubuntu-based edition is not provided or endorsed by Canonical.

## Beta status and installation

This is a beta. The post says to expect bugs, quirks and the occasional regression, and in rare cases a Mac that has trouble starting Linux, and it points to a hardware validation board on GitHub that shows what works on each model; features may be missing if your Mac is not marked there. New to Aurora means backing up the Mac, downloading the installer from aurorasilicon.org and opening it in macOS. People already running Asahi Linux do not need to reinstall: one command moves them to Aurora and reports if the boot loader needs one more step, and existing Aurora users simply update their packages. The known-issues list for the v0.2.0-beta.3 installer build is on the project's GitHub releases page, and new builds will follow throughout the beta.

The project takes feedback on Discord, on the r/AuroraSilicon subreddit, through bug reports on GitHub and through the hardware validation board, and it accepts support through Open Collective. The post thanks the contributors by name, including David Heinemeier Hansson and the Omarchy team, and points to an introductory story, Hello World, Hello Neo, for the background behind the release. An in-depth dive into M1-M6 support is promised in the following weeks. Aurora is not affiliated with Apple.

## Caveats

The primary source is the project's own blog post, dated December 22, 2026 with no time, so the front-matter date follows the date-only convention of midnight UTC converted to Bangkok time, which is 07:00 on December 22, 2026. All feature and performance claims, including the driver versions, the 0.05 W sleep figure, the 80 Gb/s Thunderbolt 5 rate and the hardware-support lists, are the project's own claims and have not been independently verified. The beta status means support is limited to the Macs the development team and its wider community own or test, and per-model support varies as shown on the hardware validation board. MacBook Neo and the M6 chip are the project's terms for the hardware it supports. The Hacker News thread is community discussion and is cited for traction only, not for facts. The cover is the source site's own article image, used unaltered apart from resizing and cropping.

## Sources

- [Aurora Silicon: "The Aurora Beta is here" (Ryan Murray, December 22, 2026)](https://aurorasilicon.org/blog/aurora-beta/): the primary source, fetched and verified in full, including the M1-to-M6 and MacBook Neo support range, the macOS 27.2 requirement, the Vulkan 1.4 and OpenGL 4.6 drivers with hardware ray tracing and mesh shading on most M3-or-newer Macs, the Steam/Proton/Windows-game support without a virtual machine, the display, video, sleep, sound, camera, Touch ID, Secure Enclave, Neural Engine and Thunderbolt/USB4 features, the six distributions sharing one kernel with Omarchy as the flagship made with the Omarchy team, the beta warnings and the installation and migration paths
- [Hacker News: "Linux on Apple Silicon M1-M6" (December 22, 2026, 13:38 UTC)](https://news.ycombinator.com/item?id=51006486): the carrier thread for the announcement, 734 points and 628 comments at the time of this run's check; community discussion, cited for traction only

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 22, 2026 · Last updated: December 22, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).