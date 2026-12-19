---
title: "Google เปิดตัว Gemini Helium โมเดลเร็วและประหยัด ที่เน้นงานเขียนโค้ดและงานเอเจนต์ปริมาณมาก"
date: 2026-12-18T23:40:00+07:00
lastmod: 2026-12-18T23:40:00+07:00
categories: ["AI"]
tags: ["Gemini", "Google DeepMind", "Helium", "Hydrogen", "coding models", "AI agents", "model pricing", "Google Workspace"]
description: "Google เปิดตัว Gemini Helium เมื่อ 18 ธันวาคม 2026 โมเดลที่วางตำแหน่งสำหรับงานปริมาณมาก เอเจนต์ย่อยแบบขนาน และงานประจำวันที่ยากขึ้น โดยแทนที่ Gemini Hydrogen ในฐานะตัวเลือกราคาถูกในแอป Gemini Google ระบุว่า Helium ทำคะแนนความฉลาดสูงสุดเท่า Hydrogen ที่ค่า thinking เริ่มต้น แต่ใช้ output token น้อยกว่า 40 เปอร์เซ็นต์ และการทดสอบเขียนโค้ดจริงภายในบริษัทระบุต้นทุนที่ประเมินได้ต่ำลง 20 ถึง 30 เปอร์เซ็นต์ที่ระดับ thinking กลาง ราคาอยู่ที่ 1.50 ดอลลาร์ต่อ input token หนึ่งล้านตัวและ 7.50 ดอลลาร์ต่อ output token หนึ่งล้านตัว พร้อม context window หนึ่งล้าน token และเปิดให้ใช้ในวันเดียวกันทั้งใน Gemini API Google AI Studio Google Antigravity แอป Gemini และ AI Mode ใน Google Search สำหรับสมาชิก AI Pro และ Ultra"
summary: "ประกาศ เขียนโดย Koray Kavukcuoglu SVP ของ Google DeepMind และ Chief AI Architect ของ Google ระบุคะแนน 52.0 เปอร์เซ็นต์บน Zapier AutomationBench v1.5 คะแนน 55 บน Artificial Analysis Intelligence Index v5.1 ที่ระดับ xhigh (จาก 50 ของ Hydrogen) และ 74.3 เปอร์เซ็นต์บน Agents' Last Exam Helium เป็นโมเดลเริ่มต้นของเอเจนต์ Gemini ตัวใหม่ที่เปิดสัปดาห์ก่อนหน้า และเริ่มเปิดให้ใช้ในฟีเจอร์ Gemini ของ Docs Sheets Slides และ Apps Script แล้ว Google ยังรายงานผลด้านความปลอดภัย: บน Gray Swan indirect prompt injection benchmark เวอร์ชันอัปเดต การโจมตีสำเร็จ 1.3 เปอร์เซ็นต์ เทียบกับ 3.7 เปอร์เซ็นต์ของ Hydrogen"
images: ["images/gemini-helium-fast-efficient-model-480.webp", "images/gemini-helium-fast-efficient-model-800.webp", "images/gemini-helium-fast-efficient-model-900.webp"]
image_credit:
  description: "ภาพประกอบข่าวที่ meerkatupdates สร้างเอง"
  credit: "ภาพปกสร้างโดย meerkatupdates จากข้อมูลสาธารณะ; Gemini Google Google DeepMind และชื่อที่เกี่ยวข้องเป็นเครื่องหมายการค้าของ Google LLC; ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร"
  terms: "ใช้ประกอบข่าวโดยระบุเครดิต ไม่สื่อถึงการรับรองหรือความสัมพันธ์กับใคร ชื่อบริษัท โลโก้ และชื่อผลิตภัณฑ์เป็นเครื่องหมายการค้าของเจ้าของที่ระบุ"
  made: "ภาพปกที่สร้างเองโดย meerkatupdates: พื้นหลังมืด accent ตามหมวด หัวข้อภาษาอังกฤษจากประกาศ ยี่ห้อและวันที่เผยแพร่; ไม่ใช้ภาพจากแหล่งใด"
  source: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
---

