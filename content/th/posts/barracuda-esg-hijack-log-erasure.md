---
title: "Barracuda เผย ผู้โจมตีใช้ช่องโหว่ร้ายแรงตัวหนึ่งยึดอุปกรณ์ email security gateway จนได้ root ติดตั้งไฟล์ร้าย และลบ log"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/barracuda-esg-hijack-log-erasure-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Attackers exploited a critical Barracuda flaw to hijack email security gateways, gain root access, and erase logs, the company says\" (source file Barracuda.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html"
categories: ["เทคโนโลยี"]
tags: ["Barracuda", "Email Security Gateway", "CVE-2026-151754", "command injection", "email security", "Mandiant", "log erasure", "patching"]
description: "Barracuda บอกว่า ผู้โจมตีใช้ช่องโหว่ command injection ร้ายแรงในอุปกรณ์ Email Security Gateway (ESG) เพื่อเข้าถึง root ติดตั้งไฟล์ร้ายแบบ persistent และลบรายการ log โดยกิจกรรมการโจมตีกระทบอุปกรณ์จำนวนจำกัด ช่องโหว่นี้คือ CVE-2026-151754 แก้ด้วย patch BNSF-40690 และ firmware 9.4.0.033 ส่วนอุปกรณ์ 9.1.x และเก่ากว่าต้องอัปเกรด บริษัทไม่ได้บอกว่า การโจมตีเริ่มเมื่อไรหรือมีองค์กรได้รับผลกระทบกี่แห่ง"
summary: "ช่องโหว่นี้ตามหมายเลข CVE-2026-151754 คะแนน CVSS 4.0 คือ 9.2 เป็นบั๊ก command injection ใน web component ที่จัดการ mail log ของอุปกรณ์เองโดยไม่ตรวจ login Mandiant บริษัทที่เปิดเผยช่องโหว่นี้บอกว่าคำสั่งที่ถูกรันอาจอนุญาตให้ยกระดับเป็น root ได้ ไฟล์ firmware ของ ESG ทุกเวอร์ชันก่อน 9.4.0.033 ได้รับผลกระทบ และ Barracuda ระบุว่ามีกิจกรรมการโจมตีที่กระทบอุปกรณ์จำนวนจำกัด patch ป้องกันการโจมตีใหม่แต่ไม่ลบไฟล์ร้ายหรือยกเลิกการเปลี่ยนแปลง configuration และบริษัทกำลังติดต่อลูกค้าที่อุปกรณ์มีสัญญาณของการ compromise"
---

ผู้โจมตีใช้ช่องโหว่ร้ายแรงในอุปกรณ์ Barracuda Email Security Gateway (ESG) เพื่อเข้าถึง root ติดตั้งไฟล์ร้ายแบบ persistent และลบรายการ log Barracuda เปิดเผยเมื่อ 16 ธันวาคม อุปกรณ์เหล่านี้กรองอีเมลขององค์กร บริษัทได้ปล่อย patch และบอกว่าได้ "ระบุกิจกรรมการโจมตีที่ส่งผลกระทบต่ออุปกรณ์ ESG จำนวนจำกัด"

## ช่องโหว่

ช่องโหว่นี้ติดตามหมายเลข CVE-2026-151754 (คะแนน CVSS 4.0: 9.2) เป็นบั๊ก command injection ที่ให้ผู้โจมตีระยะไกลรันคำสั่งระบบปฏิบัติการบนอุปกรณ์ได้โดยไม่ต้อง login การโจมตีต้องการการเข้าถึง web interface ของอุปกรณ์

บริษัทไม่ได้บอกว่า การโจมตีเริ่มเมื่อไร มีอุปกรณ์หรือองค์กรได้รับผลกระทบกี่แห่ง หรือผู้บุกรุกเข้าถึงอีเมลหรือ credentials ได้หรือไม่

ไฟล์ firmware ของ ESG ทุกเวอร์ชันก่อน 9.4.0.033 ได้รับผลกระทบ patch BNSF-40690 ครอบคลุม branch 9.4.x, 9.3.x และ 9.2.x ส่วน 9.1.x และเก่ากว่าจะไม่มี patch ปล่อยออกมา ต้องอัปเกรดเป็น firmware เวอร์ชัน 9.4.0.033

Barracuda ผลักดัน patch ไปยังอุปกรณ์ที่เปิด automatic patching ไว้ และขอให้ลูกค้าที่ปิดฟีเจอร์นี้ติดตั้งเองโดยเร็วที่สุด เนื่องจาก patch แก้ไขสาม branch ที่รองรับแล้ว หมายเลขเวอร์ชันที่ต่ำกว่า 9.4.0.033 ไม่ได้แปลว่าอุปกรณ์ยังไม่ patch เสมอไป สิ่งที่ควรตรวจคือมี BNSF-40690 ติดตั้งอยู่แล้วหรือไม่

โค้ดที่มีช่องโหว่เป็น web component ที่จัดการ mail log ของอุปกรณ์เองและไม่ตรวจสอบ login ตามคำเตือนทางเทคนิคจาก Mandiant บริษัทในเครือ Google ที่เปิดเผยช่องโหว่นี้และกำหนดหมายเลข CVE กับคะแนนความรุนแรง

