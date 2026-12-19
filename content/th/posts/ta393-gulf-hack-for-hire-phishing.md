---
title: "กลุ่ม hack-for-hire ที่ต้องสงสัยใช้เวลานานบ่มเพาะเป้าหมายในอ่าวเปอร์เซียด้วย credential phishing อย่างใจเย็น ตามที่ Proofpoint ระบุ"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/ta393-gulf-hack-for-hire-phishing-800.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"A suspected hack-for-hire group spent months cultivating Gulf government and energy targets with patient credential phishing, Proofpoint says\" (source file phishing-hook.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html"
categories: ["เทคโนโลยี"]
tags: ["TA393", "Proofpoint", "phishing", "credential harvesting", "Espionage", "Gulf", "EvilGinx", "hack-for-hire"]
description: "Proofpoint เปิดเผย TA393 กลุ่ม hack-for-hire ที่ต้องสงสัย ซึ่งตั้งแต่พฤศจิกายน 2025 ถึงกันยายน 2026 ดำเนินการ credential phishing ปริมาณน้อยแต่กำหนดเป้าหมายอย่างเจาะจงต่อองค์กรภาครัฐ การลงทุน และพลังงานใน UAE และซาอุดีอาระเบีย ผู้ดำเนินการบ่มเพาะความไว้วางใจด้วยข้อความที่ไม่เป็นอันตรายก่อนส่งลิงก์ และรูปแบบการทำงานของพวกเขาสอดคล้องกับตารางวันอาทิตย์ถึงวันพฤหัสที่ UTC+3 Proofpoint ประเมินว่ากลุ่มนี้แยกต่างจากกลุ่ม Bitter ที่มีความเชื่อมโยงกับอินเดียแม้จะมีความทับซ้อนของกิจกรรม และไม่ได้ระบุว่าเป็นของประเทศใด"
summary: "Proofpoint Threat Research ติดตาม TA393 ระหว่างพฤศจิกายน 2025 ถึงกันยายน 2026 โดยเป้าหมายคือองค์กรภาครัฐ พลังงาน และการเงินใน UAE และซาอุดีอาระเบีย รวมถึงบริษัทที่ปรึกษา สำนักงานกฎหมาย และสถาบันที่ปรึกษา มากกว่าหนึ่งในสามของแคมเปญที่สังเกตเป็นข้อความเปิดบทสนทนาที่ไม่เป็นอันตรายใช้เพื่อรักษาความสัมพันธ์ และลิงก์ phishing จะถูกส่งเมื่อเป้าหมายตอบกลับแล้ว หน้าเว็บเก็บ credential สร้างบน kit EvilGinx adversary-in-the-middle ที่ขโมย credential Microsoft แบบ real time ขณะที่ lure ผ่าน SMS ขโมย credential Apple และ QR code จับคู่ Signal จะให้ผู้ใช้โจมตีเข้าถึงแชทของเป้าหมายได้ หลักฐานชี้ไปที่การแบ่งงานที่สอดคล้องกับปฏิบัติการ hack-for-hire ที่ทำงานแทนลูกค้าหนึ่งรายหรือมากกว่าที่ยังไม่ระบุตัวตน"
---

กลุ่ม hack-for-hire ที่ต้องสงสัยใช้เวลานานหลายเดือนบ่มเพาะเป้าหมายในองค์กรภาครัฐ การลงทุน และพลังงานของภูมิภาคอ่าวเปอร์เซียด้วย credential phishing ปริมาณน้อยแต่เจาะจงมาก โดยส่งลิงก์เมื่อเป้าหมายตอบกลับแล้วเท่านั้น ตามงานวิจัยของ Proofpoint กลุ่มนี้ติดตามชื่อ TA393 สังเกตระหว่างพฤศจิกายน 2025 ถึงกันยายน 2026 เป้าหมายหลักคือองค์กรภาครัฐ การลงทุน และพลังงานใน UAE และซาอุดีอาระเบีย รวมถึงบริษัทที่ปรึกษา สำนักงานกฎหมาย และสถาบันที่ปรึกษาร่วมงานด้วย

