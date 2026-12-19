---
title: "หน่วยงานความปลอดภัยของเยอรมันกำลังแจ้งเตือนแท็บเล็ตที่ติด Keenadu บนหน้าจอของมันเอง โดยใช้ตัว backdoor เอง"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/germany-keenadu-bsi-alert-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Germany's security agency is now warning Keenadu-infected tablets on their own screens, using the backdoor itself\" (source file germany-malware.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html"
categories: ["เทคโนโลยี"]
tags: ["BSI", "Keenadu", "Android", "backdoor", "sinkholing", "firmware", "supply chain", "tablet"]
description: "สำนักงานความปลอดภัยสารสนเทศกลางของเยอรมนี หรือ BSI เริ่มแสดงคำเตือนบนหน้าจอของแท็บเล็ต Android ที่ติด Keenadu backdoor ที่ถูกฝังมาจากโรงงานใน firmware ของแท็บเล็ตราคาประหยัด หน่วยงานสั่งการ malware ตัวเองผ่าน connection ที่ตัวเองเปลี่ยนเส้นทางไปยังเซิร์ฟเวอร์ของหน่วยงาน และ malware วาดคำเตือนลงบนหน้าจอ คำเตือนนี้ลบอะไรไม่ได้ เครื่องที่ติดเชื้อยังต้องการ firmware update ที่สะอาด"
summary: "BSI เริ่มแสดงคำเตือนเมื่อ 16 ธันวาคม เป็นครั้งแรกที่หน่วยงานแจ้งเตือนผู้ใช้ตรงบนอุปกรณ์ของตัวเอง ตั้งแต่เดือนพฤษภาคม ภายใต้ Section 16 ของ BSI Act ผู้ให้บริการอินเทอร์เน็ตของเยอรมันเปลี่ยนเส้นทาง traffic ระหว่างเครื่องที่ติดกับเซิร์ฟเวอร์ควบคุมของผู้โจมตีไปยังเซิร์ฟเวอร์ที่ BSI เปิดเดิน ทำให้ผู้โจมตีถูกตัดขาดจาก malware คำเตือนปิดไม่ได้ใน 15 วินาทีและ reminder จะคงอยู่ใน status bar แต่มันไม่ขออะไรและไม่ลบอะไร Keenadu อยู่ใน firmware ซึ่งการสแกน antivirus และ factory reset ไปไม่ถึง วิธีแก้เดียวคือ firmware update สะอาดจากผู้ผลิต"
---

สำนักงานความปลอดภัยสารสนเทศกลางแห่งเยอรมนี หรือ BSI เริ่มแสดงคำเตือนบนหน้าจอของแท็บเล็ต Android ที่ติดเชื้อ Keenadu backdoor ที่ถูกฝังมาจากโรงงานใน firmware ของแท็บเล็ตราคาประหยัด หน่วยงานบอกว่ามันสั่งการ malware ตัวเองผ่าน connection ที่เปลี่ยนเส้นทางไปยังเซิร์ฟเวอร์ของหน่วยงาน และ malware วาดคำเตือนบนหน้าจอ การแจ้งเตือนเริ่มปรากฏเมื่อ 16 ธันวาคม เป็นครั้งแรกที่หน่วยงานแจ้งเตือนผู้ใช้ตรงบนอุปกรณ์ของตัวเอง และไม่ได้บอกว่ามีการแจ้งเตือนถึงกี่เครื่อง

## หน่วยงานคุยกับ malware อย่างไร