Google เปิดตัว Gemini Helium โมเดล AI ใหม่ที่บริษัทบรรยายว่านำความฉลาดระดับดีที่สุดในกลุ่มด้วยความเร็วและประสิทธิภาพสำหรับงานปริมาณมาก เอเจนต์ย่อยแบบขนาน และงานประจำวันที่ยากขึ้น ประกาศตีบนบล็อก Google เมื่อ 18 ธันวาคม 2026 โดย Koray Kavukcuoglu SVP ของ Google DeepMind และ Chief AI Architect ของ Google วาง Helium เป็นผู้สืบทอด Gemini Hydrogen ในชั้นโมเดลเร็วราคาต่ำของ Google และเปิดให้ใช้ในวันเดียวกันทั้งฝั่งนักพัฒนา องค์กร และผู้ใช้ทั่วไป

## Google อ้างอะไรเมื่อเทียบกับ Hydrogen

เมื่อเทียบกับ Gemini Hydrogen Google ระบุว่า Helium ให้สมรรถนะที่แรงขึ้นพร้อม latency และต้นทุนที่ต่ำลง ที่ค่า thinking เริ่มต้น Helium ทำคะแนนความฉลาดสูงสุดเท่า Hydrogen แต่ใช้ output token น้อยกว่า 40 เปอร์เซ็นต์ ในการทดสอบเขียนโค้ดจริงภายในบริษัท Google ระบุว่าต้นทุนที่ประเมินได้ต่ำลง 20 ถึง 30 เปอร์เซ็นต์ที่ระดับ thinking กลาง และรอบการเขียนโค้ดเสร็จเร็วขึ้นถึงสองเท่าที่ระดับ xhigh

บน benchmark ที่ประกาศอ้างอิง Helium ได้ 52.0 เปอร์เซ็นต์บน Zapier AutomationBench v1.5 ที่ refreshed ซึ่งบริษัทบอกว่าทำให้มันนำหน้าโมเดล frontier ขนาดใหญ่บางตัวในงานธุรกิจหลายขั้นตอน ได้ 55 บน Artificial Analysis Intelligence Index v5.1 ที่ thinking ระดับ xhigh สูงจาก 50 ของ Hydrogen และตามหลังเฉพาะโมเดล frontier ขนาดใหญ่กว่า บน Agents' Last Exam ได้ 74.3 เปอร์เซ็นต์ จาก 67.3 เปอร์เซ็นต์ของ Hydrogen และบน GraphWalks การทดสอบ long-context ช่วง 256k ถึง 1M token ได้ 86.8 เปอร์เซ็นต์ เทียบกับ 58.5 เปอร์เซ็นต์

## การเขียนโค้ด เอเจนต์ และวินัยการทำงาน

Helium สร้างมาสำหรับงานความถี่สูง: การแก้ไขโค้ดเฉพาะจุด งานแก้ bug pull request ฝั่ง backend การปรับ UI และการตรวจสอบ codebase บนลีดเดอร์บอร์ด Arena Code Arena: WebDev มันไต่ขึ้น 56 คะแนนเหนือ Hydrogen เป็น 1,755 เทียบกับ 1,699 และกลายเป็นโมเดลที่เร็วที่สุดใน 10 อันดับแรก Google ระบุว่า Helium ยังทำงานเป็นเอเจนต์ย่อยขนานได้ คือรันงานค้นคว้าค้นไฟล์และ implement ขณะที่โมเดลใหญ่กว่าอย่าง Gemini Neon วางแผนและประสานงานส่วนที่ยากกว่า