## บ่มเพาะความไว้วางใจก่อนส่งลิงก์

องค์กรภาครัฐและสถาบันลงทุนที่รัฐเป็นเจ้าของในอ่าวเปอร์เซียอาจเป็นเป้าหมายมูลค่าสูง Konstantin Klinger นักวิจัยของ Proofpoint บอก เพราะพวกเขาทำงานด้านนโยบายต่างประเทศในภูมิภาค กลยุทธ์การส่งออกพลังงาน และมติการลงทุนขนาดใหญ่ภายในภาคส่วนที่ค่อนข้างเล็ก การเข้าถึงกล่องจดหมายสามารถตอบสนองความต้องการเก็บข้อมูลส่วนใหญ่ต่อเป้าหมายการทูตหรือการลงทุนได้ Klinger บอก โดยไม่ต้องมีภาระการทำงานของการรักษา malware บนอุปกรณ์ที่จัดการ

มากกว่าหนึ่งในสามของแคมเปญที่สังเกตเป็นข้อความเปิดบทสนทนาที่ไม่เป็นอันตรายซึ่งทำหน้าที่รักษาความสัมพันธ์ ในหนึ่งกรณีที่ Proofpoint เน้นเมื่อธันวาคม 2025 ผู้ดำเนินการอ้างการสนทนา WhatsApp ก่อนหน้าในอีเมล phishing เพื่อสร้างความคุ้นเคย เมื่อเป้าหมายขอข้อมูลเพิ่มเติม ผู้โจมตีส่งลิงก์ที่แสดง URL ของกระทรวงการต่างประเทศที่ถูกต้อง แต่จริงแล้วเปลี่ยนเส้นทางไปยังโดเมนที่ควบคุมโดยพวกเขา ในลำดับที่สังเกตได้ชัดที่สุด แคมเปญเดือนเมษายน 2026 ที่เป้าหมายคือองค์กรซาอุดีอาระเบียเริ่มต้นด้วยข้อความที่มี tracking URL ตามด้วย phishing URL ในเธรดเดียวกันห้าวันต่อมา บางครั้งยังมีการสร้างภาพลวงตาของความสัมพันธ์ที่มีอยู่แล้วด้วย "Re:" ในหัวเรื่องและเนื้อหาที่สื่อถึงการติดต่อสื่อสารก่อนหน้า

Lure ครอบคลุมอัปเดตภูมิรัฐศาสตร์ที่จับจังหวะกับเหตุการณ์จริง คำเชิญประชุม และเนื้อหาไลฟ์สไตล์ โดเมนผู้ส่งเลียนแบบสถาบันในหัวข้อที่เกี่ยวข้องกับอ่าวเปอร์เซีย องค์กรที่ดูแลการประชุมด้านกลาโหม สถาบันท่องเที่ยวแห่งชาติ องค์กรข่าวของสหราชอาณาจักร และบริการ digital identity แห่งชาติ

## เครื่องมือ และคนที่อยู่เบื้องหลัง

แคมเปญที่มี URL สิ้นสุดลงที่หน้าเก็บ credential สร้างบน kit phishing EvilGinx framework adversary-in-the-middle ที่ proxy เซสชันของเป้าหมายไปยังการเข้าสู่ระบบ Microsoft ที่ถูกต้องแบบ real time รวมถึงคำขอ multi-factor หน้าเว็บใช้ geofencing และ server-side browser fingerprinting ในหนึ่งครั้ง ผู้โจมตีเปลี่ยนเส้นทางลิงก์ phishing ผ่าน open redirect บนบริการ digital identity แห่งชาติ Lure ที่เกี่ยวกับ authentication ส่งผ่าน SMS ขโมย credential บัญชี Apple และหน้าเว็บหนึ่งโฮสต์ QR code จับคู่เครื่อง Signal ที่ถ้าสแกน จะจับคู่แอปข้อความของเป้าหมายกับอุปกรณ์ที่ควบคุมโดยผู้โจมตี ให้การเข้าถึงแชทของพวกเขา