ปฏิบัติการเบื้องหลังคำเตือนเริ่มต้นเมื่อเดือนพฤษภาคม ภายใต้ Section 16 ของ BSI Act ผู้ให้บริการอินเทอร์เน็ตของเยอรมันถูกบังคับให้เปลี่ยนเส้นทาง traffic ระหว่างเครื่องที่ติดเชื้อกับเซิร์ฟเวอร์ควบคุมของผู้โจมตีไปยังเซิร์ฟเวอร์ที่หน่วยงานเปิดเดิน เทคนิคนี้เรียกว่า sinkholing ผู้โจมตีเสียการเข้าถึงเครื่องเหล่านั้นไปแล้วและไม่สามารถโหลด malware ใหม่ผ่าน connection เหล่านั้นได้ ความพยายามเชื่อมต่อที่ตกใน sinkhole จะถูกส่งต่อไปยังผู้ให้บริการอินเทอร์เน็ตของเครื่อง ซึ่งจะแจ้งให้ลูกค้าทราบ ผ่าน connection ที่ถูกเปลี่ยนเส้นทางแล้ว BSI ส่งคำสั่งไปยังการติดเชื้อที่มีอยู่แล้วและทำให้ malware ตัวเองส่งข้อความนั้น ในฉบับภาษาอังกฤษ banner เปิดด้วยประโยค "Potential malware has been detected on this device!" ตามโค้ดที่เผยแพร่ มันปิดไม่ได้ใน 15 วินาที และหลังปิดแล้ว reminder จะคงอยู่ใน status bar โปรไฟล์ Keenadu ของ BSI บอกว่าคำเตือนจะกลับมาตลอดการติดเชื้อ น้อยที่สุด 8 ชั่วโมงหลังครั้งล่าสุด คำเตือนจริงไม่ขออะไรเลย ไม่ให้แตะลิงก์ ไม่ให้กรอกรหัสผ่าน ไม่ให้กรอกรายละเอียดธนาคาร pop-up ที่ขอสิ่งใดสิ่งหนึ่งเหล่านั้นไม่ใช่ของหน่วยงาน

การแสดงคำเตือนไม่เกี่ยวข้องกับการเข้าถึงข้อมูลที่ถูกเก็บไว้บนเครื่อง ตามที่หน่วยงานบอก คณะกรรมการคุ้มครองข้อมูลของสหพันธรัฐ หรือ BfDI อนุมัติมาตรการนี้ โดยระบุว่า malware สามารถขโมยข้อมูลและเปิดกล้องและไมโครโฟนแบบลับๆได้

## Keenadu คืออะไร และควรทำอย่างไร

Keenadu ถูกเปิดเผยเมื่อเดือนกุมภาพันธ์โดย Kaspersky ซึ่งเชื่อว่าโค้ดถูกฝังระหว่างกระบวนการ build firmware เป็นส่วนหนึ่งของการโจมตี supply chain firmware ติดเชื้อบางตัวมีลายเซ็นที่ถูกต้องและถึงเครื่องผ่าน over-the-air update โปรไฟล์ของ BSI บอกว่า Keenadu อยู่ในไลบรารีระบบกลางของ Android หรือแอปที่ติดตั้งมาก่อนเช่น launcher และทำงานเป็น loader ที่ดาวน์โหลดโมดูลเพิ่มเติมจากเซิร์ฟเวอร์ควบคุม จนตอนนี้หลักๆเพื่อฉ้อโกงโฆษณาและเปลี่ยนเส้นทางค้นหา และขยายเป็นควบคุมระยะไกลเต็มรูปแบบได้ การวิเคราะห์ของ Kaspersky บอกว่าโค้ดแทรกตัวเองเข้าไปใน Zygote process ที่เริ่มแอป Android ทุกตัว ทำให้มีสำเนาของ malware รันภายในทุกแอป

รายงาน telemetry ของ Kaspersky เมื่อเดือนพฤศจิกายนพบ Keenadu บนเครื่องเกิน 220,000 เครื่องในช่วงสิบเดือนแรกของปี 2026 จากการตรวจพบของตัวเอง Sophos นับเครื่องที่ติดเชื้อเกิน 500 เครื่องในเกือบ 50 รุ่นราคาประหยัดใน 40 ประเทศ ณ วันที่ 4 มีนาคม ตัวเลขทั้งสองไม่ได้รวมเครื่องที่ปฏิบัติการของเยอรมันเข้าถึงได้ backdoor อยู่ใน firmware ซึ่งการสแกน antivirus และ factory reset ไปไม่ถึง

