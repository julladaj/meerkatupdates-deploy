---
title: "แบ็กดอร์ Rust ตัวใหม่ชื่อ SUOMIRAT แพร่ผ่านหน้าล่อ ClickFix บนเว็บ WordPress ที่ถูกเจาะ พร้อมโมดูลหนอน"
date: 2026-12-19T00:45:31+07:00
lastmod: 2026-12-19T00:45:31+07:00
categories: ["เทคโนโลยี"]
tags: ["SUOMIRAT", "ClickFix", "KongTuke", "Rust malware", "worm", "WordPress", "Elastic Security Labs", "REF1732"]
description: "Elastic Security Labs รายงานถึง SUOMIRAT แบ็กดอร์ที่เขียนด้วยภาษา Rust ตัวใหม่ ซึ่งถูกส่งผ่านหน้าล่อ social engineering แบบ ClickFix ที่ระบบกระจายทราฟฟิก KongTuke เสิร์ฟจากเว็บ WordPress ที่ถูกเจาะ มัลแวร์มาในรูป loader DLL ที่ถอดรหัส ถอดอัด และ map เอเจนต์ Rust ที่ฝังไว้ใน memory โดยตัวอย่างที่ตรวจพบใช้ ไบนารีของ Embarcadero ที่ลงลายมือชื่อถูกต้องเป็น host Elastic ติดตามกิจกรรมนี้ภายใต้ชื่อ REF1732 และระบุว่าตระกูลนี้วิวัฒนาการไปจากรุ่นที่ Palo Alto Networks Unit 42 บันทึกไว้ครั้งแรกในสิงหาคม 2026 โดยเพิ่มโมดูลหนอน framework จัดการ persistence และส่วนตรวจสอบ Node.js ที่เชื่อมโยงกับตระกูล NodeSnake และ Interlock RAT"
summary: "หลังจาก Elastic ลงทะเบียน sinkhole โดเมนสามโดเมนที่สร้างด้วย DGA เมื่อ 1 ธันวาคม 2026 บริษัทตรวจพบ beacon traffic จาก IP ไม่ซ้ำ 170 รายการใน 10 ประเทศ โดยสหรัฐฯ และแคนาดาคิดเป็น 79 และ 14 เปอร์เซ็นต์ของเหยื่อ โมดูลหนอนซึ่ง Elastic ระบุว่าผู้โจมตีสั่งการเองไม่ใช่ทำงานอัตโนมัติ ทำการสำรวจเครือข่าย enumerate โฮสต์ที่เข้าถึงได้ผ่าน SMB stage payload บน share ที่เขียนได้ และแก้สคริปต์ที่มีส่วนขยายตรงกันเพื่อให้เรียกมัลแวร์ นักวิจัยของ Elastic ระบุว่าโดเมนส่ง payload ของ KongTuke และโดเมน C2 ที่ DGA สร้างของ SUOMIRAT ใช้ scheme การสร้างแบบเดียวกัน ซึ่งชี้ว่าผู้ควบคุมคนเดียวคุมทั้งสองชั้น และการ sinkhole รบกวนทั้งการส่ง payload ใหม่และเซสชันเดิมในครั้งเดียว"
images: ["images/suomirat-clickfix-rust-backdoor-480.webp", "images/suomirat-clickfix-rust-backdoor-800.webp", "images/suomirat-clickfix-rust-backdoor-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก The Hacker News ดัดแปลงโดยเพิ่มหัวข้อภาษาไทย"
  credit: "ภาพต้นฉบับ: The Hacker News; ดัดแปลงโดย meerkatupdates (เพิ่มแถบหัวข้อภาษาไทย); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ดัดแปลงจากภาพต้นฉบับของ The Hacker News: เพิ่มแถบข้อความหัวข้อภาษาไทยด้านล่าง ไม่เปลี่ยนเนื้อหาภาพส่วนอื่น ย่อขนาดและแปลงเป็น WebP"
  source: "https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html"
---

แบ็กดอร์ที่เขียนด้วยภาษา Rust ตัวใหม่ชื่อ SUOMIRAT ถูกเผยแพร่ผ่านหน้าล่อ social engineering แบบ ClickFix ที่เสิร์ฟบนเว็บ WordPress ที่ถูกเจาะ ตามรายงานเทคนิคของนักวิจัย Elastic Security Labs Daniel Stepanic และ Jia Yu Chan ที่แบ่งปันกับ The Hacker News เมื่อ 18 ธันวาคม 2026 Elastic ตาม campaign นี้ภายใต้ชื่อ REF1732 และบรรยาย SUOMIRAT เป็นวิวัฒนาการของมัลแวร์ที่ Palo Alto Networks Unit 42 บันทึกไว้ครั้งแรกในสิงหาคม 2026

## โซ่การติดเชื้อมาอย่างไร

ตัวส่งคือ KongTuke ระบบกระจายทราฟฟิกที่ fingerprint ผู้เข้าชมแต่ละรายของเว็บที่ติดเชื้อมาก่อนจะแสดง element ของ ClickFix คือหน้ายืนยันหรือหน้า error ปลอมที่สั่งให้ผู้เข้าชม paste และรันคำสั่ง ตามงานวิจัยของ K.K. Bourdakos ที่อ้างในรายงาน เว็บ WordPress เหล่านี้ถูกเจาะผ่าน supply chain attack ที่แก้ไฟล์ JavaScript ที่เสิร์ฟโดย widget provider ที่เชื่อถือได้ หากผู้เข้าชม login เป็น WordPress administrator โค้ดที่ inject จะ abuse สิทธิ์นั้นติดตั้งปลั๊กอินที่เป็นอันตรายชื่อ "wmedia-optimizer" ที่ persist และซ่อนจากเจ้าของเว็บ

คำสั่ง paste-and-run ดึง bootstrap script มาซึ่งดาวน์โหลดไฟล์สองไฟล์ด้วย curl: executable ที่ลงลายมือชื่อถูกต้องและไม่เป็นอันตรายใช้เป็น host และ payload ของ SUOMIRAT ตัวอย่างที่ตรวจพบใช้ ไบนารีของ Embarcadero ที่ลงลายมือชื่อถูกต้องเป็น host และมัลแวร์ลบ Mark-of-the-Web download flag เพื่อลอดการตรวจจับอย่าง SmartScreen ตัว SUOMIRAT เองคือ loader DLL ที่ถอดรหัส ถอดอัด และ map เอเจนต์ Rust ที่ฝังไว้ใน memory

## SUOMIRAT ทำอะไรได้

เมื่อรัน เอเจนต์จะ fingerprint โฮสต์และสื่อสารกับเซิร์ฟเวอร์สั่งการด้วย WinHTTP ดึง task มาทำ เช่น รันคำสั่ง PowerShell การดำเนินการไฟล์ การถ่ายภาพหน้าจอ และ Beacon Object Files สมรรถนะสองอย่างเด่นคือ โมดูลหนอนที่ทำการสำรวจเครือข่าย enumerate โฮสต์ที่เข้าถึงได้ผ่าน SMB ทำ Active Directory discovery stage payload บน share ที่เขียนได้ และแก้สคริปต์ที่มีส่วนขยายอย่าง .bat .cmd .ps1 .vbs .js และ .jse ให้เรียกมัลแวร์ และ framework persistence ที่คำสั่ง scan install และ remove ครอบคลุม registry run keys scheduled tasks startup folders Group Policy scripts และสคริปต์ logon ของเครือข่าย

Elastic ระบุว่าหนอนถูกสั่งการโดย operator ผ่าน task เฉพาะไม่ใช่ทำงานอัตโนมัติตอนติดเชื้อมัลแวร์ และเรียกสมรรถนะนี้เป็นสิ่งที่ไม่ค่อยพบใน commodity malware แบ็กดอร์ยังตรวจสอบ process ที่รันอยู่สำหรับ implant ที่เชื่อมโยงกับ NodeSnake และ Interlock RAT สองตระกูลที่เชื่อมโยงกับ extortion actor ที่ IBM X-Force ติดตามภายใต้ชื่อ Hive0163 และหลักฐาน sandbox เชื่อมโซ่นี้ไปหา MINTSLOADER ต่อซึ่งเป็น loader ที่เคยส่ง GhostWeaver และ StealC

## การ sinkhole โดเมน

SUOMIRAT ใช้ domain generation algorithm ที่กำหนดได้ ผลิตโดเมน C2 candidate สองโดเมนต่อช่วงสองวัน Elastic ลงทะเบียนสามโดเมนนั้นเป็น sinkhole ตั้งแต่ 1 ธันวาคม 2026 และในช่วงสองสัปดาห์ถัดมาตรวจพบ beacon traffic จาก IP ไม่ซ้ำ 170 รายการใน 10 ประเทศ แคนาดา จีน โคลอมเบีย ฝรั่งเศส เยอรมนี อินโดนีเซีย สวีเดน สวิตเซอร์แลนด์ สหราชอาณาจักร และสหรัฐฯ สหรัฐฯ และแคนาดาคิดเป็น 79 และ 14 เปอร์เซ็นต์ของเหยื่อ ครอบคลุมการศึกษา รัฐบาล บรอดแบนด์บ้าน telecom และ cloud services

ข้อค้นพบที่น่าสนใจ: โดเมนส่ง payload ของ KongTuke และโดเมน C2 ที่ DGA สร้างของ SUOMIRAT ใช้ scheme การสร้างแบบเดียวกัน Stepanic ระบุว่าความทับซ้อนนี้ "ชี้ว่า operator คนเดียวควบคุมทั้งชั้นส่งและแบ็กดอร์ ไม่ใช่ model ของ initial access broker แบบดั้งเดิมที่ขายการเข้าถึงให้คนละฝ่าย" และการ sinkhole โดเมนนั้นรบกวนทั้งการส่ง payload ใหม่และเซสชัน C2 เดิมพร้อมกัน และหน้าล่อ ClickFix หายไปจากเว็บที่เฝ้าระวังในช่วงเวลาเดียวกัน

## ข้อควรระวัง

- Elastic ยังไม่พบใน telemetry ว่าโมดูลหนอนถูกใช้ในสนามจริงจนถึงปัจจุบัน การมีอยู่ของสมรรถนะนี้ชี้เจตนาจะขยายการติดเชื้อมัลแวร์ในเครือข่าย
- เอกสารของ Unit 42 เมื่อสิงหาคม 2026 ครอบคลุมเวอร์ชันแรกที่ส่งผ่าน ไบนารี Mozilla Firefox ที่ลงลายมือชื่อถูกต้อง Elastic ตามชั้นส่งนั้นภายใต้ชื่อ KongTuke และตามแบ็กดอร์ชื่อ SUOMIRAT โดยทั้งสองมี environment variables mutex prefix และ endpoint ร่วมกัน
- ตัวเลขเหยื่อมาจากการสังเกต sinkhole ของ Elastic และครอบคลุมเฉพาะโดเมนที่บริษัทลงทะเบียน ไม่ใช่ทั้ง campaign

## แหล่งข้อมูล

- [Elastic Security Labs: SUOMIRAT: Meet the Rust backdoor distributed via KongTuke with worm capabilities](https://www.elastic.co/security-labs/threat-command/suomirat-rust-backdoor-clickfix-kongtuke): ดึงมาตรวจฉบับเต็มแล้ว; 18 ธันวาคม 2026 โดย Daniel Stepanic และ Jia Yu Chan; แหล่งข้อมูลต้นทางสำหรับสถาปัตยกรรม โซ่การส่งประเภท task โมดูลหนอนและ persistence scheme ของ DGA ผล sinkhole และ IOC
- [The Hacker News: New Rust-Based SUOMIRAT Backdoor With Worming Capabilities Deployed via ClickFix Attacks](https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html): ดึงมาตรวจฉบับเต็มแล้ว; 18 ธันวาคม 2026 โดย Ravie Lakshmanan; รายงานของ THN เกี่ยวกับข้อค้นพบของ Elastic รวมถึงคำพูดของ Stepanic และตัวเลข 170 IP จาก sinkhole
- [Palo Alto Networks Unit 42 timely threat intel: ClickFix Campaign Abuses Mozilla Firefox Binary](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-08-12-ClickFix-Campaign-Abuses-Mozilla-Firefox-Binary.txt): 12 สิงหาคม 2026; เอกสารเวอร์ชันแรกที่ลิงก์จากรายงานทั้งสอง
- [K.K. Bourdakos: Supply Chain ClickFix: Rotating C2 WordPress Backdoor](https://kbourdakos.gr/articles/supply-chain-clickfix-rotating-c2-wordpress-backdoor.html): ตุลาคม 2026; งานวิจัย supply chain ของ WordPress ที่อ้างในรายงานของ Elastic; ผ่าน index ในรันนี้
- [Ohey: KongTuke Canada dry ClickFix](https://ohey.ca/research/kongtuke-canada-dry-clickfix/); งานวิจัยการส่งของ KongTuke ที่อ้างในรายงานของ Elastic; ผ่าน index ในรันนี้

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 19 ธันวาคม 2026 · อัพเดตล่าสุด: 19 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
