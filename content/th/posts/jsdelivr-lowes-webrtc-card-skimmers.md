---
title: "แฮ็กเกอร์ใช้ CDN jsDelivr และไฟล์ที่ถูกแก้ไขของ Lowe's ฝัง skimmer ขโมยข้อมูลบัตรชำระเงิน นักวิจัยบอกว่าแคมเปญที่อยู่ข้างหลังยังรันอยู่"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/jsdelivr-lowes-webrtc-card-skimmers-480.webp", "images/jsdelivr-lowes-webrtc-card-skimmers-800.webp", "images/jsdelivr-lowes-webrtc-card-skimmers-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Hackers abused the jsDelivr CDN and a tampered Lowe's file to deploy payment card skimmers, and researchers say one campaign behind them is still running\" (source file payment.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html"
categories: ["เทคโนโลยี"]
tags: ["jsDelivr", "WebRTC", "Magecart", "card skimming", "Lowe's", "GitHub", "CDN", "supply chain attack"]
description: "นักวิจัยเปิดเผยการติดเชื้อสองเหตุการณ์ในหน้าชำระเงินของ e-commerce กลางเดือนธันวาคม skimmer แบบ WebRTC ที่เสิร์ฟผ่าน CDN jsDelivr ของจริงโดยปลอมตัวเป็นไลบรารี JavaScript ที่คุ้นเคย และ skimmer ที่ฝังในไฟล์บน CDN ของ Lowe's เอง Guardio ซึ่งรายงานแคมเปญคล้ายกันบนเว็บไซต์หนังสือพิมพ์สหรัฐฯ ประมาณ 80 แห่งในเดือนพฤศจิกายนบอกว่านี่คืองานของผู้โจมตีรายเดียวกันและยังรันอยู่ จำนวนข้อมูลบัตรที่ถูกขโมยยังไม่ทราบ"
summary: "Reflectiz พบ loader บนเว็บไซต์แปดแห่งที่เสิร์ฟ JavaScript ร้ายจากโดเมน jsDelivr ของจริงใต้ชื่อ Vue, jQuery และ Bootstrap แล้วเปิด WebRTC data channel บน UDP port 40000 และรันโค้ดที่ได้รับด้วย eval บนหกในแปดเว็บ โค้ดถูกแทรกใน HTML ของแพลตฟอร์มเองและมีรูปติดต่อใน footer เป็นตัวกระตุ้น ผู้ใช้ไม่ต้องคลิกอะไรเลย จากนั้น Report URI พบว่าไฟล์ JavaScript บน CDN ของ Lowe's ถูกแก้ไขเมื่อ 15 ธันวาคมเพื่อโหลด skimmer ที่เก็บหมายเลขบัตร วันหมดอายุ CVV และรายละเอียดลูกค้า แล้วส่งข้อมูลเข้ารหัสผ่าน WebRTC channel Yuval Barkan ของ Guardio ยืนยันว่าผู้โจมตีรายเดียวกันอยู่เบื้องหลังทั้งการติดเชื้อของ Lowe's และแคมเปญ PaperCut ในเดือนพฤศจิกายน ซึ่งเขาบอกรันอยู่ตั้งแต่อย่างน้อย 10 พฤศจิกายน"
---

การติดเชื้อสองเหตุการณ์ในหน้าชำระเงินของ e-commerce ที่เปิดเผยเดือนนี้แสดงว่าผู้โจมตีซ่อนโค้ดขโมยบัตรไว้ในไฟล์และเครือข่ายที่เว็บไซต์ไว้ใจอยู่แล้ว Reflectiz บริษัทความปลอดภัยพบ skimmer loader แบบ WebRTC บนเว็บไซต์แปดแห่งที่เสิร์ฟจาก CDN jsDelivr ของจริง และ Report URI พบว่าไฟล์ JavaScript บน CDN ของ Lowe's เองถูกแก้ไขให้โหลด skimmer บน lowes.com

ทั้งสองเหตุการณ์ยังไม่ได้ระบุว่าข้อมูลบัตรของลูกค้าถูกขโมยไปมากเพียงใด

## skimmer ทำงานอย่างไร

Or Sahar นักวิจัยความปลอดภัยของ Reflectiz บอกว่า loader นี้ "เสิร์ฟ JavaScript ร้ายจาก CDN jsDelivr ของจริง ปลอมตัวเป็น Vue, jQuery และ Bootstrap" และ "เปิด WebRTC data channel บน UDP port 40000 แล้วรันโค้ดที่ได้รับด้วย eval"

WebRTC คือเทคโนโลยีที่เบราว์เซอร์ใช้สำหรับวิดีโอคอล การส่งข้อมูลที่ถูกขโมยผ่าน WebRTC ช่วยไม่ให้ข้อมูลนั้นโผล่ในบันทึกคำขอเว็บตามปกติ

กิจกรรมนี้คล้ายคลึงแคมเปญชื่อ PaperCut ที่ Guardio รายงานเมื่อปลายเดือนพฤศจิกายน เว็บไซต์หนังสือพิมพ์สหรัฐฯ ประมาณ 80 แห่ง รวมถึง Boston Herald และ Denver Post ถูกโจมตีผ่านฟอร์มชำระเงินที่ใช้ร่วมกันจากผู้ประมวลผลการชำระเงิน Payway

การแก้ไขในฟอร์มบัตรคือหนึ่งบรรทัด: เพิ่ม script tag ชี้ไปที่ไฟล์ JavaScript ขนาด 12 KB ชื่อ "jQuery.1.3.1.js" บน GitHub และส่งผ่าน jsDelivr payload คือ remote-control loader ที่รัน skimmer สำหรับขโมยหมายเลขบัตร วันหมดอายุ หมายเลข CVV และรายละเอียดติดต่อ และปลอมตัวเป็น "chat SDK" เพื่อหลบเลี่ยงการตรวจพบ