คำแนะนำของหน่วยงานคือให้ปิด Wi-Fi และ mobile data ไม่กรอกรหัสผ่าน รายละเอียดธนาคาร หรือข้อมูล sensitive บนเครื่อง ถามผู้ผลิตว่ามีการอัปเดต firmware สะอาดสำหรับรุ่น exact นั้นหรือไม่ เปลี่ยนรหัสผ่านอีเมล Google และธนาคารจากอุปกรณ์อื่นที่เชื่อถือได้ และติดตั้ง firmware สะอาดหรือเปลี่ยนเครื่อง หลังติดตั้ง firmware สะอาด เครื่องถือว่าสะอาดถ้าผ่านไป 2 วันโดยไม่มีคำเตือนใหม่ แท็บเล็ตที่ไม่แสดงคำเตือนก็ไม่ได้พิสูจน์ว่าสะอาด การแจ้งเตือนถึงเฉพาะเครื่องที่ malware ของมันเชื่อมต่อจริงกับเซิร์ฟเวอร์ที่ถูกเปลี่ยนเส้นทาง Alldocube ผู้ผลิตแท็บเล็ตที่ระบุในการวิจัยเดือนกุมภาพันธ์ ได้ปล่อย firmware เวอร์ชันใหม่แล้ว และ Kaspersky บอกว่าตัวที่ผู้ผลิตส่งให้ Kaspersky ไม่ติดเชื้อ

## แหล่งข้อมูล

- [The Hacker News: Germany Sends Security Alerts to Keenadu-Infected Android Devices Using the Backdoor Itself (Swati Khandelwal, 16 ธันวาคม 2026)](https://thehackernews.com/2026/12/germany-sends-security-alerts-to.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลข่าว รวมถึงตัวเลขของ Kaspersky และ Sophos การเปรียบเทียบกับ BADBOX และคำแนะนำผู้ใช้
- [คำแถลงข่าวของ BSI เกี่ยวกับการแจ้งเตือนผู้ใช้ที่ติดเชื้อ malware (16 ธันวาคม 2026)](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260316_BSI_informiert_Betroffene_Keenadu.html): ดึงมาตรวจฉบับเต็มแล้ว (ภาษาเยอรมัน); เป็นแหล่งข้อมูลหลัก รวมถึงคำอธิบาย sinkholing คำกล่าวของ Plattner และฐานทางกฎหมาย
- [โปรไฟล์ botnet ของ BSI: Keenadu](https://www.bsi.bund.de/DE/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Botnetze/Steckbriefe-aktueller-Botnetze/Steckbriefe/Keenadu/keenadu_node.html): ดึงมาตรวจฉบับเต็มแล้ว (ภาษาเยอรมัน); พฤติกรรมคำเตือน กฎ 8 ชั่วโมงและ 2 วัน รายละเอียดการคุ้มครองข้อมูล และคำแนะนำผู้ใช้
- [BSI-Bund/keenadu-notification (GitHub)](https://github.com/BSI-Bund/keenadu-notification): ดึงมาตรวจฉบับเต็มแล้ว; รหัสแหล่งที่มาของปลั๊กอินคำเตือนที่โหลดผ่านกลไกปลั๊กอินของ malware เอง และสิ่งที่มันไม่ทำ
- [หนังสืออนุมัติของ BfDI](https://www.bfdi.bund.de/SharedDocs/Kurzmeldungen/DE/2026/27_BSI_Keenadu.html), [การวิเคราะห์ทางเทคนิคเดือนกุมภาพันธ์ของ Kaspersky](https://securelist.com/keenadu-android-backdoor/118913/), [รายงาน telemetry เดือนพฤศจิกายนของ Kaspersky](https://securelist.com/how-to-protect-against-preinstalled-android-malware/122093/) และ [การวิเคราะห์ของ Sophos](https://www.sophos.com/en-us/blog/android-devices-ship-with-firmware-level-malware): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
