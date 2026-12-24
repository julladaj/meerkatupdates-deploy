---
title: "สรุปข่าวความปลอดภัยรายสัปดาห์: บัญชีถูกยึดใน 18 วินาที การโจมตีธนาคารด้วย AI และช่องโหว่ร้ายแรงกว่า 100 จุดใน 48 ชั่วโมง"
date: 2026-12-18T12:00:00+07:00
lastmod: 2026-12-18T12:00:00+07:00
images: ["images/threatsday-weekly-recap-dec18-480.webp", "images/threatsday-weekly-recap-dec18-800.webp", "images/threatsday-weekly-recap-dec18-900.webp"]
image_credit:
  description: "Hero image accompanying The Hacker News article \"Weekly security roundup: an 18-second account hijack, AI-driven bank hacks, and more than 100 critical flaws found in 48 hours\" (source file recap-2026.jpg)."
  credit: "Source: The Hacker News (article hero image); resized and converted to WebP by meerkatupdates; license: not stated by source, image copyright with The Hacker News or its original rights holder"
  terms: "Used as news illustration with attribution; no endorsement or affiliation implied; company names, logos and product names are trademarks of their respective owners"
  made: "Cover made by meerkatupdates from the source image: resized to 480/800/900 px widths and converted to WebP; image content unaltered"
  source: "https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html"
categories: ["เทคโนโลยี"]
tags: ["ThreatsDay", "phishing", "account takeover", "ransomware", "AI security", "vulnerability management", "weekly roundup"]
description: "ThreatsDay รายสัปดาห์ของ The Hacker News รวมข่าวความปลอดภัย 20 เรื่อง นำโดยชุดฟิชชิงที่ยึดบัญชีได้ภายในประมาณ 18 วินาที AI agent ที่ ขับเคลื่อนการโจมตีธนาคาร และโมเดลของ Google ที่พบช่องโหว่ร้ายแรงที่เคยไม่ทราบมากว่า 100 จุดในการทดสอบ 48 ชั่วโมง สรุปยังครอบคลุมช่องโหว่ของ Plesk ที่ถูก patch แคมเปญที่ดึงข้อมูลคนไข้จากระบบโรงพยาบาลที่เปิดอยู่ และรัฐสี่รัฐของสหรัฐฯ ฟ้องบริษัท AI"
summary: "ThreatsDay คือสรุปรายสัปดาห์ของ The Hacker News ฉบับนี้เสนอว่ากิจกรรมของสัปดาห์นี้จำนวนมากพึ่งพาจุดอ่อนเก่ามากกว่าเทคโนโลยีใหม่: ไฟล์ดาวน์โหลดปลอม ช่องโหว่ที่ยังไม่ patch และข้อมูลที่ยังเปิดให้คนแปลกหน้าเข้าถึงได้ เรื่องเด่นมีตั้งแต่ Huntress ที่พบว่าชุดฟิชชิง Hostile Harbor ลงทะเบียน authenticator ของผู้โจมตีเองภายในประมาณ 18 วินาทีหลังการเข้าสู่ระบบ รายงานของ Lupovis ที่ดึงข้อมูลคนไข้จากระบบคลินิกที่เปิดอยู่ และการประกาศ Gemini Titanium ของ Google ซึ่งผู้ทดสอบเบื้องต้นรายงานว่าพบ zero-day มากกว่า 100 จุด"
---

นี่คือสรุปข่าวความปลอดภัยรายสัปดาห์ที่เรียบเรียงจาก ThreatsDay digest ของ The Hacker News เผยแพร่เมื่อ 17 ธันวาคม ธีมของมันคือกิจกรรมของสัปดาห์นี้จำนวนมากพึ่งพาเทคโนโลยีใหม่น้อยมาก: บั๊กเก่ายังให้ผล ดาวน์โหลดปลอมยังใช้ได้ และบันทึกทางการแพทย์ยังคงเปิดให้คนแปลกหน้าเข้าถึงได้ ขณะเดียวกันนักวิจัยก็พบจุดอ่อนในเครื่องมือ AI เองที่ออกแบบมาเพื่อช่วยด้านความปลอดภัย

## ยึดบัญชีในไม่กี่วินาทีและบั๊กเก่าที่ยังได้ผล

Huntress บริษัทด้าน managed security เชื่อมโยงชุดฟิชชิง Hostile Harbor กับการเข้าสู่ระบบที่สำเร็จมากกว่า 2,890 ครั้ง ครอบคลุม 286 บัญชีผู้ใช้ ใน 265 องค์กรในเครือข่ายพาร์ทเนอร์ของมัน ชุดนี้ไม่ได้แค่ขโมย session token ภายในประมาณ 18 วินาทีหลังการเข้าสู่ระบบที่สำเร็จ มันเปิดแอป My Sign-Ins ของ Microsoft และลงทะเบียน authenticator ที่ผู้โจมตีควบคุมให้ด้วย ทำให้มีเส้นทางไปสู่ business email compromise ที่รอดจากการรีเซ็ตรหัสผ่าน ตัวล่อมักมาทางอีเมลจากผู้ติดต่อที่ไว้ใจได้และถูกโจมตีไปแล้ว และลิงก์เริ่มจากเว็บไซต์ที่ไว้ใจได้ เช่น SendGrid Google หรือ OneDrive ก่อนเปลี่ยนเส้นทางไปหน้าเว็บที่ปลอมหน้าเข้าสู่ระบบของ Microsoft