หลักฐานทางภาษาชี้ว่าผู้ดำเนินการไม่น่าจะเป็นเจ้าของภาษาภาษาอังกฤษหรืออาหรับ: Lure ภาษาอาหรับมีเศษของ markup ของ Google Translate เหลืออยู่ และข้อความตอบกลับของผู้ดำเนินการเป็นกันเองและผิดพลาดบ่อย แม้ Lure เริ่มต้นจะเรียบร้อย น่าจะคัดลอกมาจากเทมเพลตจริง รูปแบบการทำงานของพวกเขาตรงกับตารางวันอาทิตย์ถึงวันพฤหัสที่ UTC+3 กิจกรรมลดลงเกือบเป็นศูนย์จากเดือนมีนาคมถึงพฤษภาคม 2026 และกลับมาเมื่อ 17 มิถุนายน 2026 วันที่บันทึกความเข้าใจสหรัฐฯ-อิหร่านถูกลงนาม Proofpoint ไม่สามารถระบุความสัมพันธ์เชิงสาเหตุได้

สังเกตสองอย่างชี้ไปที่การแบ่งงาน: PDF ที่แนบกับข้อความเดือนกรกฎาคม 2026 ดูเป็นงานพิมพ์จากเบราว์เซอร์ของแพลตฟอร์ม account-enumeration เชิงพาณิชย์ ชี้ว่าผู้ดำเนินการทำงานจาก research ที่รวบรวมไว้ที่อื่น และ address ผู้รับที่พิมพ์ผิดในอีกแคมเปญหนึ่งชี้ว่าผู้ส่งได้รับ package เป้าหมายมากกว่าจะสร้างเอง Proofpoint ไม่ได้ระบุกิจกรรมนี้เป็นของประเทศใด กลุ่มนี้ทับซ้อนกับ Bahamut กลุ่ม hack-for-hire ที่ Bellingcat เปิดเผยครั้งแรกในปี 2017 และกับแคมเปญเดือนเมษายนโดย Access Now Lookout และ SMEX ที่กำหนดเป้าหมายนักข่าว นักกิจกรรม และเจ้าหน้าที่รัฐบาลทั่ว Middle East และ North Africa Lookout ระบุกิจกรรมนั้นว่าเป็นของกลุ่ม Bitter ที่มีความเชื่อมโยงกับอินเดีย แต่ Proofpoint ประเมินว่ามันแยกต่างจาก Bitter และตรงกับ TA393 ตาม tactics และ infrastructure ที่ต่างกัน

## แหล่งข้อมูล

- [The Hacker News: Suspected Hack-for-Hire Group Targets Gulf Strategic Sectors With Targeted Credential Phishing (Ravie Lakshmanan, 17 ธันวาคม 2026)](https://thehackernews.com/2026/12/suspected-hack-for-hire-group-targets.html): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลข่าว รวมถึงบริบทการทับซ้อนกับ Bahamut และ Bitter และคำกล่าวของ Proofpoint
- [Proofpoint: Killing Me Softly: TA393 Hackers-for-Hire Cultivate Gulf Targets for Credential Phishing (Konstantin Klinger และ Proofpoint Threat Research Team, 16 ธันวาคม 2026)](https://www.proofpoint.com/us/blog/threat-insight/killing-me-softly-ta393-hackers-hire-cultivate-gulf-targets-credential-phishing): ดึงมาตรวจฉบับเต็มแล้ว; เป็นแหล่งข้อมูลหลัก รวมถึงไทม์ไลน์แคมเปญ การวิเคราะห์โปรไฟล์ผู้ดำเนินการและ time zone และตัวชี้วัด
- [การรายงานของ Lookout เกี่ยวกับแคมเปญ hack-for-hire](https://www.lookout.com/threat-intelligence/article/bitter-hack-for-hire), [การรายงานของ Access Now](https://www.accessnow.org/mena-phishing-2026/) และ [การเปิดเผย Bahamut ของ Bellingcat ในปี 2017](https://www.bellingcat.com/news/middle-east/2017/06/12/bahamut-pursuing-cyber-espionage-actor-middle-east/): ลิงก์จากแหล่งข้อมูลข้างต้น; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
