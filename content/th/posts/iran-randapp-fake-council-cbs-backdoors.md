---
title: "กลุ่มที่สงสัยว่าเชื่อมโยงกับอิหร่านใช้หน้า Atlantic Council และ CBS News ปลอมเพื่อส่ง backdoor ไปยัง macOS และ Windows ตามการค้นพบของ Iru"
date: 2026-12-18T18:37:38+07:00
lastmod: 2026-12-18T18:37:38+07:00
draft: false
images: ["images/iran-randapp-fake-council-cbs-backdoors-480.webp", "images/iran-randapp-fake-council-cbs-backdoors-800.webp", "images/iran-randapp-fake-council-cbs-backdoors-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวจาก The Hacker News ดัดแปลงโดยเพิ่มหัวข้อภาษาไทย"
  credit: "ภาพต้นฉบับ: The Hacker News; ดัดแปลงโดย meerkatupdates (เพิ่มแถบหัวข้อภาษาไทย); license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ดัดแปลงจากภาพต้นฉบับของ The Hacker News: เพิ่มแถบข้อความหัวข้อภาษาไทยด้านล่าง ไม่เปลี่ยนเนื้อหาภาพส่วนอื่น ย่อขนาดและแปลงเป็น WebP"
  source: "https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html"
categories: ["เทคโนโลยี"]
tags: ["Iru", "DotNetAgent", "RandApp", "ClickFix", ".NET NativeAOT", "cyber espionage", "Iran", "Atlantic Council", "CBS News", "macOS", "Windows"]
description: "แคมเปญข่าวกรองไซเบอร์ที่สงสัยว่าเชื่อมโยงกับอิหร่านใช้หน้า Atlantic Council และ CBS News ปลอมเพื่อส่ง backdoor ไปยัง macOS และ Windows ให้กลุ่มคนในชุมชนนโยบายต่างประเทศสหรัฐฯ ตามการค้นพบใหม่จากบริษัทความปลอดภัย Iru ที่ The Hacker News รายงานเมื่อ 18 ธันวาคม Iru ตามติดกิจกรรมนี้ภายใต้ชื่อ RandApp campaign และยังไม่ระบุผู้รับหรือเหยื่อได้เลย ณ วันที่ 14 ธันวาคม การเชื่อมโยงกับรัฐอิหร่านประเมินความเชื่อมั่นระดับปานกลาง และการมุ่งเป้าที่นักวิจัยของ think tank เจ้าหน้าที่เก่าและผู้เชี่ยวชาญภายนอกประเมินระดับความเชื่อมั่นสูง"
summary: "พอร์ทัล Atlantic Council ปลอมแสดงการตรวจสอบ Cloudflare ปลอมในแบบ ClickFix ที่บอกผู้ใช้งาน Mac ให้วางคำสั่งใน Terminal คำสั่งนั้นดาวน์โหลด RandApp และติดตั้ง DotNetAgent backdoor ที่สร้างด้วย .NET NativeAOT เป็น LaunchAgent แฝงตัวเป็นตัวตรวจอัปเดต หน้าเหยื่อล่อเดียวกันส่ง backdoor C++ แยกต่างหากชื่อ umpdc.dll ให้ผู้ใช้งาน Windows ที่ไม่ใช้โค้ดร่วมกับ DotNetAgent แต่ทำหน้าที่ 4 อย่าง ควบคุมและ Command อย่างเดียวกับ DotNetAgent ตัว classifier ของ Iru ตรวจจับ build เดือนธันวาคมเมื่อ 8 ธันวาคม และเครื่องตรวจไวรัส 0 จาก 59 ตัวบน VirusTotal ตรวจพบมัน ณ วันที่ 10 ธันวาคม"
---

กลุ่มที่สงสัยว่าเชื่อมโยงกับอิหร่านใช้หน้า Atlantic Council และ CBS News ปลอมเพื่อส่ง backdoor ไปยัง macOS และ Windows ให้กลุ่มคนในชุมชนนโยบายต่างประเทศสหรัฐฯ ตามการค้นพบใหม่จากบริษัทความปลอดภัย Iru ที่ The Hacker News รายงานเมื่อ 18 ธันวาคม Iru ตามติดกิจกรรมนี้ภายใต้ชื่อ RandApp campaign ตามชื่อของไฟล์ดาวน์โหลด macOS ที่เว็บไซต์เหล่านี้ส่ง และยังไม่ระบุผู้รับหรือเหยื่อได้เลย ณ วันที่ 14 ธันวาคม

## เหยื่อล่อ การตรวจสอบ Cloudflare ปลอมและแบบฟอร์มเชิญแขกรับเชิญ

แคมเปญนี้ใช้ธีมเชิญสองแบบบนเว็บไซต์ปลอม พอร์ทัลประชุมบน subdomain ของ atlanticcouncil[.]co ซึ่งผู้กระทำลงทะเบียน มีชื่อ Atlantic Council และหน้าหนึ่งบน cbsnews[.]date เลียนแบบแบบฟอร์มเชิญแขกรับเชิญแบบที่รายการข่าวส่งให้ผู้เชี่ยวชาญภายนอก ผู้กระทำลงทะเบียนโดเมนเหล่านั้น และ Iru ไม่พบหลักฐานว่าระบบของ Atlantic Council CBS News หรือ RAND Corporation พัวพัน

พอร์ทัล Atlantic Council ปลอมแสดงสำเนาหน้าการทดสอบของ Cloudflare ที่มีชื่อ "Just a moment..." หน้าเป็นตามแบบ ClickFix คือขั้นตอนการตรวจสอบปลอมที่บอกให้ผู้เยี่ยมชมวางและรันคำสั่งที่หน้าคัดลอกไปให้ใน clipboard บน Mac clipboard มีคำสั่ง curl ที่บันทึกไฟล์ดาวน์โหลด RandApp เป็น ~/app รัน chmod +x บนมันและรันมัน แล้วขอยืนยันบน path ที่ port 7443 บน Windows หน้าจัดเก็บไฟล์ payload สี่ไฟล์ใน private file storage ของเบราว์เซอร์ก่อนผู้เยี่ยมชมวางอะไร และคำสั่งที่คัดลอกจะรันไฟล์หนึ่งในนั้นด้วย PowerShell

Iru ประเมินด้วยความเชื่อมั่นสูงว่าแคมเปญนี้มุ่งเป้าที่ชุมชนนโยบายต่างประเทศสหรัฐฯ และผู้เชี่ยวชาญรอบ ๆ เพราะโดเมนเหยื่อล่อและโดเมนควบคุมและ Command ของ build ทั้งสองชื่อตั้งอยู่สถาบันนโยบาย สื่อข่าวหรือการเมือง และเหยื่อล่อเลียนแบบขั้นตอนการประชุมและนัดหมายแขกของผู้เชี่ยวชาญที่ทำงานนี้ "โครงสร้างพื้นฐานเดือนกรกฎาคมและเดือนธันวาคมชี้ไปยังผู้ฟังคนเดิม" Cristian Molina นักวิจัยความปลอดภัยของ Iru บอก "เหยื่อล่อทั้งสองเลียนแบบขั้นตอนการประชุมและนัดหมายแขก ที่ผู้เชี่ยวชาญเหล่านี้ทำตามในงานของพวกเขา ซึ่งแคมเปญสายข่าวที่บันทึกไว้ใช้มาตั้งแต่ปี 2021"

## backdoor macOS DotNetAgent

ไฟล์ดาวน์โหลด RandApp ติดตั้ง DotNetAgent backdoor ที่เขียนด้วย C# และคอมไพล์ด้วย .NET NativeAOT ซึ่งคอมไพล์โปรแกรมเป็น native executable ที่ไม่เก็บ .NET intermediate language ไว้ Decompiler มาตรฐานอย่าง ILSpy เปิดมันไม่ได้ และนักวิเคราะห์ต้อง reverse มันในฐานะ native code Check Point Research บันทึก format เดียวกันในโมดูล Windows จากกิจกรรมแยกต่างหากในกรกฎาคม 2026

เมื่อรัน DotNetAgent ตรวจว่าติดตั้งแล้วหรือยัง คัดลอกตัวเองเข้าโฟลเดอร์ update-checker ใต้ Application Support ทำให้สำเนา runnable และเขียน LaunchAgent plist ที่รันมันทุก 300 วินาที มันติดตั้งตัวเองเป็น com.updatechecker.myrandapp แฝงตัวเป็นตัวตรวจอัปเดต backdoor รอสุ่ม 60 ถึง 120 วินาทีก่อนแต่ละรอบ poll เซิร์ฟเวอร์ควบคุมและ Command และ C2 สามารถมอบสามการกระทำให้มัน คำสั่ง shell ที่รันผ่าน /bin/bash การดาวน์โหลดไฟล์ไปที่ path ที่ผู้กระทำชื่อ และอัปโหลดไฟล์จาก Mac

DotNetAgent เก็บโดเมน C2 และ HTTP headers ของมันเป็นเมทริกซ์ของจำนวนเต็ม 64 bit ที่ตัวถอดรหัสประกอบขึ้นใหม่เมื่อรัน ดังนั้น string scan ของไฟล์ไม่พบทั้งโดเมน C2 และ Firefox User-Agent โดเมน C2 ของ build เดือนธันวาคมถอดรหัสจาก entry politicsurvey[.]com ในตารางตัวชี้วัดของ Iru และของ build เดือนกรกฎาคมจาก politicrand[.]org เมื่อ poll ไม่ได้รับการตอบกลับ backdoor ข้ามไปยังชื่อสำรองที่ขึ้นต้นด้วยตัวอักษรจาก a ถึง d ต่อ build ทั้งแปดชื่อสำรองยังไม่ได้ลงทะเบียน ณ วันที่ 11 ธันวาคม client ของ poll ส่ง header ที่อ้าง Firefox 120 บน Windows 10 ขณะจับคู่ Firefox/120.0 กับ rv:109.0 ซึ่ง Firefox มาตรฐานไม่ส่ง และ callback การตรวจสอบใบรับรองของมันยอมรับใบรับรองลงนามเองใน lab ของ Iru

## คู่ขนาน Windows umpdc.dll

หน้าเหยื่อล่อเดียวกันส่ง backdoor แยกต่างหากให้ผู้ใช้ Windows ชื่อ umpdc.dll เขียนด้วย C++ native มันไม่ใช้โค้ดร่วมกับ DotNetAgent และใช้ wire format ต่างกัน แต่ path การควบคุมและ Command สี่ path ของมันทำหน้าที่สี่อย่างเดียวกับ path /edr/ ของ DotNetAgent คือรับงาน ส่งผลลัพธ์คำสั่ง ดาวน์โหลดไฟล์และอัปโหลดไฟล์ ความตรงกันนี้ชี้ว่าผู้กระทำสร้าง client ทั้งสองต่อ server design เดียว Iru บอก

การวิเคราะห์ static แสดง stager ของ Windows ตั้งค่า COM hijack ที่ helper ของมันลงทะเบียน scheduled task ชื่อ "Check System Updates" ตั้งค่าให้เริ่มสำเนา DataExchangeHost.exe ซึ่งเป็นคอมโพเนนต์ Windows ที่ถูกต้องจากโฟลเดอร์ของ backdoor ทุก 5 วินาที การวางตำแหน่งชี้ DLL side-loading ซึ่ง Iru ยืนยันไม่ได้ ไฟล์ที่มันจัดเก็บผ่าน private storage ของเบราว์เซอร์รวม file2.t aa.b comdll.b และ wsmsvc.b และการจับคู่ตามขนาดของ Iru ชี้ว่า wsmsvc.b น่าจะพา umpdc.dll ด้วยแม้ VirusTotal ไม่เก็บสำเนาของไฟล์นั้น

## การระบุที่มาและไทม์ไลน์

Iru ประเมิน cluster ของแคมเปญด้วยความเชื่อมั่นสูงและการเชื่อมโยงกับรัฐอิหร่านด้วยความเชื่อมั่นปานกลาง การเชื่อมโยงอิหร่านตั้งอยู่บนสาม pattern ที่เผยแพร่แล้วที่แคมเปญนี้ตรงสามอย่าง Proofpoint และ Mandiant บันทึกไว้ว่ากลุ่มอิหร่านส่งคำเชิญงานและประชุมปลอมให้ผู้เชี่ยวชาญนโยบายต่างประเทศตั้งแต่ปี 2021 Proofpoint บันทึกกลุ่มที่เชื่อมโยงรัฐอิหร่านใช้การส่ง clipboard prompt ในปลายปี 2024 และ Check Point Research บันทึก build NativeAOT จาก actor ที่เชื่อมโยงอิหร่านในกรกฎาคม 2026 แต่ละรายงานครอบคลุมกิจกรรมแยกต่างหาก และ Iru ไม่ได้ระบุชื่อกลุ่มนี้

ไทม์ไลน์เปิดด้วยการลงทะเบียนโดเมน C2 เดือนกรกฎาคมเมื่อ 17 กุมภาพันธ์ 2026 ไม่กี่วันก่อนการโจมตีอิหร่านของสหรัฐฯ-Israel Iru หมายเหตุว่าวันที่เหล่านั้นแค่แสดงว่าโดเมนปรากฏไม่ได้แสดงว่าเมื่อใดเป้าหมายถูกเข้าหา cbsnews[.]date ตามมาเมื่อ 20 พฤษภาคม และ VirusTotal บันทึก build RandApp แห่งแรกที่ถูกดาวน์โหลดจากมันเมื่อ 5 กรกฎาคม พอร์ทัล Atlantic Council ปลอมถูกเก็บโดย VirusTotal เมื่อ 13 สิงหาคม โดเมน Atlantic Council ปลอมที่สองตามมาในกันยายน และ classifier malware machine learning ของ Iru ตรวจจับ build DotNetAgent เดือนธันวาคมเมื่อ 8 ธันวาคม เมื่อเครื่องตรวจไวรัส 0 จาก 59 ตัวบน VirusTotal ตรวจพบมัน ณ วันที่ 10 ธันวาคม

## ข้อควรระวัง

ยังไม่มีการระบุผู้รับหรือเหยื่อที่ยืนยันได้ ดังนั้นการประเมินเป้าหมายบรรยายว่าแคมเปญนี้สร้างมาเพื่อถึงใคร ไม่ใช่ใครถูกแตะ การเชื่อมโยงอิหร่านเป็นความเชื่อมั่นปานกลาง และ threat intelligence enrichment ของบุคคลที่สามที่ระบุที่มาของแคมเปญนี้กับ cluster ที่รัฐอิหร่านสนับสนุนไม่ได้ถูกใช้เพื่อเพิ่มระดับความเชื่อมั่นนั้น รายละเอียด Windows chain มาจากการวิเคราะห์ static และรัน sandbox ของ VirusTotal ไม่ใช่การรันใน lab และการจับคู่ wsmsvc.b กับ umpdc.dll ตั้งอยู่บนขนาดไฟล์เท่านั้น สถาปัตยกรรมของ backdoor ซึ่งไม่มีส่วนเก็บข้อมูล built-in ชี้ถึงการเข้าถึงค้างเพื่อรันคำสั่งและ payload ตามใจไม่ใช่เครื่องมือขโมยครั้งเดียว

## แหล่งข้อมูล

- [Iru blog: Iranian espionage campaign uses fake Atlantic Council and CBS News pages to stage macOS and Windows backdoors](https://www.iru.com/blog/randapp-iranian-espionage-campaign): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลักโดย Cristian Molina ลงวันที่ 17 ธันวาคม 2026 รวมถึง executive summary, key findings, threat actor profile, การระบุที่มาและความเชื่อมั่น, ไทม์ไลน์, ข้อสังเกตการส่งและการรัน, โปรโตคอล Command, คู่ขนาน Windows, การป้องกัน รายละเอียดตัวอย่างและตารางตัวชี้วัดทั้งหมด
- [The Hacker News: Suspected Iranian Hackers Use Fake Atlantic Council and CBS News Sites to Deliver Backdoors](https://thehackernews.com/2026/12/suspected-iranian-hackers-use-fake.html): ดึงมาตรวจฉบับเต็มแล้ว; รายงานวันที่ 18 ธันวาคม 2026 โดย Ravie Lakshmanan รวมถึงคำพูดของ Molina และสรุปการส่งแบบ ClickFix

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
