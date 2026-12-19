---
title: "Cisco แจ้งว่าช่องโหว่ร้ายแรงสุดของ VPN ในไฟร์วอลล์ ASA และ FTD กำลังถูกใช้โจมตีอยู่จริง"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/cisco-asa-ftd-cvss10-vpn-rce-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Cisco says a maximum-severity flaw in its ASA and FTD firewall VPN is being actively exploited\" (source file cisco-score.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html"
categories: ["เทคโนโลยี"]
tags: ["Cisco", "ASA", "FTD", "CVE-2026-131524", "VPN", "remote code execution", "CISA", "KEV", "firewall"]
description: "Cisco เปิดเผย CVE-2026-131524 ช่องโหว่ remote code execution คะแนน CVSS 10.0 ใน web server ของ VPN บนซอฟต์แวร์ Secure Firewall ASA และ FTD และบอกว่าทีมความปลอดภัยของบริษัททราบการโจมตีจริงเมื่อเดือนพฤศจิกายน 2026 ช่องโหว่นี้เปิดให้ผู้ใช้โจมตีจากระยะไกลโดยไม่ต้องเข้าสู่ระบบรันโค้ดในฐานะ root หรือทำให้เครื่องล่ม การแก้ไขมีอยู่แล้วตั้งแต่การปล่อย hardening release เมื่อเดือนกันยายน แต่ช่องโหว่นี้เพิ่งได้ CVE และเป็นสาธารณะเมื่อ 16 ธันวาคม"
summary: "Cisco เผยแพร่คำเตือนสำหรับ CVE-2026-131524 ช่องโหว่ร้ายแรงสุดใน web server ของ VPN บนซอฟต์แวร์ Secure Firewall ASA และ FTD ที่ผู้ใช้โจมตีจากระยะไกลโดยไม่ต้องเข้าสู่ระบบสามารถใช้รันโค้ดในฐานะ root หรือทำให้เครื่องล่ม การแก้ไขมีอยู่แล้วตั้งแต่ hardening release เมื่อ 16 กันยายน ภายใต้โมเดลการเปิดเผยแบบรวม CVE ของ Cisco และช่องโหว่นี้เพิ่งได้ CVE ของตัวเองเมื่อทราบการโจมตี ทีม PSIRT ของ Cisco ทราบการโจมตีจริงเมื่อพฤศจิกายน 2026 และ CISA เพิ่มช่องโหว่นี้ในรายการ Known Exploited Vulnerabilities กำหนดให้หน่วยงานรัฐบาลกลางสหรัฐฯแก้ไขภายใน 19 ธันวาคม ช่องโหว่ VPN อีกสี่ตัวที่เปิดเผยพร้อมกันไม่ได้ถูกครอบคลุมโดยการปล่อยเดือนกันยายน ไฟร์วอลล์ที่ patch เมื่อเดือนกันยายนจึงอาจยังต้องใช้อัปเดตใหม่กว่า"
---

Cisco เปิดเผยว่ามีช่องโหว่ร้ายแรงสุดในซอฟต์แวร์ VPN ของไฟร์วอลล์ Secure Firewall ASA และ FTD กำลังถูกใช้โจมตีอยู่จริง ช่องโหว่นี้ชื่อ CVE-2026-131524 คะแนน CVSS 10.0 อยู่ใน web server ของ VPN ที่รันเมื่อเปิด remote-access VPN และอาจเปิดให้ผู้ใช้โจมตีจากระยะไกลโดยไม่ต้องเข้าสู่ระบบรันโค้ดใดก็ได้ในฐานะ root หรือทำให้เครื่องล่ม ทีม Product Security Incident Response Team หรือ PSIRT ของ Cisco ทราบการโจมตีจริงเมื่อพฤศจิกายน 2026 ตามคำเตือนที่เผยแพร่ครั้งแรกเมื่อ 16 ธันวาคม

## การแก้ไขที่รออยู่สามเดือน

การแก้ไขมีอยู่แล้วตั้งแต่ 16 กันยายน เมื่อมันถูกปล่อยมากับ hardening release ตามกำหนด ภายใต้โมเดลการเปิดเผยที่ Cisco เปลี่ยนไปเมื่อเดือนมิถุนายน hardening release จะปล่อยวันพุธที่หนึ่งและที่สามของทุกเดือน และบั๊กที่แก้จะแบ่งปัน CVE ที่จัดกลุ่มตามชนิดของช่องโหว่แทนที่จะได้ CVE ของตัวเอง CVE-2026-131524 เพิ่งได้ CVE ของตัวเองและคำเตือนสาธารณะเมื่อ 16 ธันวาคม Cisco บอกว่าช่องโหว่นี้ถูกพบระหว่างการทำ support case ของ Cisco Technical Assistance Center หรือ TAC และคำเตือนระบุว่าไม่มีทางเลี่ยง มันไม่ได้บอกว่าใครโจมตี มีองค์กรถูกโจมตีกี่แห่ง การโจมตีเริ่มเมื่อไหร่ หรือสำเร็จอะไรแค่ไหน