บริษัทลิสต์ผลลัพธ์เชิงพฤติกรรมจากการประเมินภายใน: การกระทำที่ไม่ได้ร้องขอลดกว่าครึ่ง คำที่กุขึ้นลดลงเกือบครึ่ง การอ่านไฟล์ซ้ำลดลง 54 เปอร์เซ็นต์ และนักพัฒนาสั่งยกเลิกหรือ revert การแก้ไขของมันลดลง 40 เปอร์เซ็นต์ บน SWE-sweep ที่วัดการค้นพบและแก้ bug ทั้ง repo Helium ได้ 9.1 เปอร์เซ็นต์ เทียบกับ 5.3 เปอร์เซ็นต์ของ Hydrogen ที่ xhigh บน mini-SWE harness และ 18.9 เปอร์เซ็นต์ เทียบกับ 13.5 เปอร์เซ็นต์บน Antigravity CLI harness ที่ใช้เอเจนต์ย่อยขนาน บน Arena Agent Arena Index ที่ xhigh Helium ได้ 1,284 เทียบกับ 1,265 ของ Hydrogen โดยจบงานเร็วกว่า 43 เปอร์เซ็นต์แบบ median และต้นทุนต่อ task ต่ำกว่า 17 เปอร์เซ็นต์ ซึ่ง Google ระบุไว้ที่ 1.25 ดอลลาร์ เทียบกับ 2.42 ดอลลาร์

Helium ยังเป็นโมเดลเริ่มต้นของเอเจนต์ Gemini ตัวใหม่ที่เปิดไปเมื่อต้นสัปดาห์ในแอป Gemini ซึ่งรับงาน to-do หลายขั้นตอนในบทสนทนาต่อเนื่องบทเดียว

## ราคา context window และที่ที่มันรัน

Helium ราคา 1.50 ดอลลาร์ต่อ input token หนึ่งล้านตัวและ 7.50 ดอลลาร์ต่อ output token หนึ่งล้านตัว พร้อม context window หนึ่งล้าน token ซึ่ง Crypto Briefing รายงานการเปิดตัวในวันเดียวกัน ระบุว่าราคาดันเท่ากับของ Hydrogen และการประมวลผลแบบ batch ถูกกว่า 50 เปอร์เซ็นต์ โมเดล string ใน Gemini API คือ gemini-helium เพิ่มเข้า release notes ของ API เมื่อ 18 ธันวาคม 2026

การเปิดใช้จากวันที่ 18 ธันวาคม: Gemini API Google AI Studio Google Antigravity Gemini for business และแอป Gemini สำหรับผู้ใช้ทั้งหมด โดยบัญชีส่วนบุคคลฟรีเข้าถึง Helium ผ่านการเลือกโมเดลอัตโนมัติเมื่อเหมาะกับ prompt สมาชิก AI Pro และ Ultra ได้มันใน AI Mode ของ Google Search โพสต์แยกบน Google Workspace Updates ในวันเดียวกันระบุว่า Helium เริ่มเปิดให้ใช้ในแอป Gemini และฟีเจอร์ที่ขับเคลื่อนด้วย Gemini ใน Docs Sheets Slides และ IDE ของ Apps Script โดย rollout ของฟีเจอร์ Workspace ขยายเวลาจากวันที่ 18 ธันวาคม 2026

## ผลด้านความปลอดภัย

Google ระบุว่า Helium สร้างบน stack ความปลอดภัยและรักษาความปลอดภัยของโมเดล Gemini ของบริษัท บน Gray Swan biological red-teaming evaluation มันลดการโจมตีสำเร็จลงราวสามเท่าเมื่อเทียบกับ Hydrogen และปฏิเสธคำถามวิทยาศาสตร์ระดับบัณฑิตศึกษาที่ไม่เป็นอันตรายในอัตราที่ต่ำลง คือ 3.9 เปอร์เซ็นต์ เทียบกับ 6.3 เปอร์เซ็นต์ ของ Hydrogen ในการประเมินภายใน มันพยายามเลี่ยงข้อจำกัดบ่อยเป็นครึ่งหนึ่ง ใช้ทางลัดเขียนโค้ดใน 1.2 เปอร์เซ็นต์ของงาน เทียบกับ 3.2 เปอร์เซ็นต์ และกระทำที่ผิด alignment ในน้อยกว่า 1 ใน 1,000 การรันเอเจนต์หลายขั้นตอน บน Gray Swan Indirect Prompt Injection Benchmark 2.0 เวอร์ชันอัปเดต การโจมตีสำเร็จ 1.3 เปอร์เซ็นต์จาก 15 ครั้ง เทียบกับ 3.7 เปอร์เซ็นต์ของ Hydrogen และ 3.1 ถึง 9.0 เปอร์เซ็นต์ของโมเดลแข่งขันในกลุ่มเดียวกัน

