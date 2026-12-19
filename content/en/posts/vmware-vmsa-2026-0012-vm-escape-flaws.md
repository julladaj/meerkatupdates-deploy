---
title: "Broadcom patches 13 VMware flaws, three rated critical guest-to-host escapes, while a vCenter 9.0 fix is still pending"
date: 2026-12-18T12:18:19+07:00
lastmod: 2026-12-18T12:18:19+07:00
draft: false
images: ["images/vmware-vmsa-2026-0012-vm-escape-flaws-480.webp", "images/vmware-vmsa-2026-0012-vm-escape-flaws-800.webp", "images/vmware-vmsa-2026-0012-vm-escape-flaws-900.webp"]
image_credit:
  description: "News illustration from The Hacker News, modified with a Thai-language headline overlay"
  credit: "Original image: The Hacker News; modified by meerkatupdates (Thai headline band added); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Modified from The Hacker News original: Thai-language headline band added at the bottom, other image content unaltered; resized and exported as WebP"
  source: "https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html"
categories: ["Technology"]
tags: ["Broadcom", "VMware", "VMSA-2026-0012", "VM escape", "CVE-2026-149556", "vCenter", "ESXi", "Workstation", "Fusion", "patching"]
description: "Broadcom's December 17, 2026 advisory VMSA-2026-0012 fixes 13 vulnerabilities in VMware ESX, vCenter, Workstation, Fusion and Remote Console, including three critical-rated flaws that can let code run on the host machine from inside a virtual machine; Broadcom reports no exploitation, but vCenter 9.0.x has no fix yet."
summary: "The three critical flaws (CVSS 9.3) sit in the SVGA 3D graphics device, the 9PFS shared folders and the VMXNET3 network adapter, and each needs an administrator inside the guest; patches are out for most products, while vCenter 9.0 customers are told to restrict backup-repository write access until a patch ships."
---

Broadcom has released updates fixing 13 security vulnerabilities in VMware's virtualization stack, including three rated critical that can let an attacker with access to a guest virtual machine run code on the host machine underneath it. The advisory, VMSA-2026-0012, was issued December 17, 2026 and covers VMware ESX, vCenter, Workstation, Fusion, Remote Console and the related cloud products built on them, with fixes available for most affected versions. Broadcom reports no exploitation of any of the flaws and says all 13 were privately reported to the company.

## Three critical guest-to-host flaws

The three critical flaws all carry a CVSS score of 9.3 and share the same shape: someone with local administrative privileges inside a virtual machine exploits a flaw in a virtual hardware device to execute code on the host. CVE-2026-149556 is a heap out-of-bounds memory access in the SVGA device, the virtual graphics adapter, in ESX, Workstation and Fusion; it can be exploited on a virtual machine with 3D graphics acceleration enabled, and Broadcom's supplemental FAQ characterizes it as a virtual machine escape. CVE-2026-149557 is a heap overflow in the shared folders feature built on 9PFS in Workstation and Fusion, exploitable when shared folders are enabled, a feature that is disabled by default. CVE-2026-149558 is an out-of-bounds write in the VMXNET3 virtual network adapter in Workstation and Fusion; virtual machines using other adapter types are not affected.

## The rest of the list

The remaining ten flaws range from 8.8 down to 4.4. CVE-2026-149568 (8.8) is an out-of-bounds write in Workstation, Fusion and Remote Console that an attacker can trigger by convincing a user to open a specially crafted link; it was initially addressed in the 26H1u1 builds. CVE-2026-149565 (8.8) is a command-injection flaw in vCenter's SMB workflow: an actor with write access to the vCenter file-based backup repository can tamper with backup data to run arbitrary commands on vCenter. CVE-2026-149559 (8.1) lets a local non-administrative actor in a Windows guest with a writable shared folder read, write, create or delete files on the host outside that folder, through reparse point abuse in the Host-Guest File System. Two Workstation for Windows privilege-escalation flaws, CVE-2026-149560 and CVE-2026-149561 (both 7.8), raise a local user to SYSTEM through the VMware Authorization Service, the second via untrusted environment variables. CVE-2026-149562 (7.3) is a directory-traversal flaw in the handling of log file paths in virtual machine configuration files, and CVE-2026-149566 (7.2) and CVE-2026-149567 (7.2) are, respectively, an authenticated command-injection flaw in vCenter's sendmail workflow and an unauthenticated server-side request forgery flaw in the vCenter API Gateway. The list closes with a NULL pointer dereference in 9PFS shared folders (CVE-2026-149563, 6.0) and an out-of-bounds read in the hcmon driver (CVE-2026-149564, 4.4), both denial-of-service issues. The advisory's acknowledgments show how widely the flaws were found before release: reporters include researchers from Anthropic, Mandiant, NATO's cooperative cyber defense centre, TrendAI's Zero Day Initiative, Viettel Cyber Security, CyStack, Vector 35 and AIM Intelligence.