ผู้โจมตีที่เข้าถึง web interface ได้สามารถแทรกข้อความที่จัดเตรียมไว้ใน mail log และอุปกรณ์จะรันคำสั่งของผู้โจมตีเมื่อ component ประมวลผลรายการนั้น คำสั่งเหล่านั้นรันด้วยสิทธิ์ของ web service ของอุปกรณ์ และ "สิทธิ์ที่ติดตั้งไว้อาจอนุญาตให้ยกระดับเป็น root ได้" บริษัทกล่าว Barracuda ยืนยันช่องโหว่นี้เมื่อปลายสัปดาห์ก่อนและ patch เมื่อ 16 ธันวาคม ตามไทม์ไลน์ของ Mandiant

## การ patch และสัญญาณของการถูก compromise

การย้ายอุปกรณ์เก่าไป branch 9.4 ยังเปลี่ยนการจัดการจดหมายตาม release notes ของ gateway: ฐานข้อมูล Bayesian จากเวอร์ชันก่อนหน้าจะไม่ถูกใช้และต้อง retrain หลังอัปเกรด และข้อความที่เซ็นด้วย rsa-sha1 จะ fail การตรวจสอบ DKIM

ผู้ดูแลระบบที่ยัง patch ไม่ทันทีสามารถลดการเปิดรับได้โดยจำกัดการเข้าถึง web interface ไว้กับเครือข่ายที่เชื่อได้เท่านั้น อุปกรณ์ที่ปิดการเข้าถึง web interface จากอินเทอร์เน็ตจะเปิดรับแนวทางการโจมตีนี้ น้อยกว่า

การติดตั้ง patch ป้องกันการโจมตีใหม่ผ่านช่องโหว่นี้ได้ แต่มันไม่ลบไฟล์ malicious และไม่ยกเลิกการเปลี่ยนแปลง configuration ที่ผู้โจมตีอาจทำไว้แล้วบนอุปกรณ์

Barracuda กำลังติดต่อลูกค้าที่อุปกรณ์มีสัญญาณของการ compromise สัญญาณเตือนรวมถึงไฟล์ที่ไม่คาดคิด scheduled task ที่ไม่คาดคิด และช่องว่างที่อธิบายไม่ได้ใน log ของอุปกรณ์ ลูกค้าที่เห็นสิ่งเหล่านี้หรือสงสัยว่าการ breach เกิดขึ้นควรติดต่อทีม support ของบริษัท

CVE-2026-151754 แยกจากช่องโหว่ ESG สองตัวที่ Barracuda เปิดเผยเมื่อ 2 พฤศจิกายน และ patch ของตัวเหล่านั้นไม่แก้ตัวนี้ ณ วันเผยแพร่ ช่องโหว่นี้ยังไม่ได้ระบุในแคตตาล็อก KEV ของช่องโหว่ที่ถูกใช้โจมตีจริงที่ U.S. Cybersecurity and Infrastructure Security Agency (CISA) ดูแล

และแบบประเมินของ agency ที่แนบกับบันทึก CVE ก็ระบุว่าช่องโหว่นี้ไม่ถูกใช้โจมตี การไม่มีระเบียนอย่างใดอย่างหนึ่งไม่ใช่หลักฐานว่า การโจมตีไม่เกิดขึ้น อุปกรณ์ ESG เคยถูกโจมตีด้วยแคมเปญ zero-day ในปี 2023 ด้วยเหตุที่บริษัทถึงกับแนะนำลูกค้าให้เปลี่ยนอุปกรณ์ที่ถูก compromise ทิ้งทันที ไม่มีอะไรในการเปิดเผยที่เชื่อมโยงการโจมตีใหม่กับแคมเปญนั้น

## แหล่งข้อมูล

- [The Hacker News: Hackers Exploit Critical Barracuda Flaw to Hijack Email Security Gateways and Erase Logs (Swati Khandelwal, 17 ธันวาคม 2026)](https://thehackernews.com/2026/12/hackers-exploit-critical-barracuda-flaw.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลรายงาน รวมถึงสถานะ KEV คำเตือนวันที่ 2 พฤศจิกายน และบริบทแคมเปญ zero-day ปี 2023
- [Barracuda security advisory: Unauthenticated Command Injection Vulnerability in Barracuda Email Security Gateway (ESG), เผยแพร่ 16 ธันวาคม 2026](https://trust.barracuda.com/security/cve-2026-151754): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลัก รวมถึงตารางเวอร์ชันที่ได้รับผลกระทบ คำแนะนำ patch BNSF-40690 และคำแนะนำเรื่องสัญญาณของการถูก compromise
- [Mandiant Vulnerability Disclosure MNDT-2026-0059](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0059.md): ดึงมาตรวจฉบับเต็มแล้ว (ดึงผ่าน raw file ของ repository); คำเตือนทางเทคนิคจากบริษัทที่เปิดเผยช่องโหว่นี้ รวมถึง CVSS 4.0 vector และไทม์ไลน์การเปิดเผย
- [ESG 9.4 release notes](https://documentation.campus.barracuda.com/wiki/spaces/BSFv51/pages/6684682/Release%2BNotes) และ [บันทึก CVE-2026-151754](https://www.cve.org/CVERecord?id=CVE-2026-151754): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
