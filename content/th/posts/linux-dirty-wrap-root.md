---
title: "exploit ใหม่ของ Linux ชื่อ Dirty Wrap ทำให้ผู้ใช้ไม่มีสิทธิ์ได้ root บน major distribution และโค้ด proof-of-concept เป็นสาธารณะแล้ว"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/linux-dirty-wrap-root-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"A new Linux exploit called Dirty Wrap lets unprivileged users gain root across major distributions, and the proof-of-concept code is public\" (source file dirty-linux.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html"
categories: ["เทคโนโลยี"]
tags: ["Linux", "kernel", "kTLS", "CVE-2026-145930", "Dirty Wrap", "privilege escalation", "page cache", "Docker", "container escape"]
description: "ช่องโหว่ Linux kernel ที่เพิ่งเปิดเผยชื่อ Dirty Wrap ทำให้ผู้ใช้ local ที่ไม่มีสิทธิ์พิเศษได้ root บนระบบที่ได้รับผลกระทบ และนักวิจัยความปลอดภัย Juan Agustin Niccolini ยังใช้มัน escape จาก Docker container ไปยัง host ในเงื่อนไขบางประการ ช่องโหว่นี้ตามหมายเลข CVE-2026-145930 อยู่ใน kTLS ส่วนของ kernel ที่จัดการการเข้ารหัส TLS สำหรับโปรแกรม และโค้ดที่มีช่องโหว่ย้อนกลับไปถึง ธันวาคม 2018 การแก้ไขถึง stable kernel ที่รองรับทั้งหมดสัปดาห์นี้ และมี exploit สาธารณะแล้ว"
summary: "Niccolini รายงานว่า exploit นี้ได้ root บน Linux distribution หลักหกตระกูลในการตั้งค่าเริ่มต้น รวมถึง Ubuntu, Debian, Red Hat Enterprise Linux และ Fedora เขาประเมินความเสี่ยงของ container ไว้ว่า host root อย่างมากและการเคลื่อนที่ขวางระหว่าง container อย่างน้อย บั๊กนี้ทำให้โปรแกรมที่อ่านไฟล์ได้อย่างเดียวสั่งให้ kernel เขียนทับ page cache ของไฟล์นั้น การเขียนทับสำเนาที่ cache ของ /bin/su ซึ่งรันเป็น root เปลี่ยนการใช้ su ครั้งต่อไปให้กลายเป็น root shell การเปลี่ยนแปลงเป็นแค่ใน memory และการ reboot ก็คืนค่าเดิมกลับคืน Niccolini เขียนการแก้ไขนี้และบอกว่าเขาพบมันระหว่าง audit ที่มีการช่วยของ large language model"
---

ช่องโหว่ Linux kernel ที่เพิ่งเปิดเผย ชื่อ Dirty Wrap ทำให้ผู้ใช้ local ที่ไม่มีสิทธิ์พิเศษได้ root บนระบบที่ได้รับผลกระทบ นักวิจัยความปลอดภัย Juan Agustin Niccolini ผู้ปล่อย exploit นี้ยังใช้มัน escape จาก Docker container ไปยัง host ภายใต้เงื่อนไขบางประการ ช่องโหว่นี้ตามหมายเลข CVE-2026-145930 และอยู่ใน kTLS ส่วนของ kernel ที่จัดการการเข้ารหัส TLS สำหรับโปรแกรม; โค้ดที่มีช่องโหว่ย้อนกลับไปถึง ธันวาคม 2018 โปรเจกต์ kernel เผยแพร่ CVE นี้หลังจากการแก้ไขถึง stable kernel ที่รองรับทั้งหมดสัปดาห์นี้ และตอนนี้มี exploit สาธารณะแล้ว

## Dirty Wrap ทำงานอย่างไร

การถึง root แบบนี้ต้องการผู้โจมตีที่รันโค้ดบนเครื่องได้อยู่แล้ว มันจึงไม่ใช่การโจมตีระยะไกล บั๊กนี้สำคัญที่สุดตรงที่คนที่ไม่ได้ไว้ใจได้ทั้งหมดสามารถรันโค้ดได้: เซิร์ฟเวอร์ที่ใช้ร่วมกัน build runner และ host ที่อยู่เบื้องหลัง container และ Kubernetes node ยังไม่มีรายงานการโจมตีที่ใช้มันในแหล่งสาธารณะ ณ วันเผยแพร่

Niccolini รายงานว่า exploit นี้ได้ root บน Linux distribution หลักหกตระกูลในการตั้งค่าเริ่มต้น รวมถึง Ubuntu, Debian, Red Hat Enterprise Linux และ Fedora เขาประเมินความเสี่ยงของ container ไว้ว่า "host root อย่างมากและการเคลื่อนที่ขวางระหว่าง container อย่างน้อย" การ escape ทำงานเฉพาะที่ host โหลดโมดูล kTLS ไว้แล้วเท่านั้น เขาได้ root ของ host จาก default Docker container ที่ไม่มีการเพิ่มสิทธิ์บน Ubuntu 22.04 และ 24.04

kTLS ทำให้โปรแกรมส่งการเข้ารหัส TLS ของมันให้ kernel ได้ ตามการวิเคราะห์ทางเทคนิคของ Niccolini ช่องโหว่นี้ทำให้โปรแกรมที่สามารถอ่านไฟล์ได้อย่างเดียวสั่งให้ kernel เขียนทับ page cache ของไฟล์นั้น ซึ่งคือสำเนาใน memory ที่ใช้ร่วมกันที่ทุกโปรแกรมอ่านและรันจากมัน