อุปกรณ์จะได้รับผลกระทบถ้ารันเวอร์ชันที่ได้รับผลกระทบและเปิด SSL VPN อยู่ หรือเปิด IKEv2 remote-access VPN พร้อม client services บันทึก CVE ระบุเวอร์ชัน ASA ที่ได้รับผลกระทบ 133 เวอร์ชัน และ FTD 60 เวอร์ชัน เก่าสุดคือ ASA 9.16.1 และ FTD 7.0.0 ซอฟต์แวร์ Secure FMC Software ซึ่งเป็นผลิตภัณฑ์จัดการ ไม่ได้รับผลกระทบ นี่เป็นช่องโหว่ VPN อย่างน้อยตัวที่สามใน ASA และ FTD ที่รายงานถูกใช้โจมตีปีนี้ หลังช่องโหว่ในเดือนสิงหาคมและตุลาคมที่ใช้ได้แค่ทำให้เครื่องล่มหรือรีสตาร์ท

## สิ่งที่ควรติดตั้ง และช่องโหว่อีกสี่ตัว

เวอร์ชันที่แก้รวมถึง ASA 9.20.4.54 9.22.3.50 และ 9.24.10.3 พร้อม hot fix สำหรับ FTD 7.4 และ 7.6 เวอร์ชันที่แก้เต็มสำหรับเทรนที่เหลือมีแผนปล่อยในมกราคม 2027 และเทรนที่ระบุ migrate ไม่มี build ที่แก้และต้องย้ายไปใช้เทรนที่มี Cisco Secure Access บริการคลาวด์ของบริษัทก็ได้รับผลกระทบด้วย แต่ถูกแก้ไขบนคลาวด์แล้ว ผู้ใช้ไม่ต้องดำเนินการอะไร

ช่องโหว่ VPN อีกสี่ตัวถูกเปิดเผยพร้อมกันกับ CVE-2026-131524 ในคำเตือน SSL VPN แยกต่างหาก ตัวที่ร้ายแรงสุดคือ CVE-2026-131525 คะแนน 7.4 เป็นการข้ามการยืนยันตัวตน การเข้าสู่ระบบที่ถูกปฏิเสธอาจทิ้ง authentication handle ที่เหลืออยู่ และผู้ใช้โจมตีที่ใช้มันซ้ำสามารถเชื่อมต่อได้โดยไม่ต้องยืนยันตัวตน ช่องโหว่อื่นๆอาจเปิดให้ผู้ใช้โจมตีแย่งการเข้าสู่ระบบของผู้ใช้คนอื่นที่กำลังดำเนินอยู่ (CVE-2026-131527 คะแนน 6.8) ข้ามการตอบรหัสผ่านหรือ multi-factor challenge ของผู้ใช้คนอื่นให้เสร็จสมบูรณ์ (CVE-2026-131526 คะแนน 5.3) หรือยึดเซสชัน VPN ที่ค้างอยู่ของผู้ใช้คนอื่น (CVE-2026-131529 คะแนน 5.3) ช่องโหว่เหล่านี้ใช้เพียงเมื่อเปิด SSL VPN อยู่และ tunnel group ยืนยันตัวตนผู้ใช้แบบ interactive เช่น LDAP RADIUS หรือฐานข้อมูลผู้ใช้ภายใน และการปล่อยเดือนกันยายนไม่ได้ครอบคลุมมัน ไฟร์วอลล์ที่ patch เมื่อเดือนกันยายนจึงอาจยังต้องใช้อัปเดตใหม่กว่า

CISA เพิ่ม CVE-2026-131524 ในรายการ Known Exploited Vulnerabilities ให้หน่วยงานพลเรือนรัฐบาลกลางสหรัฐฯใช้การแก้ไขภายในวันเสาร์ที่ 19 ธันวาคม และระบุให้ทำ forensic triage การอัปเดตลบช่องโหว่ได้แต่ลบผู้โจมตีที่ใช้มันไปแล้วไม่ได้ ไฟร์วอลล์ที่ตั้งเปิดอยู่และไม่ได้ patch จึงต้องตรวจสอบด้วยไม่ใช่อัปเดตอย่างเดียว

## แหล่งข้อมูล

- [The Hacker News: Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (Swati Khandelwal, 16 ธันวาคม 2026)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลข่าว รวมถึงกำหนดเวลาของ CISA จำนวนเวอร์ชันที่ได้รับผลกระทบจากบันทึก CVE และตารางเวอร์ชันที่แก้
- [Cisco Security Advisory cisco-sa-asaftd-vpn-rce-r4rHZ4QV: Cisco Secure Firewall ASA and FTD Software VPN Web Server Remote Code Execution Vulnerability](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลหลัก รวมถึงคะแนน CVSS การกำหนดค่าที่มีช่องโหว่ หมายเหตุเรื่องการโจมตีจริงเดือนพฤศจิกายน และการไม่มีทางเลี่ยง
- [คำเตือน SSL VPN ของ Cisco cisco-sa-asaftd-authbypass-h79qD82x](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x), [คำเตือน hardening กันยายน 2026 cisco-sa-hardening-asaftdfmc-uvpPROhN](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-hardening-asaftdfmc-uvpPROhN) และ [บันทึก CVE-2026-131524](https://www.cve.org/CVERecord?id=CVE-2026-131524): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