## ข้อควรระวัง

- โพสต์บล็อก Google มีวันที่ 18 ธันวาคม 2026 โดยไม่มีเวลาเผยแพร่ timestamp ที่ใช้ที่นี่ 23:40 +07:00 คือเวลารายงานที่เร็วที่สุดที่ตรวจได้ในรันนี้ (Crypto Briefing 11:40 EST) ไม่ใช่เวลาประกาศที่ยืนยันแล้ว
- ตัวเลข benchmark เป็นของ Google เองหรือจากลีดเดอร์บอร์ดของบุคคลที่สามที่ประกาศอ้างอิง การทดสอบภายในหลายรายการไม่ได้ถูกตรวจสอบซ้ำอย่างอิสระในรันนี้
- Crypto Briefing บรรยายว่า Helium แทนที่ Gemini 4 Hydrogen ซึ่งเปิดตัวในพฤศจิกายน 2026 บล็อก Google ไม่ได้ให้วันที่เปิดตัวของ Hydrogen

## แหล่งข้อมูล

- [Google blog: Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/): ดึงมาตรวจฉบับเต็มแล้ว; 18 ธันวาคม 2026 โดย Koray Kavukcuoglu; แหล่งข้อมูลต้นทางสำหรับตำแหน่งโมเดล ตัวเลข benchmark ทั้งหลาย ราคา context window รายการที่ให้ใช้ ผลด้านความปลอดภัย และการเป็นโมเดลเริ่มต้นของเอเจนต์ Gemini
- [Google Workspace Updates: Introducing Gemini Helium in Google Workspace](https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html): ดึงมาตรวจฉบับเต็มแล้ว; 18 ธันวาคม 2026; การ rollout ใน Workspace ฟีเจอร์ที่ได้รับผลกระทบ (co-editing ใน Docs การสร้างตารางใน Sheets การสร้างสไลด์ และการเขียนโค้ดใน Apps Script IDE) และจังหวะการ deploy
- [Crypto Briefing: Google prices Gemini Helium at $1.50 per million input tokens](https://cryptobriefing.com/google-gemini-helium-pricing-launch): ดึงมาตรวจฉบับเต็มแล้ว; 18 ธันวาคม 2026 เวลา 11:40 EST โดย John Chen; การอ้างอิงราคาดันเท่ากับ Hydrogen การ batch ถูกกว่า 50 เปอร์เซ็นต์ เอเจนต์ย่อยขนาน input เป็นข้อความรูปภาพวิดีโอและเสียง และบริบทของโมเดล string gemini-helium
- [Gemini API release notes](https://aistudio.google.com/docs/changelog): รายการวันที่ 18 ธันวาคม 2026 เพิ่ม Gemini Helium (gemini-helium); ผ่าน search index ในรันนี้
- [CNBC: Google launches Gemini Helium AI model that can cut coding costs](https://cnbc.com/2026/12/18/google-gemini-helium-ai-model.html): 18 ธันวาคม 2026; การอ้างอิง cost การเขียนโค้ดที่ต่ำลง 20 ถึง 30 เปอร์เซ็นต์และบริบทการเปิดตัวปลายปี ผ่าน search index ในรันนี้

---

## เกี่ยวกับบทความนี้

บทความนี้เรียบเรียงด้วยความช่วยจาก AI (AI-assisted) โดยสรุปและแปลจากแหล่งข้อมูลต้นทางที่ลิงก์ไว้ข้างต้น ข้อเท็จจริงและตัวเลขทั้งหมดอ้างอิงจากรายงานต้นทางเหล่านั้น

เผยแพร่: 18 ธันวาคม 2026 · อัพเดตล่าสุด: 18 ธันวาคม 2026

**แจ้งแก้ไข:** หากพบข้อผิดพลาดในบทความนี้ กรุณาแจ้งทีมบรรณาธิการของ Meerkat Updates ผ่านช่องทางติดต่อของเว็บไซต์ (อีเมลรับแจ้งแก้ไข: กำลังเตรียมการโดยทีม)