loader ในทั้งสองกรณีใช้ WebRTC data channel บน UDP port 40000 และรันโค้ดที่เซิร์ฟเวอร์ระยะไกลส่งมา ความแตกต่างหลักคือกิจกรรมล่าสุดแทรกโค้ดใน HTML ของแพลตฟอร์มเองบนหกในแปดเว็บ โค้ดจึงโหลดเมื่อรูปติดต่อใน footer ของเว็บโหลด ผู้ใช้ไม่ต้องคลิกอะไรเลย

เว็บไซต์ระดับภูมิภาคหกเว็บใช้รูปที่แตกต่างกันหกแบบ แต่ชี้อไปที่สคริปต์ขนาด 12,099 ไบต์ตัวเดียวกัน บัญชี GitHub ที่ใช้จัดเก็บ payload ถูกลบไปแล้ว แต่ jsDelivr ยังไม่ได้ลบไฟล์ออก สถิติสาธารณะของ jsDelivr แสดงการขอไฟล์จากเก้าไฟล์รวม 240,383 ครั้งใน 30 วัน แต่ยังไม่ชัดเจนว่าผู้ซื้อกี่คนถูกเปิดเผยข้อมูลบัตร

## Lowe's และแคมเปญที่ยังรันอยู่

Yuval Barkan Vice President of Research and Innovation ของ Guardio ยืนยัน กิจกรรมล่าสุดคืองานของผู้โจมตีรายเดียวกับ PaperCut และแคมเปญมีขนาดใหญ่กว่าที่คิดไว้เดิม

loader เดิมถูกพบบนหน้าชำระเงินเพิ่มเติม และเสิร์ฟจากบัญชี GitHub สองบัญชีที่ยังออนไลน์อยู่ "จนถึงวันนี้ ยังมีไฟล์ loader สามไฟล์ถูกเสิร์ฟอยู่" Barkan บอก

"ข้อสรุปของผมจนถึงตอนนี้คือ PaperCut เป็นเพียงการ deploy หนึ่งในแคมเปญต่อเนื่องเพียงแคมเปญเดียวที่มุ่งเป้าหน้าชำระเงินของบุคคลที่สาม ซึ่งมีอยู่ตั้งแต่อย่างน้อย 10 พฤศจิกายนและยังคงรันอยู่"

Report URI เปิดเผยว่าไฟล์ JavaScript บน CDN ของ Lowe's เองชื่อ "react@18.3.1.js" ถูกแก้ไขเมื่อ 15 ธันวาคม 2026 ให้โหลด skimmer บัตรชำระเงินบน lowes.com และใช้ WebRTC data channel ที่เข้ารหัสส่งข้อมูลที่ถูกขโมยแทนคำขอ HTTP แบบปกติ

การแก้ไขนั้นใช้ loader ชื่อ "mh-vendors-1.a9062d7.js" บนโดเมนภายนอก "topadi[.]com" เพื่อดึง skimmer ชื่อ "64875_18756252.js" ผ่าน WebRTC channel เดิมกัน โดเมนนั้นจะถูกกำหนดให้คืนสคริปต์เมื่อคำขอมาจากหน้าของ Lowe's เท่านั้น

Scott Helme ของ Report URI บอกว่า skimmer ถูกออกแบบมาเพื่อเก็บหมายเลขบัตร วันหมดอายุ และ CVV รวมทั้งชื่อ ที่อยู่ หมายเลขโทรศัพท์ และอีเมลของลูกค้า ไฟล์ร้ายดูเหมือนถูกเผยแพร่ราวเก้าชั่วโมงครึ่งก่อนถูกคืนสภาพเดิม โดย edge server บางตัวบน CDN ยังเสิร์ฟเวอร์ชันที่ถูก compromise ต่ออีกหลายชั่วโมง

วิธีการที่ผู้โจมตีใช้แก้ไขไฟล์ยังไม่ถูกระบุ และยังไม่ทราบว่าลูกค้ากี่คนได้รับผลกระทบ

## แหล่งข้อมูล

- [The Hacker News: Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers (Ravie Lakshmanan, 17 ธันวาคม 2026)](https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลรายงานที่เชื่อมโยงการเปิดเผยของ Reflectiz และ Report URI พร้อมความเห็นของ Guardio และอัพเดตเรื่อง UserWay เมื่อ 17 ธันวาคม
- [Reflectiz: Hackers Abuse GitHub and jsDelivr in New Wave of WebRTC Card-Skimming Attacks (Or Sahar, 16 ธันวาคม 2026)](https://www.reflectiz.com/blog/webrtc-skimmer-github-jsdelivr/): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลักของการพบ jsDelivr รวมถึงกลไกของ loader ตัวกระตุ้นด้วยรูปใน footer และการลบบัญชี GitHub ทั้งห้าบัญชี
- [Report URI: Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer (Scott Helme, 16 ธันวาคม 2026)](https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลักของการติดเชื้อที่ Lowe's รวมถึงไทม์ไลน์การแก้ไข การส่งข้อมูลออกผ่าน WebRTC และการทดสอบด้วยบัตรทดลอง
- [Guardio Labs: PaperCut - 80 US newspaper websites, including the Boston Herald and Denver Post, served a credit card stealer (Yuval Barkan, 22 พฤศจิกายน 2026)](https://guard.io/labs/papercut---80-us-newspaper-websites-served-a-credit-card-stealer): ดึงมาตรวจฉบับเต็มแล้ว; แหล่งข้อมูลหลักของแคมเปญเดือนพฤศจิกายน รวมถึงจุดเข้าผ่านฟอร์มของ Payway และสถิติการดาวน์โหลด

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
