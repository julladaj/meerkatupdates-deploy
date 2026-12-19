---
title: "Backdoor ใหม่ชื่อ Pendlock ที่เขียนด้วย Rust ทำงานเฉพาะบนคอมพิวเตอร์ที่ผู้โจมตีอนุมัติ"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/pendlock-rust-backdoor-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"New Pendlock backdoor written in Rust runs only on attacker-approved computers\" (source file rust-malware.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/new-pendlock-rust-backdoor-runs-only-on.html"
categories: ["เทคโนโลยี"]
tags: ["Pendlock", "Rust", "backdoor", "Bitdefender", "environmental keying", "OpsAgent", "AuditTeam", "AhsayCBS"]
description: "ทีมนักวิจัยของ Bitdefender เผยรายละเอียด Pendlock backdoor ใหม่ที่เขียนด้วย Rust ซึ่งพบในการบุกรุกสองครั้งที่องค์กรในสหราชอาณาจักรและอิตาลี และจะส่ง implant หลักให้เฉพาะเครื่องที่ operator อนุมัติเท่านั้น การออกแบบนี้ทำให้ sandbox และการตรวจจับแบบ hash ใช้ไม่ได้ และ Pendlock เป็น Rust rewrite ของ OpsAgent toolkit ที่ Kaspersky เชื่อมโยงกับกลุ่ม extortion ชื่อ AuditTeam"
summary: "Bitdefender ระบุว่าพบ Pendlock เป็นครั้งแรกในตุลาคม 2026 stager ขนาดเล็กจะเก็บ fingerprint แล้วรออยู่จนกว่าเซิร์ฟเวอร์จะอนุมัติ เมื่อผ่านการอนุมัติเท่านั้นเครื่องจึงได้รับ implant หลักที่เข้ารหัสใหม่ด้วย key สดและล็อกกับชื่อคอมพิวเตอร์ที่ stager รายงาน สำเนาที่ไปเครื่องอื่นจะออกทันที ในสหราชอาณาจักรทุกการพยายามถูกบล็อก และในอิตาลี implant รันสำเร็จและนำไปสู่การพบเวอร์ชัน C++ เก่ากว่าและ RAT ชื่อ Orion"
---

Backdoor ใหม่ชื่อ Pendlock ที่เขียนด้วย Rust จะรันเฉพาะบนเครื่องที่ operator อนุมัติเท่านั้น ตามงานวิจัยที่เผยแพร่โดย Bitdefender ทีมพบมันในการบุกรุกสองครั้ง คือที่องค์กรในสหราชอาณาจักรและที่องค์กรในอิตาลี และพบมัลแวร์นี้เป็นครั้งแรกในตุลาคม 2026 การออกแบบนี้ทำให้ sandbox และการตรวจจับแบบ hash ไม่เคยเห็น payload เลย

## การอนุมัติก่อนส่ง payload

Pendlock มาในสองส่วน stager ขนาดเล็กที่เขียนด้วย Rust จะเก็บรายละเอียดของเครื่อง เช่น ชื่อคอมพิวเตอร์และชื่อ Active Directory domain เข้ารหัสพวกมันแล้วส่งไปยังเซิร์ฟเวอร์ command-and-control โดยปลอมตัวเป็นคำขอ initialization ของ cloud SDK เซิร์ฟเวอร์จะ hold เครื่องไว้ในสถานะ pending จนกว่า operator จะอนุมัติ ถ้าคำตอบเป็น denied stager จะออกและไม่มี payload ถูกปล่อย Bitdefender ดึง implant ออกจากเซิร์ฟเวอร์จริงภายใต้เงื่อนไขที่ควบคุมไว้ และระบุว่าความหน่วงหลายนาทีก่อนการปล่อยสอดคล้องกับการที่คนอนุมัติแต่ละคำขอ แต่ไม่สามารถตัดความเป็นไปได้ของความหน่วงอัตโนมัติ

เมื่อได้รับอนุมัติ implant จะมาถึงโดยถูกเข้ารหัสใหม่ด้วย key สุ่มใหม่ ดังนั้นสองดาวน์โหลดจะไม่มี file hash ตรงกัน และถูกล็อกไว้กับชื่อคอมพิวเตอร์ที่ stager รายงาน: implant จะเช็กชื่อนั้นตอนเริ่มรันและออกทันทีถ้าอยู่เครื่องอื่น loader ยังถูก key แยกกับชื่อ Active Directory DNS domain ของผู้ถูกโจมตี เป็นเทคนิคที่เรียกว่า environmental keying ใช้ค่าที่มีเฉพาะบนเครื่องเป้าหมายเพื่อจำกัดการรัน MITRE ระบุใน ATT&CK framework ของตัวเองว่า environmental keying ทำให้การตรวจจับ sandbox การ reverse engineering และการวิเคราะห์แบบ crowd-sourced ยากขึ้น