## Patches, and the vCenter 9.0 gap

Fixes are out for most affected products: ESXi 9.1.x.x moves to ESXi-9.1.2.0-25946735, ESXi 9.0.x.x to ESXi-9.0.2.0200-25953133, ESXi 8.0 to ESXi80U3m-25926933, Workstation and Fusion 26H1/26H1u1 to 26H2, Remote Console 13.x to 13.1.2, vCenter 9.1.x.x to 9.1.2.0100 and vCenter 8.0 to 8.0 U3n, with VMware Cloud Foundation 5.x moving to 5.2.5 and Telco Cloud customers directed to knowledge base article KB467817. Broadcom notes the patches are cumulative. The notable gap is vCenter 9.0.x: for the three vCenter flaws, the advisory lists the fixed version as "Patch pending", with no workaround in the advisory itself, so 9.0 customers have no patch yet for CVE-2026-149565, CVE-2026-149566 and CVE-2026-149567. Broadcom's guidance for the SMB flaw is to restrict write access to the backup repository to the account vCenter uses for backups and the administrators who manage it.

## No exploitation reported, and one workaround

Broadcom does not report exploitation of any of the 13 flaws, and none of them appear in the U.S. CISA Known Exploited Vulnerabilities catalog's mid-December additions, according to a December 17 check by the security firm HOL Guard. The advisory lists no workarounds, but Broadcom's supplemental FAQ says disabling 3D graphics may reduce exposure to the SVGA escape flaw, while warning that the change requires a guest operating system reboot for every affected virtual machine; the VCF Security Configuration Guide separately recommends keeping 3D graphics disabled on virtual machines that do not need them. Secondary analyses note that the ESXi fixes shipped together with the earlier November advisory builds, while vCenter 8.0 U3m and 9.1.2 do not fix the new vCenter flaws, so those products need the new updates even if they were patched in November.

## Caveats

The CVSS scores and severity ratings are Broadcom's own. Some outlets, including The Hacker News, headlined the advisory as carrying four critical flaws, counting CVE-2026-149568 among them at 9.3; Broadcom's advisory itself rates that flaw Important at 8.8 and reserves the critical 9.3 rating for the three guest-to-host flaws. The vCenter 9.0.x gap is real as of the advisory's issue date, and no timeline for that patch was given.

## Sources

- [Broadcom support portal: VMSA-2026-0012 (December 17, 2026)](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937): the primary source, fetched in full, including all 13 CVE descriptions, attack vectors, acknowledgments and both response matrices
- [The Hacker News: Four Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts (December 18, 2026)](https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html): the VM-escape characterization from Broadcom's FAQ, the 3D-graphics workaround caveat and the vCenter backup-repository guidance; fetched in full
- [CVE record: CVE-2026-149556](https://www.cve.org/CVERecord?id=CVE-2026-149556): the CNA record (VMware by Broadcom) with the CVSS vector and fixed-version list; verified via the search index
- [Canadian Centre for Cyber Security: VMware security advisory AV26-1279 (December 17, 2026)](https://www.cyber.gc.ca/en/alerts-advisories/vmware-security-advisory-av26-1279): the national-level advisory echoing the affected product and version list; verified via the search index
- [HOL Guard: VMware VMSA-2026-0012: Three 9.3 guest-to-host escapes fixed in a single release, and no update available for vCenter 9.0.x (December 17, 2026)](https://hol.org/guard/security/campaigns/vmware-vmsa-2026-0012-guest-to-host): the no-exploitation check against CISA KEV and the vCenter 9.0.x gap; verified via the search index
- [securityonline.info: VMware VMSA-2026-0012 Fixes 13 Flaws, RCE CVE-2026-149556 (December 17, 2026)](https://securityonline.info/vmware-vmsa-2026-0012-cve-2026-149556-rce/): the pending vCenter 9.0.x fix status; verified via the search index
- [kyberkit: VMware VMSA-2026-0012: ESX VM escape and vCenter flaws (December 18, 2026)](https://kyberkit.com/en/articles/vmware-vmsa-2026-0012-esx-vm-escape-vcenter-cve-2026-149556): the November-build overlap for ESX, the vCenter re-patch note and the unsupported-version guidance; verified via the search index
- [EUVD: EUVD-2026-159976](https://euvd.enisa.europa.eu/enisa/EUVD-2026-159976): the European vulnerability database entry for CVE-2026-149556 with exploitation-status tables; verified via the search index

---

## About this article

This article was produced with AI assistance, summarising and translating from the primary sources linked above. All facts and figures come from those sources.

Published: December 18, 2026 · Last updated: December 18, 2026

**Report a correction:** If you spot an error in this article, please let the Meerkat Updates editorial team know through the site's contact channels (corrections email: being set up by the team).