จุดอ่อนเก่าก็ถูกใช้ด้วย Plesk patch ช่องโหว่ CVE-2026-138268 ที่ให้คะแนน 8.7 ซึ่งอาจทำให้ผู้ใช้ Plesk ที่มีสิทธิ์ถึง subscription ที่มี database อ่านไฟล์ละเอียดอ่อนบนเซิร์ฟเวอร์ และอาจยึดเซิร์ฟเวอร์ได้ทั้งหมด และบริษัทความปลอดภัย Lupovis ก็เผยแพร่รายละเอียดของ "แคมเปญที่เป็นระบบ" ที่จำแนกบัญชีระบบคลินิกที่เปิดสู่อินเทอร์เน็ต โจมตีระบบที่รันซอฟต์แวร์ซึ่งมันมี exploit อยู่ และดึงข้อมูลคนไข้ออกมา โดยเป้าหมายครอบคลุม clinical integration engines, DICOM imaging servers และ patient-record API หลายร้อยองค์กร

## AI ทั้งสองทาง

เรื่อง AI ใน digest มีทั้งสองทาง แคมเปญ Android ที่ใช้แบรนด์ IndianOil ส่ง RatHat remote access trojan ไปยังผู้ใช้ในอินเดียผ่านเว็บไซต์การ์ดของขวัญเชื้อเพลิงปลอม และใช้โมเดล Gemini 2.5 Flash-Lite ของ Google เพื่อหาปุ่ม Settings ในโทรศัพท์ที่ไม่คุ้นเคย ในอีกด้านหนึ่ง Google ประกาศ Gemini Titanium โมเดล frontier ด้านความปลอดภัยไซเบอร์ที่เปิดให้พาร์ทเนอร์ที่ได้รับอนุมัติเท่านั้น ในทดสอบ 48 ชั่วโมง นักวิจัยความปลอดภัยภายนอกห้ารายรายงานว่าพบช่องโหว่ร้ายแรงที่เคยไม่ทราบมากว่า 100 จุดในซอฟต์แวร์ open-source และ web frameworks รัฐสี่รัฐของสหรัฐฯ คือ Rhode Island Kentucky New Mexico และ New Hampshire ฟ้องบริษัท AI หลายแห่ง รวมถึง OpenAI Anthropic Google และ Meta โดยเรียกร้องการกำกับด้านความปลอดภัยที่เป็นอิสระ

## สรุปของสัปดาห์

ในสรุปยังมีอีก: Storm-3358 กลุ่มที่มีแรงจูงใจทางการเงินซึ่งมีฐานในกัมพูชา ใช้ AI agent ที่ nickname ว่า LOLA ขับเคลื่อนการโจมตีธนาคารต่อผู้ให้กู้ในอินเดีย ไนจีเรีย อินโดนีเซีย และฟิลิปปินส์ สำเนาปลอมของเครื่องมือนิติวิทยาศาสตร์ FTK Imager ที่ซ่อน backdoor ชื่อ VZLoader บอตเน็ต DDoS ใหม่ชื่อ MidBot ซึ่ง 65% ของเป้าหมายอยู่ในจีนแผ่นดินใหญ่ในช่วงหนึ่งเดือน และ CERT-EU สนับสนุนให้องค์กรปิดระบบที่ไม่จำเป็นในช่วงหยุดปลายปี ข้อคิดปิดท้ายของ digest คือผู้โจมตีมักไม่ต้องการความก้าวหน้าครั้งใหญ่ ต้องการเพียงสิ่งที่เราลืมแก้ไข ลืมตรวจสอบ หรือลืมไปว่ายังมีมันรันอยู่

## แหล่งข้อมูล

- [The Hacker News: ThreatsDay: 18-Second Account Hijack, AI-Powered Bank Hacks, 100+ Critical Flaws and 17 More Stories (Ravie Lakshmanan, 17 ธันวาคม 2026)](https://thehackernews.com/2026/12/threatsday-18-second-account-hijack-ai.html): ดึงมาตรวจฉบับเต็มแล้ว; บทความนี้เป็นสรุปของ ThreatsDay รายสัปดาห์ของ The Hacker News เอง ซึ่งเป็นต้นทางของทุกเรื่องในสรุปนี้
- [Huntress: Hostile Harbor Phishing Kit Launches a Scripted Account Takeover in Seconds (Andrea Hatcher และ Grant Wilsey, 14 ธันวาคม 2026)](https://www.huntress.com/blog/hostile-harbor-phishing-kit): ดึงมาตรวจฉบับเต็มแล้ว; งานวิจัยเบื้องหลังเรื่องเด่น
- [Google: Advancing frontier cyber defense with Gemini Titanium (Raluca Ada Popa, 16 ธันวาคม 2026)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/): ดึงมาตรวจฉบับเต็มแล้ว; การประกาศเบื้องหลังเรื่อง Gemini Titanium
- รายงานเบื้องหลังอื่น ๆ ที่ digest อ้างถึง รวมถึงคำแนะนำปลายปีของ CERT-EU, advisory ของ Plesk สำหรับ CVE-2026-138268, การวิเคราะห์ข้อมูลคนไข้และ IIS2Bleed ของ Lupovis, รายงาน RatHat ของ CyberXTron, บทความ VZLoader ของ Expel, งานวิจัย MidBot ของ Nokia Deepfield, ข้อค้นพบ Open VSX ของ Unit 42, Operation Fake Badge ของ Group-IB และการวิเคราะห์ Storm-3358 ของ Flare: ลิงก์จาก digest; ไม่ได้ดึงมาตรวจรายชิ้น

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ เมียร์แคท อัพเดต ผ่านช่องทางติดต่อของเว็บไซต์: [devilpooh@gmail.com](mailto:devilpooh@gmail.com)