## มันรันที่ไหน และที่ใดไม่สำเร็จ

ในสหราชอาณาจักร endpoint security บล็อกทุกการพยายาม operator กลับมาด้วย loader build ที่สองภายในครึ่งชั่วโมง และ build ที่สามอีกเก้าวันต่อมา รวมสาม build ในเก้าวัน และ implant ไม่เคยรันที่นั่น คำสั่งที่เริ่มสายการโจมตีมาจากเครื่องอีกหนึ่งเครื่องภายในระบบที่รัน AhsayCBS ผลิตภัณฑ์สำรองข้อมูล ผู้ผลิต patch สองช่องโหว่ในผลิตภัณฑ์นั้นช่วงเดียวกันนั้น Bitdefender สนใจแต่ยืนยันไม่ได้ว่าถูกใช้เป็น entry point โดยไม่พบหลักฐานว่าผู้ผลิตหรือผลิตภัณฑ์นั้นพัวพันกับกิจกรรมนี้แต่อย่างใด

ในอิตาลี implant ที่เก่ากว่ารันสำเร็จ จากภายใน Windows Remote Management plugin host รหัสและโครงสร้างพื้นฐานเดียวกันนำนักวิจัยไปพบเวอร์ชัน C++ ที่เก่ากว่าของ toolkit และ Orion RAT ที่เขียนด้วย Go สำหรับ Linux ทั้งหมดรันจาก back end เดียวกัน Kaspersky เคยรายงาน toolkit C++ ชื่อ OpsAgent ในการโจมตีโดย AuditTeam กลุ่ม extortion ที่ข้อความเรียกค่าไถ่เรียกร้อง "Audit & Consulting fee" แลกกับรายงานช่องโหว่ Kaspersky ระบุว่า campaign นี้ประเมินว่าเริ่มตั้งแต่เดือนมกราคม 2026 และติดเชื้อองค์กรหลายสิบแห่งในรัสเซีย อิตาลี ฟิลิปปินส์ ฮ่องกง เซเนกัล ฟินแลนด์ และจีน

## Implant ทำอะไรได้

Pendlock รองรับ 40 คำสั่ง ครอบคลุม interactive shells การจัดการไฟล์ การถ่ายภาพหน้าจอ การเก็บ keystroke การขโมย clipboard การ inject รหัส การขโมย credential และการรันโปรแกรม .NET และ Windows executables ในหน่วยความจำ พร้อม peer-to-peer links เพื่อให้เครื่องที่ไม่มีอินเทอร์เน็ตควบคุมผ่านเครื่องอื่นได้ มันตัดการทำงาน Event Tracing for Windows และเรียก Windows kernel ผ่านคำสั่งข้างใน ntdll และไม่ได้ติดตั้ง persistence mechanism ของตัวเอง stager โหลด implant แบบ reflective จึงไม่ทิ้งไฟล์ไว้บนดิสก์ Bitdefender ไม่พบ ransomware หรือข้อความเรียกค่าไถ่บนผู้ถูกโจมตีทั้งสองแห่ง และไม่ระบุตัวผู้โจมตีว่าเป็นกลุ่มใด

## แหล่งข้อมูล

- [The Hacker News: New Pendlock Rust Backdoor Runs Only on Attacker-Approved Computers to Evade Detection (Ravie Lakshmanan, 16 ธันวาคม 2026)](https://thehackernews.com/2026/12/new-pendlock-rust-backdoor-runs-only-on.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งรายงานข่าว รวมถึงข้อมูลของ Kaspersky และ MITRE
- [Bitdefender Business Insights: Pendlock: A Rust Implant That Only Unlocks for Its Victim (Victor Vrabie, 15 ธันวาคม 2026)](https://businessinsights.bitdefender.com/pendlock-rust-implant-malware-research): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลหลัก รวมถึง approval gate สองล็อก ไทม์ไลน์สหราชอาณาจักรและอิตาลี และขีดจำกัดของการระบุตัว
- [Securelist: The forced audit: how AuditTeam's OpsAgent framework masks ransomware as consulting (Vladimir Nestor, 18 พฤศจิกายน 2026)](https://securelist.com/auditteam-opsagent-forced-audit/122031/): ดึงมาตรวจฉบับเต็มแล้ว; การเชื่อมโยงกับ OpsAgent และ AuditTeam ไทม์ไลน์ของ campaign และรายละเอียดโมดูล
- [MITRE ATT&CK: Environmental Keying (T1480.001)](https://attack.mitre.org/techniques/T1480/001/): ลิงก์จากบทความ; ไม่ได้ดึงมาตรวจ

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