การเขียนทับสำเนาที่ cache ของ /bin/su ซึ่งรันเป็น root เปลี่ยนการใช้ su ครั้งต่อไปให้กลายเป็น root shell การเปลี่ยนแปลงเป็นแค่ใน memory: ไฟล์บนดิสก์ไม่ถูกแตะต้อง การ reboot หรือการล้าง cache คืนค่า su เดิมกลับคืน และการตรวจสอบความสมบูรณ์บนดิสก์จะมองไม่เห็นมัน

ปัญหาที่เกี่ยวข้องกันในโค้ด kTLS ชุดเดียวกัน ตามหมายเลข CVE-2024-0646 แก้ไขเมื่อ มกราคม 2024 ถูก patch ในลักษณะที่ทิ้งช่องโหว่ที่ลึกกว่าไว้ patch สาธารณะของ kernel ถูกโพสต์เริ่มตั้งแต่ 30 ตุลาคม บั๊กนี้จึงไม่ได้ซ่อนอยู่เป็นแปดปี Niccolini เขียนการแก้ไขนี้ ส่วน Kyle Zeng และ Eddy Tsalolikhin ต่างรายงานบั๊กนี้ และเขาบอกว่าเขาพบมันระหว่าง audit ที่มีการช่วยของ large language model

## การ patch และการป้องกัน

การแก้ไขถูกปล่อยใน stable release สัปดาห์นี้: 6.1.195, 6.6.165, 6.12.122, 6.18.68 และ 7.3.9 เมื่อ 14 ธันวาคม และการแก้ไข mainline อยู่ใน 7.4-rc6 เมื่อ 6 ธันวาคม

บันทึก CVE ระบุ kernel ทุกตัวตั้งแต่ 4.20 ถึงเวอร์ชันที่แก้ไขว่าได้รับผลกระทบ แม้การเปิดรับจะขึ้นกับ build ของเครื่องและโค้ดที่ backport มาด้วย; RHEL 8.10 ส่งมาพร้อม kernel 4.18 ที่มีโค้ดช่องโหว่ backport มาด้วย และ exploit ใช้ได้กับมัน

Debian tracker แสดงการแก้ไขใน branch unstable และ security update ของ trixie ขณะที่ package ของ bookworm ยังถูกทำเครื่องหมายว่าช่องโหว่ ณ วันเผยแพร่ Red Hat ให้คะแนนช่องโหว่นี้ระดับ Important พร้อมคะแนนเบื้องต้น 7.8 และยังไม่ได้ระบุ package ที่แก้ไขไว้เมื่อการรายงานเผยแพร่; Ubuntu ยังไม่ได้เผยแพร่หน้า CVE

จนกว่าจะติดตั้ง kernel ที่แก้ไขแล้ว คำแนะนำของนักวิจัยคือหยุดโมดูล kTLS ไม่ให้โหลดด้วย configuration entry แล้ว unload มัน blacklist เพียงอย่างเดียวไม่เพียงพอ เพราะโมดูล bonding ดึงโมดูลนี้เข้าไป และการจำกัด unprivileged user namespaces ไม่ช่วยบน host ที่โหลด kTLS เอง การบล็อกนี้ยังปิด kernel TLS สำหรับโปรแกรมที่พึ่งพา มันด้วย ดังนั้นการ patch จึงเป็นการแก้ไขที่ดีกว่าเมื่อมีให้ใช้

## แหล่งข้อมูล

- [The Hacker News: New Linux 'Dirty Wrap' Exploit Lets Unprivileged Users Gain Root Across Major Distributions (Swati Khandelwal, 16 ธันวาคม 2026)](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลรายงาน รวมถึงตารางเวอร์ชันที่แก้ไข สถานะแพตช์ของแต่ละ distribution และคำสั่ง การป้องกัน
- [การวิเคราะห์ทางเทคนิค Dirty Wrap โดย Juan Agustin Niccolini (agus.red, เปิดเผย 16 ธันวาคม 2026)](https://agus.red/DirtyWrap): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลัก รวมถึงกลไก เมทริกซ์การทดสอบ ไทม์ไลน์การแก้ไข และเครดิต
- [การเปิดเผยบน oss-sec: CVE-2026-145930 "Dirty Wrap": Linux privilege escalation on every kernel from v4.20 (2018) to v7.4-rc6 (Juan Agustin Niccolini, 16 ธันวาคม 2026)](https://seclists.org/oss-sec/2026/q4/1214): ดึงมาตรวจฉบับเต็มแล้ว; การประกาศสาธารณะหลัก รวมถึงสรุปผลกระทบและหมายเหตุการป้องกัน
- [Kernel fix commit 80a141905909](https://github.com/torvalds/linux/commit/80a141905909ae1f46938180e7fb8c7291363c9a), [บันทึก CVE-2026-145930](https://www.cve.org/CVERecord?id=CVE-2026-145930), [Debian security tracker](https://security-tracker.debian.org/tracker/CVE-2026-145930) และ [ประกาศ linux-cve-announce](https://lore.kernel.org/linux-cve-announce/2026121619-CVE-2026-145930-41d3@gregkh/): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
